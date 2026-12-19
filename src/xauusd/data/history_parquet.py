"""Read-only history dump to Parquet. Phase 1: XAUUSD, XAGUSD, BTC, ETH.

MT5 is investor/read-only. Crypto uses an injected public fetch. No API keys.
Missing bars are DATA UNAVAILABLE. No invented OHLC. No BUY/SELL. No orders.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from datetime import UTC, datetime
from decimal import Decimal
from typing import Protocol

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
MT5_SYMBOLS = ("XAUUSD", "XAGUSD")
CRYPTO_SYMBOLS = ("BTC", "ETH")
PHASE1 = MT5_SYMBOLS + CRYPTO_SYMBOLS


class Mt5Rates(Protocol):
    def copy_rates(
        self, symbol: str, timeframe: str, count: int, *, timeout_s: float
    ) -> Sequence[Mapping[str, object]]: ...


class CryptoFetch(Protocol):
    def fetch_ohlc(self, symbol: str, *, count: int) -> Sequence[Mapping[str, object]]: ...


class ParquetSink(Protocol):
    def write(self, rows: Sequence[Mapping[str, object]]) -> None: ...


class MemorySink:
    def __init__(self) -> None:
        self.rows: list[Mapping[str, object]] = []

    def write(self, rows: Sequence[Mapping[str, object]]) -> None:
        self.rows.extend(rows)


def dump_history(
    *,
    symbol: str,
    timeframe: str,
    count: int,
    known_at: datetime,
    mt5: Mt5Rates | None = None,
    crypto: CryptoFetch | None = None,
    sink: ParquetSink,
    timeout_s: float = 5.0,
) -> str:
    if known_at.tzinfo is None:
        raise ValueError("known_at must be UTC")
    if symbol not in PHASE1:
        return DATA_UNAVAILABLE
    if count < 1:
        return DATA_UNAVAILABLE

    if symbol in MT5_SYMBOLS:
        if mt5 is None:
            return DATA_UNAVAILABLE
        raw = list(mt5.copy_rates(symbol, timeframe, count, timeout_s=timeout_s))
    else:
        if crypto is None:
            return DATA_UNAVAILABLE
        raw = list(crypto.fetch_ohlc(symbol, count=count))

    if not raw:
        return DATA_UNAVAILABLE

    rows = tuple(
        _normalize(item, symbol=symbol, timeframe=timeframe, known_at=known_at) for item in raw
    )
    if any(row is None for row in rows):
        return DATA_UNAVAILABLE
    sink.write(tuple(row for row in rows if row is not None))
    return "OK"


def _normalize(
    rate: Mapping[str, object], *, symbol: str, timeframe: str, known_at: datetime
) -> dict[str, object] | None:
    try:
        bar_open = rate.get("time")
        if isinstance(bar_open, datetime):
            open_at = bar_open
        else:
            open_at = datetime.fromtimestamp(int(str(rate["time"])), tz=UTC)
        if open_at.tzinfo is None:
            return None
        return {
            "symbol": symbol,
            "timeframe": timeframe,
            "bar_open": open_at,
            "open": Decimal(str(rate["open"])),
            "high": Decimal(str(rate["high"])),
            "low": Decimal(str(rate["low"])),
            "close": Decimal(str(rate["close"])),
            "source": "MT5" if symbol in MT5_SYMBOLS else "PUBLIC",
            "known_at": known_at,
        }
    except (KeyError, ValueError, TypeError, OSError):
        return None
