"""Upcoming calendar windows. No vendor picked. Missing feed is DATA UNAVAILABLE."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import datetime, timedelta

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
WINDOWS = (timedelta(hours=24), timedelta(hours=48), timedelta(days=7))


@dataclass(frozen=True, slots=True)
class CalendarEvent:
    name: str
    country: str
    currency: str
    event_at: datetime
    previous: str | None
    forecast: str | None
    actual: str | None
    impact: str
    source: str
    known_at: datetime
    release_status: str


@dataclass(frozen=True, slots=True)
class CalendarBoard:
    status: str
    next_24h: tuple[CalendarEvent, ...]
    next_48h: tuple[CalendarEvent, ...]
    next_7d: tuple[CalendarEvent, ...]


def load_calendar(
    now: datetime,
    events: Sequence[CalendarEvent] | None = None,
    *,
    vendor: str | None = None,
) -> CalendarBoard:
    """Filter injected rows into 24h / 48h / 7d. No vendor means no HTTP."""
    if now.utcoffset() != timedelta(0):
        raise ValueError("now must be timezone-aware UTC")
    if vendor is not None:
        raise ValueError("calendar vendor is not named in the spec")
    if events is None:
        return CalendarBoard(DATA_UNAVAILABLE, (), (), ())
    horizon_7 = now + WINDOWS[2]
    upcoming = tuple(
        item
        for item in events
        if item.event_at.tzinfo is not None
        and item.event_at.utcoffset() == timedelta(0)
        and now <= item.event_at < horizon_7
    )
    return CalendarBoard(
        status="OK",
        next_24h=tuple(item for item in upcoming if item.event_at < now + WINDOWS[0]),
        next_48h=tuple(item for item in upcoming if item.event_at < now + WINDOWS[1]),
        next_7d=upcoming,
    )
