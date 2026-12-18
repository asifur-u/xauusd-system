"""Read-only MT5 candles. Investor password only. No order calls.

Bars land in market.candles with known_at set to the observation time.
An empty terminal read is DATA UNAVAILABLE and is not written.
A bar older than 15 minutes is STALE, is not inserted, and cannot go green.
"""

from __future__ import annotations

import json
from collections.abc import Iterable, Mapping, Sequence
from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import TimeoutError as FuturesTimeout
from datetime import UTC, datetime, timedelta
from decimal import Decimal
from pathlib import Path
from typing import Protocol, TypedDict, cast

import yaml
from tenacity import retry, retry_if_exception_type, stop_after_attempt, wait_none

from .freshness import STALE, xauusd_price_status

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
STALE_AFTER = timedelta(minutes=15)
TIMEFRAMES = ("M5", "M15", "M30", "H1", "H4", "D1", "W1")
_CONFIG = Path("config/config.yaml")

INSERT_CANDLES_SQL = """
INSERT INTO market.candles (
    symbol,
    timeframe,
    bar_open,
    open,
    high,
    low,
    close,
    tick_volume,
    spread,
    real_volume,
    raw,
    known_at
) VALUES (
    %(symbol)s,
    %(timeframe)s,
    %(bar_open)s,
    %(open)s,
    %(high)s,
    %(low)s,
    %(close)s,
    %(tick_volume)s,
    %(spread)s,
    %(real_volume)s,
    %(raw)s,
    %(known_at)s
)
""".strip()

_BAR = {
    "M1": timedelta(minutes=1),
    "M5": timedelta(minutes=5),
    "M15": timedelta(minutes=15),
    "M30": timedelta(minutes=30),
    "H1": timedelta(hours=1),
    "H4": timedelta(hours=4),
    "D1": timedelta(days=1),
    "W1": timedelta(weeks=1),
}

# MetaTrader5 TIMEFRAME_* integers. Local terminal only; never sent to an order API.
_MT5_TIMEFRAME = {
    "M1": 1,
    "M5": 5,
    "M15": 15,
    "M30": 30,
    "H1": 16385,
    "H4": 16388,
    "D1": 16408,
    "W1": 32769,
}


class CandleRow(TypedDict):
    symbol: str
    timeframe: str
    bar_open: datetime
    open: Decimal
    high: Decimal
    low: Decimal
    close: Decimal
    tick_volume: int
    spread: int
    real_volume: int
    raw: dict[str, object]
    known_at: datetime


class Mt5Rates(Protocol):
    def copy_rates(
        self, symbol: str, timeframe: str, count: int, *, timeout_s: float
    ) -> Sequence[Mapping[str, object]]: ...


class CandleWriter(Protocol):
    def insert_candles(self, sql: str, rows: list[CandleRow]) -> None: ...


class _Cursor(Protocol):
    def execute(self, sql: str, params: Mapping[str, object]) -> object: ...
    def close(self) -> None: ...


class DbapiConnection(Protocol):
    def cursor(self) -> _Cursor: ...
    def commit(self) -> None: ...


class TerminalApi(Protocol):
    def initialize(self, *, timeout: int) -> bool: ...
    def login(self, login: int, *, password: str, server: str) -> bool: ...
    def copy_rates_from_pos(
        self, symbol: str, timeframe: int, start_pos: int, count: int
    ) -> object: ...
    def last_error(self) -> tuple[int, str]: ...


def investor_credentials_from_env(env: Mapping[str, str]) -> tuple[int, str, str]:
    """Read MT5_LOGIN, MT5_INVESTOR_PASSWORD, MT5_SERVER. Password is never included in errors."""
    login = env.get("MT5_LOGIN", "").strip()
    password = env.get("MT5_INVESTOR_PASSWORD", "")
    server = env.get("MT5_SERVER", "").strip()
    if not login or not password or not server:
        raise LookupError(DATA_UNAVAILABLE)
    return int(login), password, server


