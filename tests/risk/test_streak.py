"""No cut until both the percent and the streak length are passed in."""

from decimal import Decimal

from xauusd.risk.streak import DATA_UNAVAILABLE, apply_streak


def test_blank_cut_leaves_the_lot() -> None:
    board = apply_streak(Decimal("1.00"), losses=5, cut_pct=None, after_n=None)
    assert board.status == DATA_UNAVAILABLE
    assert board.lot == Decimal("1.00")


def test_cut_does_not_round_lot_up() -> None:
    board = apply_streak(
        Decimal("0.006"),
        losses=3,
        cut_pct=Decimal("10"),
        after_n=3,
    )
    assert board.status == DATA_UNAVAILABLE
    assert board.lot == Decimal("0.006")


def test_named_cut_reduces_after_the_named_streak() -> None:
    board = apply_streak(
        Decimal("1.00"),
        losses=3,
        cut_pct=Decimal("50"),
        after_n=3,
    )
    assert board.status == "OK"
    assert board.lot == Decimal("0.50")
