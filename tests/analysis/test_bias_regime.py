"""One print does not move bias. Regime tags are not a gold forecast."""

from xauusd.analysis.bias_regime import DATA_UNAVAILABLE, fundamental_bias, macro_regime


def test_single_print_keeps_prior() -> None:
    board = fundamental_bias(prior="NEUTRAL", proposed="STRONG BULLISH", prints=1)
    assert board.bias == "NEUTRAL"
    assert board.changed is False


def test_single_print_without_prior_is_unavailable() -> None:
    board = fundamental_bias(prior=None, proposed="BULLISH", prints=1)
    assert board.status == DATA_UNAVAILABLE


def test_two_prints_accept_a_named_label() -> None:
    board = fundamental_bias(prior="NEUTRAL", proposed="BULLISH", prints=2)
    assert board.bias == "BULLISH"
    assert board.changed is True


def test_regime_does_not_promise_gold() -> None:
    board = macro_regime(inflation="HIGH", growth="WEAK", policy="TIGHT", cycle="SLOWDOWN")
    assert board.status == "OK"
    assert board.gold_history == DATA_UNAVAILABLE


def test_blank_regime_is_unavailable() -> None:
    assert macro_regime(inflation=None, growth="STRONG", policy="EASING").status == DATA_UNAVAILABLE
