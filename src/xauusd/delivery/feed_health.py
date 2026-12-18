"""Desk feed health from injected statuses. No HTTP. No order."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

from xauusd.data.feeds import FEED_NAMES  # type: ignore[import-untyped]

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
_OK = frozenset({"LIVE", "DELAYED", "STALE", "MISSING", "VERIFIED", DATA_UNAVAILABLE})


@dataclass(frozen=True, slots=True)
class FeedHealth:
    status: str
    rows: tuple[tuple[str, str], ...]
    live_count: int


def feed_health(reported: Mapping[str, str] | None) -> FeedHealth:
    """Eight named feeds. A missing or unknown status is DATA UNAVAILABLE."""
    if reported is None:
        rows = tuple((name, DATA_UNAVAILABLE) for name in FEED_NAMES)
        return FeedHealth(DATA_UNAVAILABLE, rows, 0)
    rows_list: list[tuple[str, str]] = []
    live = 0
    for name in FEED_NAMES:
        value = reported.get(name)
        if value not in _OK:
            value = DATA_UNAVAILABLE
        if value == "LIVE":
            live += 1
        rows_list.append((name, value))
    status = "OK" if live else DATA_UNAVAILABLE
    return FeedHealth(status, tuple(rows_list), live)
