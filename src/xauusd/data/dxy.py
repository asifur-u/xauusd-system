"""Read-only DXY tick from MT5. Investor terminal only. No order calls.

A missing symbol, a blank tick, a stale quote, or a terminal error stores
nothing and returns DATA UNAVAILABLE. A live tick is Decimal on market.prices.
"""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import TimeoutError as FuturesTimeout
from datetime import UTC, datetime, timedelta
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Protocol, TypedDict

import yaml
from tenacity import retry, retry_if_exception_type, stop_after_attempt, wait_none

from .freshness import STALE, xauusd_price_status

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
SOURCE = "MT5"
_CONFIG = Path("config/config.yaml")
_STALE_AFTER = timedelta(minutes=15)

INSERT_PRICES_SQL = """
INSERT INTO market.prices (
    symbol_id,
    time,
    bid,
    ask,
    spread,
    source,
    data_status,
    fetched_at
)
SELECT
    s.id,
    %(time)s,
    %(bid)s,
    %(ask)s,
    %(spread)s,
    %(source)s,
    %(data_status)s,
    %(known_at)s
FROM market.symbols s
WHERE s.symbol = %(symbol)s
""".strip()


class DxyRow(TypedDict):
    symbol: str
    time: datetime
    bid: Decimal
    ask: Decimal
    spread: Decimal
    source: str
    data_status: str
    known_at: datetime


class DxyTerminal(Protocol):
    def symbol_select(self, symbol: str, enable: bool) -> bool: ...

    def symbol_info_tick(self, symbol: str) -> object: ...


class PriceWriter(Protocol):
    def insert_prices(self, sql: str, rows: list[DxyRow]) -> None: ...


def dxy_symbol(config_path: Path | None = None) -> str:
    """Return market.dxy_symbol. The owner locked this name as DXY."""
    path = _CONFIG if config_path is None else config_path
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise LookupError(DATA_UNAVAILABLE)
    market = raw.get("market")
    if not isinstance(market, dict):
        raise LookupError(DATA_UNAVAILABLE)
    symbol = market.get("dxy_symbol")
    if not isinstance(symbol, str) or not symbol.strip():
        raise LookupError(DATA_UNAVAILABLE)
    return symbol.strip()


def collect_dxy(
    terminal: DxyTerminal,
    writer: PriceWriter,
    *,
    known_at: datetime,
    timeout_s: float = 5.0,
    attempts: int = 3,
    config_path: Path | None = None,
) -> str:
    """Read one DXY tick. Gaps and errors store nothing."""
    _require_utc(known_at)
    if timeout_s <= 0:
        raise ValueError("timeout_s must be positive")
    symbol = dxy_symbol(config_path)
    try:
        selected = terminal.symbol_select(symbol, True)
    except (OSError, TypeError, ValueError):
        return DATA_UNAVAILABLE
    if not selected:
        return DATA_UNAVAILABLE
    try:
        tick = _tick_with_retry(terminal, symbol, timeout_s=timeout_s, attempts=attempts)
    except (TimeoutError, ConnectionError, OSError, TypeError, ValueError):
        return DATA_UNAVAILABLE
    row = _normalize(tick, symbol=symbol, known_at=known_at)
    if row is None:
        return DATA_UNAVAILABLE
    writer.insert_prices(INSERT_PRICES_SQL, [row])
    return "OK"


def peek_dxy_bid(
    terminal: DxyTerminal,
    *,
    known_at: datetime,
    timeout_s: float = 5.0,
    attempts: int = 3,
    config_path: Path | None = None,
) -> Decimal | None:
    """Return the bid only. Store nothing. Gaps stay None."""
    _require_utc(known_at)
    if timeout_s <= 0:
        raise ValueError("timeout_s must be positive")
    try:
        symbol = dxy_symbol(config_path)
        selected = terminal.symbol_select(symbol, True)
    except (LookupError, OSError, TypeError, ValueError):
        return None
    if not selected:
        return None
    try:
        tick = _tick_with_retry(terminal, symbol, timeout_s=timeout_s, attempts=attempts)
    except (TimeoutError, ConnectionError, OSError, TypeError, ValueError):
        return None
    row = _normalize(tick, symbol=symbol, known_at=known_at)
    if row is None:
        return None
    bid = row["bid"]
    return bid if isinstance(bid, Decimal) else None


def _tick_with_retry(
    terminal: DxyTerminal, symbol: str, *, timeout_s: float, attempts: int
) -> object:
    @retry(
        retry=retry_if_exception_type((TimeoutError, ConnectionError, OSError)),
        stop=stop_after_attempt(attempts),
        wait=wait_none(),
        reraise=True,
    )
    def _once() -> object:
        return _read_tick(terminal, symbol, timeout_s=timeout_s)

    return _once()


def _read_tick(terminal: DxyTerminal, symbol: str, *, timeout_s: float) -> object:
    pool = ThreadPoolExecutor(max_workers=1)
    future = pool.submit(terminal.symbol_info_tick, symbol)
    try:
        tick = future.result(timeout=timeout_s)
    except FuturesTimeout:
        pool.shutdown(wait=False, cancel_futures=True)
        raise TimeoutError("mt5 tick timed out") from None
    pool.shutdown(wait=True)
    return tick


def _normalize(tick: object, *, symbol: str, known_at: datetime) -> DxyRow | None:
    if tick is None:
        return None
    bid = _decimal(getattr(tick, "bid", None))
    ask = _decimal(getattr(tick, "ask", None))
    if bid is None or ask is None:
        return None
    stamp = getattr(tick, "time", None)
    if isinstance(stamp, bool) or not isinstance(stamp, (int, float)):
        return None
    tick_at = datetime.fromtimestamp(int(stamp), tz=UTC)
    age = known_at - tick_at
    if age < timedelta(0):
        return None
    status = xauusd_price_status(age)
    if status == STALE or age > _STALE_AFTER:
        return None
    return {
        "symbol": symbol,
        "time": tick_at,
        "bid": bid,
        "ask": ask,
        "spread": ask - bid,
        "source": SOURCE,
        "data_status": status,
        "known_at": known_at,
    }


def _decimal(value: object) -> Decimal | None:
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, Decimal):
        return value
    if isinstance(value, (int, float, str)):
        text = str(value).strip()
        if text == "":
            return None
        try:
            return Decimal(text)
        except InvalidOperation:
            return None
    return None


def _require_utc(known_at: datetime) -> None:
    offset = known_at.utcoffset()
    if offset is None or offset != timedelta(0):
        raise ValueError("known_at must be UTC")
