"""Major dollar pairs from an injected MT5 read. No vendor HTTP. No order."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from datetime import datetime, timedelta
from decimal import Decimal

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
PAIRS = ("EURUSD", "USDJPY", "GBPUSD", "USDCHF", "USDCNH")


@dataclass(frozen=True, slots=True)
class FxQuote:
    symbol: str
    status: str
    bid: Decimal | str
    known_at: datetime | None


def read_fx_pairs(
    now: datetime,
    ticks: Mapping[str, Decimal | None] | None,
) -> tuple[FxQuote, ...]:
    """Five named pairs. A missing bid is DATA UNAVAILABLE. USDCNH may be absent."""
    if now.utcoffset() != timedelta(0):
        raise ValueError("now must be timezone-aware UTC")
    if ticks is None:
        return tuple(_gap(symbol) for symbol in PAIRS)
    rows: list[FxQuote] = []
    for symbol in PAIRS:
        bid = ticks.get(symbol)
        if not isinstance(bid, Decimal) or bid <= 0:
            rows.append(_gap(symbol))
            continue
        rows.append(FxQuote(symbol, "OK", bid, now))
    return tuple(rows)


def _gap(symbol: str) -> FxQuote:
    return FxQuote(symbol, DATA_UNAVAILABLE, DATA_UNAVAILABLE, None)
