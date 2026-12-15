"""XAUUSD price freshness. Green signals need LIVE or VERIFIED."""

from __future__ import annotations

from datetime import timedelta

LIVE = "LIVE"
DELAYED = "DELAYED"
STALE = "STALE"
VERIFIED = "VERIFIED"

_GREEN = frozenset({LIVE, VERIFIED})


def xauusd_price_status(age: timedelta) -> str:
    """Map price age to LIVE, DELAYED, or STALE.

    LIVE is 5 minutes or newer. STALE is older than 15 minutes.
    The minutes between those bounds are DELAYED.
    """
    if age < timedelta(0):
        raise ValueError("age must be non-negative")
    if age <= timedelta(minutes=5):
        return LIVE
    if age <= timedelta(minutes=15):
        return DELAYED
    return STALE


def allows_green(status: str) -> bool:
    """Critical price may back a green signal only when LIVE or VERIFIED."""
    return status in _GREEN
