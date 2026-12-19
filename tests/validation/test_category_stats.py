"""Category rates stay hidden under 100. Win probability stays NOT VALIDATED."""

from decimal import Decimal

from xauusd.validation.category_stats import (
    DATA_UNAVAILABLE,
    INSUFFICIENT,
    NOT_VALIDATED,
    ClosedSignal,
    category_stats,
)


def test_short_band_is_insufficient() -> None:
    rows = tuple(ClosedSignal("NORMAL", Decimal("1")) for _ in range(3))
    board = {item.category: item for item in category_stats(rows)}
    assert board["NORMAL"].status == INSUFFICIENT
    assert board["NORMAL"].win_rate == DATA_UNAVAILABLE
    assert board["PERFECT"].historical_win_probability == NOT_VALIDATED


def test_missing_rows_are_unavailable() -> None:
    assert category_stats(None)[0].status == DATA_UNAVAILABLE
