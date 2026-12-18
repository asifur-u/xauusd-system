"""24h / 48h / 7d calendar from injected rows. No vendor. No invented print."""

from datetime import UTC, datetime, timedelta

import pytest

from xauusd.data.calendar import DATA_UNAVAILABLE, CalendarEvent, load_calendar

_NOW = datetime(2026, 12, 19, 12, 0, tzinfo=UTC)


def _event(hours: int, name: str = "CPI") -> CalendarEvent:
    when = _NOW + timedelta(hours=hours)
    return CalendarEvent(
        name=name,
        country="US",
        currency="USD",
        event_at=when,
        previous=None,
        forecast=None,
        actual=None,
        impact="HIGH",
        source="injected",
        known_at=_NOW,
        release_status="SCHEDULED",
    )


def test_missing_rows_are_data_unavailable() -> None:
    board = load_calendar(_NOW, None)
    assert board.status == DATA_UNAVAILABLE
    assert board.next_24h == ()
    assert board.next_7d == ()


def test_windows_split_injected_rows() -> None:
    rows = (_event(6), _event(30), _event(80))
    board = load_calendar(_NOW, rows)
    assert board.status == "OK"
    assert [item.event_at for item in board.next_24h] == [rows[0].event_at]
    assert len(board.next_48h) == 2
    assert len(board.next_7d) == 3
    assert all(item.actual is None for item in board.next_7d)


def test_named_vendor_is_rejected() -> None:
    with pytest.raises(ValueError, match="vendor"):
        load_calendar(_NOW, (), vendor="ForexFactory")


def test_naive_now_raises() -> None:
    with pytest.raises(ValueError):
        load_calendar(_NOW.replace(tzinfo=None), ())
