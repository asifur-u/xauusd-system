"""Actual vs forecast and revision. No z-score. Missing print is DATA UNAVAILABLE."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta
from decimal import Decimal

DATA_UNAVAILABLE = "DATA UNAVAILABLE"


@dataclass(frozen=True, slots=True)
class Surprise:
    status: str
    actual_vs_forecast: Decimal | str
    actual_vs_previous: Decimal | str
    revision: Decimal | str
    known_at: datetime | None


def event_surprise(
    now: datetime,
    *,
    actual: Decimal | None,
    forecast: Decimal | None,
    previous: Decimal | None,
    revised_previous: Decimal | None,
    known_at: datetime | None,
) -> Surprise:
    """Subtraction only. A blank field stays DATA UNAVAILABLE. No invented scale."""
    if now.utcoffset() != timedelta(0):
        raise ValueError("now must be timezone-aware UTC")
    if known_at is None or known_at.utcoffset() != timedelta(0) or known_at > now:
        return Surprise(
            DATA_UNAVAILABLE, DATA_UNAVAILABLE, DATA_UNAVAILABLE, DATA_UNAVAILABLE, None
        )
    vs_forecast = _delta(actual, forecast)
    vs_previous = _delta(actual, previous)
    revision = _delta(revised_previous, previous)
    status = (
        DATA_UNAVAILABLE
        if vs_forecast == DATA_UNAVAILABLE and vs_previous == DATA_UNAVAILABLE
        else "OK"
    )
    return Surprise(status, vs_forecast, vs_previous, revision, known_at)


def _delta(left: Decimal | None, right: Decimal | None) -> Decimal | str:
    if left is None or right is None:
        return DATA_UNAVAILABLE
    return left - right
