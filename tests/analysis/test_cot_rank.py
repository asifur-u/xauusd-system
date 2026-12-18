"""COT rank. Short history does not invent a percentile."""

from datetime import date
from decimal import Decimal

from xauusd.analysis.cot_rank import DATA_UNAVAILABLE, CotNet, rank_cot

_ASOF = date(2026, 12, 16)


def _rows(n: int) -> tuple[CotNet, ...]:
    start = date(2020, 1, 7)
    return tuple(CotNet(date.fromordinal(start.toordinal() + 7 * i), Decimal(i)) for i in range(n))


def test_missing_history_is_unavailable() -> None:
    board = rank_cot(None, as_of=_ASOF)
    assert board.status == DATA_UNAVAILABLE
    assert board.percentile_3y == DATA_UNAVAILABLE


def test_two_weeks_have_change_not_percentile() -> None:
    board = rank_cot(_rows(2), as_of=_ASOF)
    assert board.weekly_change == Decimal(1)
    assert board.percentile_3y == DATA_UNAVAILABLE
    assert board.percentile_5y == DATA_UNAVAILABLE


def test_three_year_window_only() -> None:
    board = rank_cot(_rows(156), as_of=_ASOF)
    assert board.percentile_3y == Decimal("100.00")
    assert board.percentile_5y == DATA_UNAVAILABLE


def test_duplicate_week_is_unavailable() -> None:
    row = CotNet(_ASOF, Decimal(1))
    assert rank_cot((row, row), as_of=_ASOF).status == DATA_UNAVAILABLE
