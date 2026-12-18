"""COT net rank from stored weekly nets. Not live order flow. No trade."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
_WEEKS_3Y = 156
_WEEKS_5Y = 260
_Q = Decimal("0.01")


@dataclass(frozen=True, slots=True)
class CotNet:
    as_of: date
    net: Decimal


@dataclass(frozen=True, slots=True)
class CotRank:
    status: str
    latest_net: Decimal | str
    weekly_change: Decimal | str
    percentile_3y: Decimal | str
    percentile_5y: Decimal | str


def rank_cot(rows: Sequence[CotNet] | None, *, as_of: date) -> CotRank:
    """3y needs 156 weeks, 5y needs 260. Short history stays DATA UNAVAILABLE."""
    if rows is None:
        return _empty()
    ordered = sorted(rows, key=lambda item: item.as_of)
    if any(item.as_of > as_of for item in ordered):
        return _empty()
    if len({item.as_of for item in ordered}) != len(ordered):
        return _empty()
    nets = [item.net for item in ordered]
    if len(nets) < 2:
        return _empty()
    return CotRank(
        status="OK",
        latest_net=nets[-1],
        weekly_change=nets[-1] - nets[-2],
        percentile_3y=_percentile(nets, _WEEKS_3Y),
        percentile_5y=_percentile(nets, _WEEKS_5Y),
    )


def _percentile(nets: list[Decimal], window: int) -> Decimal | str:
    if len(nets) < window:
        return DATA_UNAVAILABLE
    sample = nets[-window:]
    latest = sample[-1]
    hits = sum(1 for value in sample if value <= latest)
    return (Decimal(hits) / Decimal(window) * Decimal(100)).quantize(_Q)


def _empty() -> CotRank:
    return CotRank(
        DATA_UNAVAILABLE,
        DATA_UNAVAILABLE,
        DATA_UNAVAILABLE,
        DATA_UNAVAILABLE,
        DATA_UNAVAILABLE,
    )
