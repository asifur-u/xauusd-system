"""Session high and low. Owner clocks with zoneinfo DST. No order."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import UTC, datetime, time, timedelta
from decimal import Decimal
from zoneinfo import ZoneInfo

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
NAMES = ("Asia", "London", "NewYork", "Overlap")
ASIA = (time(0, 0), time(8, 0))
LONDON = ("Europe/London", time(8, 0), time(17, 0))
NEW_YORK = ("America/New_York", time(8, 0), time(17, 0))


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
    """Named clocks when windows is None. Caller windows stay for tests."""
    if now.utcoffset() != timedelta(0):
        raise ValueError("now must be timezone-aware UTC")
    if bars is None:
        return tuple(_gap(name) for name in NAMES)
    spans = _caller_spans(now, windows) if windows else _owner_spans(now)
    rows: list[SessionStat] = []
    for name in NAMES:
        span = spans.get(name)
        if span is None:
            rows.append(_gap(name))
            continue
        begin, finish = span
        inside = [
            bar
            for bar in bars
            if bar.known_at.utcoffset() == timedelta(0)
            and begin <= bar.known_at < finish
            and bar.known_at <= now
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


def _owner_spans(now: datetime) -> dict[str, tuple[datetime, datetime]]:
    asia = _span(now, ASIA[0], ASIA[1])
    london = _zone_span(now, LONDON[0], LONDON[1], LONDON[2])
    york = _zone_span(now, NEW_YORK[0], NEW_YORK[1], NEW_YORK[2])
    rows: dict[str, tuple[datetime, datetime]] = {
        "Asia": asia,
        "London": london,
        "NewYork": york,
    }
    overlap = _intersect(london, york)
    if overlap is not None:
        rows["Overlap"] = overlap
    return rows


def _caller_spans(
    now: datetime, windows: Mapping[str, tuple[time, time]]
) -> dict[str, tuple[datetime, datetime]]:
    rows: dict[str, tuple[datetime, datetime]] = {}
    for name in NAMES:
        window = windows.get(name)
        if window is None:
            continue
        rows[name] = _span(now, window[0], window[1])
    return rows


def _zone_span(now: datetime, zone: str, start: time, end: time) -> tuple[datetime, datetime]:
    tz = ZoneInfo(zone)
    local = now.astimezone(tz)
    begin_local = datetime.combine(local.date(), start, tzinfo=tz)
    end_local = datetime.combine(local.date(), end, tzinfo=tz)
    if local < begin_local:
        begin_local -= timedelta(days=1)
        end_local -= timedelta(days=1)
    return begin_local.astimezone(UTC), end_local.astimezone(UTC)


def _intersect(
    left: tuple[datetime, datetime], right: tuple[datetime, datetime]
) -> tuple[datetime, datetime] | None:
    begin = max(left[0], right[0])
    finish = min(left[1], right[1])
    if begin < finish:
        return begin, finish
    return None


def _span(now: datetime, start: time, end: time) -> tuple[datetime, datetime]:
    """One UTC interval: the current or last completed session, not every past day."""
    start_dt = datetime.combine(now.date(), start, tzinfo=now.tzinfo)
    end_dt = datetime.combine(now.date(), end, tzinfo=now.tzinfo)
    if start <= end:
        if now < start_dt:
            start_dt -= timedelta(days=1)
            end_dt -= timedelta(days=1)
        return start_dt, end_dt
    if now.time() >= start:
        return start_dt, end_dt + timedelta(days=1)
    return start_dt - timedelta(days=1), end_dt


def _gap(name: str) -> SessionStat:
    return SessionStat(name, DATA_UNAVAILABLE, DATA_UNAVAILABLE, DATA_UNAVAILABLE)
