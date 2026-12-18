"""Under 100 closed trades stays INSUFFICIENT. Win probability stays NOT VALIDATED."""

from decimal import Decimal

from xauusd.validation.performance import (
    DATA_UNAVAILABLE,
    INSUFFICIENT,
    NOT_VALIDATED,
    ClosedR,
    performance,
)


def _row(r: str) -> ClosedR:
    return ClosedR("BUY", Decimal(r))


def test_short_sample_hides_rates() -> None:
    board = performance(tuple(_row("1") for _ in range(99)))
    assert board.status == INSUFFICIENT
    assert board.win_rate == DATA_UNAVAILABLE
    assert board.historical_win_probability == NOT_VALIDATED


def test_hundred_trades_keep_probability_unvalidated() -> None:
    rows = tuple(_row("1") if i % 2 == 0 else _row("-1") for i in range(100))
    board = performance(rows)
    assert board.status == "OK"
    assert board.sample_size == 100
    assert board.win_rate == Decimal("0.5")
    assert board.profit_factor == Decimal(1)
    assert board.historical_win_probability == NOT_VALIDATED


def test_missing_rows_are_unavailable() -> None:
    assert performance(None).status == DATA_UNAVAILABLE
