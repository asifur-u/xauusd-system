"""Hourly slot. Celery Beat on the VPS calls this at minute 0. No orders."""

from __future__ import annotations

from collections.abc import Callable
from datetime import UTC, datetime


def hour_start(now: datetime) -> datetime:
    if now.tzinfo is None:
        raise ValueError("now must be timezone-aware")
    utc = now.astimezone(UTC)
    return utc.replace(minute=0, second=0, microsecond=0)


def run_hourly(
    now: datetime,
    seen: set[datetime],
    job: Callable[[], None],
    *,
    enabled: bool = True,
    paused: bool = False,
) -> bool:
    if not enabled or paused:
        return False
    slot = hour_start(now)
    if slot in seen:
        return False
    job()
    seen.add(slot)
    return True
