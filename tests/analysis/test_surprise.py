"""Actual minus forecast. No z-score."""

from datetime import UTC, datetime
from decimal import Decimal

import pytest

from xauusd.analysis.surprise import DATA_UNAVAILABLE, event_surprise

_NOW = datetime(2026, 12, 19, 12, 0, tzinfo=UTC)


def test_deltas_when_both_sides_exist() -> None:
    board = event_surprise(
        _NOW,
        actual=Decimal("3.2"),
        forecast=Decimal("3.0"),
        previous=Decimal("2.9"),
        revised_previous=Decimal("2.8"),
        known_at=_NOW,
    )
    assert board.actual_vs_forecast == Decimal("0.2")
    assert board.actual_vs_previous == Decimal("0.3")
    assert board.revision == Decimal("-0.1")


def test_missing_forecast_stays_unavailable() -> None:
    board = event_surprise(
        _NOW,
        actual=Decimal("3.2"),
        forecast=None,
        previous=None,
        revised_previous=None,
        known_at=_NOW,
    )
    assert board.actual_vs_forecast == DATA_UNAVAILABLE
    assert board.status == DATA_UNAVAILABLE


def test_naive_now_raises() -> None:
    with pytest.raises(ValueError):
        event_surprise(
            _NOW.replace(tzinfo=None),
            actual=None,
            forecast=None,
            previous=None,
            revised_previous=None,
            known_at=_NOW,
        )
