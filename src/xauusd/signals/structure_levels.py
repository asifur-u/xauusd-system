"""Closed-bar PDH/PDL/PWH/PWL. BOS, CHoCH, and FVG stay unnamed in the spec."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from decimal import Decimal

DATA_UNAVAILABLE = "DATA UNAVAILABLE"


@dataclass(frozen=True, slots=True)
class TimedBar:
    known_at: datetime
    high: Decimal
    low: Decimal
    close: Decimal

    def __post_init__(self) -> None:
        if self.known_at.utcoffset() != timedelta(0):
            raise ValueError("known_at must be timezone-aware UTC")
        if self.high < self.low:
            raise ValueError("high below low")


@dataclass(frozen=True, slots=True)
class StructureLevels:
    pdh: Decimal | str
    pdl: Decimal | str
    pwh: Decimal | str
    pwl: Decimal | str
    bos: str
    choch: str
    fvg: str


def structure_levels(bars: tuple[TimedBar, ...]) -> StructureLevels:
    """Previous completed UTC day and week highs/lows. No entry rule."""
    if not bars:
        return StructureLevels(
            DATA_UNAVAILABLE,
            DATA_UNAVAILABLE,
            DATA_UNAVAILABLE,
            DATA_UNAVAILABLE,
            DATA_UNAVAILABLE,
            DATA_UNAVAILABLE,
            DATA_UNAVAILABLE,
        )
    last = max(bar.known_at for bar in bars).astimezone(UTC)
    day_start = last.replace(hour=0, minute=0, second=0, microsecond=0)
    prev_day_start = day_start - timedelta(days=1)
    week_start = day_start - timedelta(days=day_start.weekday())
    prev_week_start = week_start - timedelta(days=7)
    pdh, pdl = _range(bars, prev_day_start, day_start)
    pwh, pwl = _range(bars, prev_week_start, week_start)
    unnamed = DATA_UNAVAILABLE
    return StructureLevels(pdh, pdl, pwh, pwl, unnamed, unnamed, unnamed)


def _range(
    bars: tuple[TimedBar, ...], start: datetime, end: datetime
) -> tuple[Decimal | str, Decimal | str]:
    window = tuple(bar for bar in bars if start <= bar.known_at < end)
    if not window:
        return DATA_UNAVAILABLE, DATA_UNAVAILABLE
    return max(bar.high for bar in window), min(bar.low for bar in window)
