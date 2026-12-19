"""BTC and ETH research candles. Exchange must be named by the owner. No keys."""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from datetime import datetime, timedelta
from decimal import Decimal

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
PHASE1 = ("BTCUSDT", "ETHUSDT")
Transport = Callable[[str], Sequence[Mapping[str, object]] | None]


@dataclass(frozen=True, slots=True)
class CryptoCandle:
    symbol: str
    known_at: datetime
    open: Decimal
    high: Decimal
    low: Decimal
    close: Decimal


def collect_crypto(
    symbol: str,
    *,
    exchange: str | None,
    transport: Transport | None,
    now: datetime,
) -> tuple[CryptoCandle, ...] | str:
    """No HTTP when the exchange is unset. Missing bar is DATA UNAVAILABLE."""
    if now.utcoffset() != timedelta(0):
        raise ValueError("now must be timezone-aware UTC")
    if symbol not in PHASE1:
        return DATA_UNAVAILABLE
    if exchange is None or not str(exchange).strip() or str(exchange).strip() == "CONFIGURE_ME":
        return DATA_UNAVAILABLE
    if transport is None:
        return DATA_UNAVAILABLE
    payload = transport(symbol)
    if not payload:
        return DATA_UNAVAILABLE
    rows: list[CryptoCandle] = []
    for item in payload:
        candle = _row(symbol, item)
        if candle is None:
            return DATA_UNAVAILABLE
        rows.append(candle)
    return tuple(rows)


def _row(symbol: str, item: Mapping[str, object]) -> CryptoCandle | None:
    known_at = item.get("known_at")
    if not isinstance(known_at, datetime) or known_at.utcoffset() != timedelta(0):
        return None
    try:
        open_ = Decimal(str(item["open"]))
        high = Decimal(str(item["high"]))
        low = Decimal(str(item["low"]))
        close = Decimal(str(item["close"]))
    except Exception:
        return None
    if high < low:
        return None
    return CryptoCandle(symbol, known_at, open_, high, low, close)