class _PriceTerminal(Protocol):
    def initialize(self) -> bool: ...

    def shutdown(self) -> None: ...

    def symbol_select(self, symbol: str, enable: bool) -> bool: ...

    def symbol_info_tick(self, symbol: str) -> object: ...


def silver_symbol(config_path: Path | None = None) -> str:
    """Return market.silver_symbol. Owner locked this name as XAGUSD."""
    path = _CONFIG if config_path is None else config_path
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise LookupError(DATA_UNAVAILABLE)
    market = raw.get("market")
    if not isinstance(market, dict):
        raise LookupError(DATA_UNAVAILABLE)
    symbol = market.get("silver_symbol")
    if not isinstance(symbol, str) or not symbol.strip():
        raise LookupError(DATA_UNAVAILABLE)
    return symbol.strip()


def terminal_price_status(
    now: datetime, *, symbol: str = "XAUUSD", module: _PriceTerminal | None = None
) -> str | None:
    """LIVE, DELAYED, or STALE from the terminal tick. A gap is None.

    The password and the tick price are not included in the result.
    """
    if now.tzinfo is None:
        raise ValueError("now must be timezone-aware")
    mt5 = module
    opened = False
    if mt5 is None:
        try:
            import importlib

            mt5 = cast(_PriceTerminal, importlib.import_module("MetaTrader5"))
        except ImportError:
            return None
        if not mt5.initialize():
            return None
        opened = True
    try:
        if not mt5.symbol_select(symbol, True):
            return None
        tick_time = _tick_time(mt5.symbol_info_tick(symbol))
        if tick_time is None:
            return None
        tick_at = datetime.fromtimestamp(tick_time, tz=UTC)
        return xauusd_price_status(now.astimezone(UTC) - tick_at)
    except (OSError, TypeError, ValueError):
        return None
    finally:
        if opened:
            mt5.shutdown()


def _tick_time(tick: object) -> int | None:
    time_value = cast(object, getattr(tick, "time", None))
    if isinstance(time_value, bool) or not isinstance(time_value, (int, float)):
        return None
    return int(time_value)


def connect_investor(
    terminal: TerminalApi, *, login: int, password: str, server: str, timeout_ms: int
) -> None:
    """Initialize and log in. Caller must supply the investor (read-only) password."""
    if timeout_ms <= 0:
        raise ValueError("timeout_ms must be positive")
    if not terminal.initialize(timeout=timeout_ms):
        code, _message = terminal.last_error()
        raise ConnectionError(f"mt5 initialize failed ({code})")
    if not terminal.login(login, password=password, server=server):
        code, _message = terminal.last_error()
        raise ConnectionError(f"mt5 login failed ({code})")


class TerminalRates:
    """copy_rates_from_pos with a hard timeout. Does not place or change orders."""

    def __init__(self, terminal: TerminalApi) -> None:
        self._terminal = terminal

    def copy_rates(
        self, symbol: str, timeframe: str, count: int, *, timeout_s: float
    ) -> list[dict[str, object]]:
        if timeout_s <= 0:
            raise ValueError("timeout_s must be positive")
        tf = _MT5_TIMEFRAME.get(timeframe)
        if tf is None:
            raise ValueError(f"unsupported timeframe: {timeframe}")
        pool = ThreadPoolExecutor(max_workers=1)
        future = pool.submit(self._fetch, symbol, tf, count)
        try:
            rows = future.result(timeout=timeout_s)
        except FuturesTimeout:
            pool.shutdown(wait=False, cancel_futures=True)
            raise TimeoutError("mt5 copy_rates timed out") from None
        pool.shutdown(wait=True)
        return rows

    def _fetch(self, symbol: str, timeframe: int, count: int) -> list[dict[str, object]]:
        rates = self._terminal.copy_rates_from_pos(symbol, timeframe, 0, count)
        if rates is None:
            code, _message = self._terminal.last_error()
            raise ConnectionError(f"mt5 copy_rates failed ({code})")
        dtype = getattr(rates, "dtype", None)
        names = getattr(dtype, "names", None)
        out: list[dict[str, object]] = []
        if (
            isinstance(names, tuple)
            and isinstance(rates, Iterable)
            and not isinstance(rates, (str, bytes))
        ):
            for row in rates:
                out.append({str(field): row[field] for field in names})
            return out
        if isinstance(rates, Sequence) and not isinstance(rates, (str, bytes)):
            for row in rates:
                if isinstance(row, Mapping):
                    out.append({str(key): value for key, value in row.items()})
                else:
                    raise TypeError("mt5 rate row is not a mapping")
            return out
        raise TypeError("mt5 copy_rates returned an unsupported shape")


