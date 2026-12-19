"""PDH/PDL/PWH/PWL from closed UTC bars. BOS/CHoCH/FVG unnamed. No order."""

from datetime import UTC, datetime, timedelta
from decimal import Decimal

import pytest

from xauusd.signals.structure_levels import DATA_UNAVAILABLE, TimedBar, structure_levels

_WED = datetime(2026, 12, 16, 12, 0, tzinfo=UTC)


def _bar(when: datetime, high: str, low: str, close: str | None = None) -> TimedBar:
    hi = Decimal(high)
    lo = Decimal(low)
    return TimedBar(when, hi, lo, Decimal(close) if close else hi)


def test_previous_utc_day_high_and_low() -> None:
    bars = (
        _bar(_WED - timedelta(days=1, hours=2), "2655", "2640"),
        _bar(_WED - timedelta(days=1, hours=1), "2660", "2648"),
        _bar(_WED, "2662", "2650"),
    )
    got = structure_levels(bars)
    assert got.pdh == Decimal("2660")
    assert got.pdl == Decimal("2640")
    assert got.bos == DATA_UNAVAILABLE
    assert got.choch == DATA_UNAVAILABLE
    assert got.fvg == DATA_UNAVAILABLE


def test_previous_utc_week_high_and_low() -> None:
    monday = datetime(2026, 12, 14, 12, 0, tzinfo=UTC)
    prior = monday - timedelta(days=3)
    bars = (
        _bar(prior, "2700", "2600"),
        _bar(monday, "2610", "2605"),
    )
    got = structure_levels(bars)
    assert got.pwh == Decimal("2700")
    assert got.pwl == Decimal("2600")


def test_missing_prior_window_is_data_unavailable() -> None:
    got = structure_levels((_bar(_WED, "1", "0"),))
    assert got.pdh == DATA_UNAVAILABLE
    assert got.pdl == DATA_UNAVAILABLE


def test_naive_clock_raises() -> None:
    with pytest.raises(ValueError):
        TimedBar(_WED.replace(tzinfo=None), Decimal("1"), Decimal("0"), Decimal("1"))


def test_no_buy_sell_or_order_in_module() -> None:
    from pathlib import Path

    text = Path("src/xauusd/signals/structure_levels.py").read_text(encoding="utf-8")
    assert "BUY" not in text
    assert "SELL" not in text
    assert "order_send" not in text
