"""Session high and low from caller windows. No clock is hardcoded. No order."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import datetime, time, timedelta
from decimal import Decimal

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
NAMES = ("Asia", "London", "NewYork", "Overlap")


@dataclass(frozen=True, slots=True)
class Bar:
    known_at: datetime
    high: Decimal
    low: Decimal


@dataclass(frozen=True, slots=True)
class SessionStat:
    name: str
    status: str
    high: Decimal | str
    low: Decimal | str


def session_stats(
    now: datetime,
    windows: Mapping[str, tuple[time, time]] | None,
    bars: Sequence[Bar] | None,
) -> tuple[SessionStat, ...]:
    """Unset windows stay DATA UNAVAILABLE. Hours come from the caller, not this file."""
    if now.utcoffset() != timedelta(0):
        raise ValueError("now must be timezone-aware UTC")
    if not windows or bars is None:
        return tuple(_gap(name) for name in NAMES)
    rows: list[SessionStat] = []
    for name in NAMES:
        window = windows.get(name)
        if window is None:
            rows.append(_gap(name))
            continue
        start, end = window
        inside = [
            bar
            for bar in bars
            if bar.known_at.utcoffset() == timedelta(0)
            and bar.known_at <= now
            and _inside(bar.known_at.time(), start, end)
            and bar.high >= bar.low
        ]
        if not inside:
            rows.append(_gap(name))
            continue
        rows.append(
            SessionStat(
                name,
                "OK",
                max(bar.high for bar in inside),
                min(bar.low for bar in inside),
            )
        )
    return tuple(rows)


def _inside(stamp: time, start: time, end: time) -> bool:
    if start <= end:
        return start <= stamp < end
    return stamp >= start or stamp < end


def _gap(name: str) -> SessionStat:
    return SessionStat(name, DATA_UNAVAILABLE, DATA_UNAVAILABLE, DATA_UNAVAILABLE)
