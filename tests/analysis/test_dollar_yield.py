"""Dollar/yield last-vs-prior. No correlation window. No trade."""

from datetime import UTC, datetime, timedelta
from decimal import Decimal

import pytest

from xauusd.analysis.dollar_yield import DATA_UNAVAILABLE, DOWN, FLAT, UP, Print, dollar_yield_board

_NOW = datetime(2026, 12, 19, 12, 0, tzinfo=UTC)


def _p(hours: int, value: str) -> Print:
    return Print(_NOW - timedelta(hours=hours), Decimal(value))


def test_missing_series_is_data_unavailable() -> None:
    board = dollar_yield_board(_NOW, dxy=None, two_y=None, ten_y=None, real_yield=None)
    assert board.status == DATA_UNAVAILABLE
    assert board.dxy == DATA_UNAVAILABLE
    assert board.gold_dxy_correlation == DATA_UNAVAILABLE


def test_last_vs_prior_directions() -> None:
    board = dollar_yield_board(
        _NOW,
        dxy=(_p(2, "104"), _p(1, "105")),
        two_y=(_p(2, "4.10"), _p(1, "4.00")),
        ten_y=(_p(2, "4.20"), _p(1, "4.20")),
        real_yield=(_p(2, "1.80"), _p(1, "1.70")),
    )
    assert board.dxy == UP
    assert board.two_y == DOWN
    assert board.ten_y == FLAT
    assert board.real_yield == DOWN
    assert board.nominal_minus_real == Decimal("2.50")
    assert board.gold_dxy_correlation == DATA_UNAVAILABLE


def test_single_print_is_unavailable() -> None:
    board = dollar_yield_board(
        _NOW,
        dxy=(_p(1, "105"),),
        two_y=None,
        ten_y=None,
        real_yield=None,
    )
    assert board.dxy == DATA_UNAVAILABLE


def test_naive_now_raises() -> None:
    with pytest.raises(ValueError):
        dollar_yield_board(
            _NOW.replace(tzinfo=None),
            dxy=None,
            two_y=None,
            ten_y=None,
            real_yield=None,
        )
