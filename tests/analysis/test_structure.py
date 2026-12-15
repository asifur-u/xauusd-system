"""T-013 closed-candle fractal and Wilder ATR."""

from decimal import Decimal

from xauusd.analysis.structure import (
    DATA_UNAVAILABLE,
    ClosedBar,
    SwingKind,
    SwingLabel,
    swings,
    wilder_atr,
)


def _bar(high: str, low: str, close: str | None = None) -> ClosedBar:
    return ClosedBar(Decimal(high), Decimal(low), Decimal(close if close else high))


def test_strict_fractal_and_labels() -> None:
    bars = [
        _bar("10", "8"),
        _bar("11", "7"),
        _bar("20", "2"),
        _bar("12", "6"),
        _bar("11", "5"),
        _bar("13", "4"),
        _bar("18", "1"),
        _bar("12", "5"),
        _bar("10", "6"),
    ]
    found = swings(bars)
    assert [(item.index, item.kind, item.label) for item in found] == [
        (2, SwingKind.HIGH, None),
        (2, SwingKind.LOW, None),
        (6, SwingKind.HIGH, SwingLabel.LH),
        (6, SwingKind.LOW, SwingLabel.LL),
    ]


def test_tie_is_not_a_swing() -> None:
    bars = [_bar("1", "1"), _bar("5", "5"), _bar("4", "4"), _bar("5", "5"), _bar("1", "1")]
    assert swings(bars) == ()


def test_same_closed_bars_same_labels_and_forming_bar_waits() -> None:
    early = [_bar("1", "1"), _bar("2", "1"), _bar("6", "1"), _bar("3", "1")]
    assert swings(early) == ()
    closed = [*early, _bar("2", "1"), _bar("1", "1")]
    once = swings(closed)
    assert once == swings(closed)
    assert len(once) == 1
    assert once[0].index == 2
    assert once[0].label is None
    extended = [*closed, _bar("9", "1"), _bar("1", "1"), _bar("1", "1")]
    later = swings(extended)
    assert later[0] == once[0]
    assert later[1].index == 6
    assert later[1].kind is SwingKind.HIGH
    assert later[1].label is SwingLabel.HH


def test_equal_repeat_swing_has_no_label() -> None:
    bars = [
        _bar("3", "2"),
        _bar("3", "2"),
        _bar("5", "1"),
        _bar("3", "2"),
        _bar("3", "2"),
        _bar("3", "2"),
        _bar("5", "1"),
        _bar("3", "2"),
        _bar("3", "2"),
    ]
    found = swings(bars)
    assert [item.label for item in found] == [None, None, None, None]


def test_higher_low() -> None:
    bars = [
        _bar("3", "3"),
        _bar("3", "3"),
        _bar("4", "1"),
        _bar("3", "3"),
        _bar("3", "3"),
        _bar("3", "3"),
        _bar("4", "2"),
        _bar("3", "3"),
        _bar("3", "3"),
    ]
    lows = [item for item in swings(bars) if item.kind is SwingKind.LOW]
    assert [item.label for item in lows] == [None, SwingLabel.HL]


def test_atr_needs_fourteen_true_ranges_then_wilder() -> None:
    flat = [_bar("10", "8", "9") for _ in range(15)]
    assert wilder_atr(flat[:14]) == DATA_UNAVAILABLE
    assert wilder_atr(flat) == Decimal(2)
    nxt = [*flat, _bar("13", "9", "9")]
    assert wilder_atr(nxt) == Decimal(30) / Decimal(14)
