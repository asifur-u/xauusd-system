"""No hardcoded session clock. Missing windows are DATA UNAVAILABLE."""

from datetime import UTC, datetime, time
from decimal import Decimal

import pytest

from xauusd.analysis.sessions import DATA_UNAVAILABLE, NAMES, Bar, session_stats

_NOW = datetime(2026, 12, 19, 15, 0, tzinfo=UTC)


def test_unset_windows_are_unavailable() -> None:
    rows = session_stats(_NOW, None, ())
    assert tuple(row.name for row in rows) == NAMES
    assert all(row.status == DATA_UNAVAILABLE for row in rows)


def test_caller_window_uses_only_bars_inside_it() -> None:
    bars = (
        Bar(datetime(2026, 12, 19, 8, 0, tzinfo=UTC), Decimal("10"), Decimal("9")),
        Bar(datetime(2026, 12, 19, 14, 0, tzinfo=UTC), Decimal("12"), Decimal("11")),
    )
    windows = {"London": (time(13, 0), time(16, 0))}
    rows = {row.name: row for row in session_stats(_NOW, windows, bars)}
    assert rows["London"].high == Decimal("12")
    assert rows["London"].low == Decimal("11")
    assert rows["Asia"].status == DATA_UNAVAILABLE


def test_same_clock_on_two_days_uses_latest_span() -> None:
    bars = (
        Bar(datetime(2026, 12, 18, 14, 0, tzinfo=UTC), Decimal("990"), Decimal("10")),
        Bar(datetime(2026, 12, 19, 14, 0, tzinfo=UTC), Decimal("12"), Decimal("11")),
    )
    windows = {"London": (time(13, 0), time(16, 0))}
    rows = {row.name: row for row in session_stats(_NOW, windows, bars)}
    assert rows["London"].high == Decimal("12")
    assert rows["London"].low == Decimal("11")


def test_dst_moves_overlap_start() -> None:
    winter = datetime(2026, 1, 15, 15, 0, tzinfo=UTC)
    summer = datetime(2026, 7, 15, 15, 0, tzinfo=UTC)
    winter_bar = Bar(datetime(2026, 1, 15, 12, 30, tzinfo=UTC), Decimal("2"), Decimal("1"))
    summer_bar = Bar(datetime(2026, 7, 15, 12, 30, tzinfo=UTC), Decimal("2"), Decimal("1"))
    cold = {row.name: row for row in session_stats(winter, None, (winter_bar,))}
    hot = {row.name: row for row in session_stats(summer, None, (summer_bar,))}
    assert cold["Overlap"].status == DATA_UNAVAILABLE
    assert hot["Overlap"].status == "OK"
    assert hot["Overlap"].high == Decimal("2")


def test_naive_now_raises() -> None:
    with pytest.raises(ValueError):
        session_stats(_NOW.replace(tzinfo=None), None, ())
