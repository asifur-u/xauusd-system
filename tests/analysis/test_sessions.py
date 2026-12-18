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


def test_naive_now_raises() -> None:
    with pytest.raises(ValueError):
        session_stats(_NOW.replace(tzinfo=None), None, ())