class DbapiCandleWriter:
    def __init__(self, connection: DbapiConnection) -> None:
        self._connection = connection

    def insert_candles(self, sql: str, rows: Sequence[Mapping[str, object]]) -> None:
        cursor = self._connection.cursor()
        try:
            for row in rows:
                payload = dict(row)
                payload["raw"] = json.dumps(payload["raw"])
                cursor.execute(sql, payload)
            self._connection.commit()
        finally:
            cursor.close()


def collect_candles(
    gateway: Mt5Rates,
    writer: CandleWriter,
    *,
    symbol: str,
    timeframe: str,
    count: int,
    freshness: timedelta,
    timeout_s: float,
    now: datetime,
    attempts: int = 3,
) -> str:
    """Fetch up to `count` bars and insert them.

    Returns OK, STALE, or DATA UNAVAILABLE. STALE (older than 15 minutes)
    and an empty feed are not inserted.
    """
    if now.tzinfo is None:
        raise ValueError("now must be timezone-aware UTC")
    if timeframe not in _BAR:
        raise ValueError(f"unsupported timeframe: {timeframe}")
    if count < 1:
        raise ValueError("count must be positive")
    if freshness <= timedelta(0):
        raise ValueError("freshness must be positive")

    rates = _copy_with_retry(
        gateway,
        symbol=symbol,
        timeframe=timeframe,
        count=count,
        timeout_s=timeout_s,
        attempts=attempts,
    )
    if not rates:
        return DATA_UNAVAILABLE

    rows = [_normalize(rate, symbol=symbol, timeframe=timeframe, known_at=now) for rate in rates]
    newest = max(row["bar_open"] for row in rows)
    age = now - newest
    if age > STALE_AFTER:
        return STALE
    if age > freshness:
        return DATA_UNAVAILABLE

    writer.insert_candles(INSERT_CANDLES_SQL, rows)
    return "OK"


def _copy_with_retry(
    gateway: Mt5Rates,
    *,
    symbol: str,
    timeframe: str,
    count: int,
    timeout_s: float,
    attempts: int,
) -> list[Mapping[str, object]]:
    @retry(
        retry=retry_if_exception_type((TimeoutError, ConnectionError, OSError)),
        stop=stop_after_attempt(attempts),
        wait=wait_none(),
        reraise=True,
    )
    def _once() -> list[Mapping[str, object]]:
        return list(gateway.copy_rates(symbol, timeframe, count, timeout_s=timeout_s))

    return _once()


def _normalize(
    rate: Mapping[str, object], *, symbol: str, timeframe: str, known_at: datetime
) -> CandleRow:
    raw = dict(rate)
    bar_open = datetime.fromtimestamp(int(str(raw["time"])), tz=UTC)
    row: CandleRow = {
        "symbol": symbol,
        "timeframe": timeframe,
        "bar_open": bar_open,
        "open": Decimal(str(raw["open"])),
        "high": Decimal(str(raw["high"])),
        "low": Decimal(str(raw["low"])),
        "close": Decimal(str(raw["close"])),
        "tick_volume": int(str(raw["tick_volume"])),
        "spread": int(str(raw["spread"])),
        "real_volume": int(str(raw["real_volume"])),
        "raw": raw,
        "known_at": known_at,
    }
    return row


def utc_now() -> datetime:
    return datetime.now(UTC)
