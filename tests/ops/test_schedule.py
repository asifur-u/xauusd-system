"""One hourly run per UTC hour. Pause and a closed flag skip the job."""

from datetime import UTC, datetime, timedelta, timezone

import pytest

from xauusd.ops.schedule import run_hourly

_NOW = datetime(2026, 12, 16, 8, 15, tzinfo=UTC)


def test_same_hour_runs_once() -> None:
    seen: set[datetime] = set()
    calls: list[str] = []
    assert run_hourly(_NOW, seen, lambda: calls.append("a")) is True
    assert run_hourly(_NOW + timedelta(minutes=10), seen, lambda: calls.append("b")) is False
    assert calls == ["a"]


def test_next_hour_runs_again() -> None:
    seen: set[datetime] = set()
    calls: list[str] = []
    run_hourly(_NOW, seen, lambda: calls.append("a"))
    later = _NOW + timedelta(hours=1)
    assert run_hourly(later, seen, lambda: calls.append("b")) is True
    assert calls == ["a", "b"]


def test_pause_and_disabled_skip() -> None:
    seen: set[datetime] = set()
    calls: list[str] = []
    assert run_hourly(_NOW, seen, lambda: calls.append("p"), paused=True) is False
    assert run_hourly(_NOW, seen, lambda: calls.append("d"), enabled=False) is False
    assert calls == []
    assert seen == set()


def test_naive_clock_raises() -> None:
    with pytest.raises(ValueError):
        run_hourly(datetime(2026, 12, 16, 8, 0), set(), lambda: None)  # noqa: DTZ001


def test_plus_6_maps_to_the_utc_hour() -> None:
    seen: set[datetime] = set()
    local = datetime(2026, 12, 16, 14, 5, tzinfo=timezone(timedelta(hours=6)))
    assert run_hourly(local, seen, lambda: None) is True
    assert seen == {datetime(2026, 12, 16, 8, 0, tzinfo=UTC)}
