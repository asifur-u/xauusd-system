"""Losing-streak cut only when the owner passes both numbers. Lot stays put otherwise."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import ROUND_DOWN, Decimal

DATA_UNAVAILABLE = "DATA UNAVAILABLE"


@dataclass(frozen=True, slots=True)
class StreakLot:
    status: str
    lot: Decimal


def apply_streak(
    lot: Decimal,
    *,
    losses: int | None,
    cut_pct: Decimal | None,
    after_n: int | None,
) -> StreakLot:
    """Blank cut or blank streak length does not change the lot."""
    if lot <= 0:
        return StreakLot(DATA_UNAVAILABLE, lot)
    if losses is None or cut_pct is None or after_n is None:
        return StreakLot(DATA_UNAVAILABLE, lot)
    if losses < 0 or after_n < 1 or cut_pct <= 0 or cut_pct >= 100:
        return StreakLot(DATA_UNAVAILABLE, lot)
    if losses < after_n:
        return StreakLot("OK", lot)
    kept = (Decimal(100) - cut_pct) / Decimal(100)
    cut = (lot * kept).quantize(Decimal("0.01"), rounding=ROUND_DOWN)
    if cut <= 0 or cut > lot:
        return StreakLot(DATA_UNAVAILABLE, lot)
    return StreakLot("OK", cut)
