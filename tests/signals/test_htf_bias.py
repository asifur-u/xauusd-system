"""T-056 HTF vote. Three labels only. Mix or a gap is NO TRADE."""

from dataclasses import fields

from xauusd.signals.htf_bias import DATA_UNAVAILABLE, NOT_VALIDATED, vote


def test_all_buy_is_buy() -> None:
    got = vote(weekly="BUY", daily="BUY", h4="BUY")
    assert got.direction == "BUY"
    assert got.status != DATA_UNAVAILABLE


def test_all_sell_is_sell() -> None:
    got = vote(weekly="SELL", daily="SELL", h4="SELL")
    assert got.direction == "SELL"
    assert got.status != DATA_UNAVAILABLE


def test_mix_is_no_trade() -> None:
    got = vote(weekly="BUY", daily="SELL", h4="BUY")
    assert got.direction == "NO TRADE"
    assert got.status != DATA_UNAVAILABLE


def test_empty_label_is_data_unavailable() -> None:
    got = vote(weekly="BUY", daily="BUY", h4="")
    assert got.direction == "NO TRADE"
    assert got.status == DATA_UNAVAILABLE


def test_missing_timeframe_is_data_unavailable() -> None:
    got = vote(weekly="BUY", daily="BUY", h4=None)
    assert got.direction == "NO TRADE"
    assert got.status == DATA_UNAVAILABLE


def test_unavailable_label_is_data_unavailable() -> None:
    got = vote(weekly="BUY", daily=DATA_UNAVAILABLE, h4="BUY")
    assert got.direction == "NO TRADE"
    assert got.status == DATA_UNAVAILABLE


def test_all_missing_is_data_unavailable_no_trade() -> None:
    got = vote(weekly=None, daily=None, h4=None)
    assert got.direction == "NO TRADE"
    assert got.status == DATA_UNAVAILABLE


def test_result_has_no_score_and_win_probability_stays_unvalidated() -> None:
    got = vote(weekly="BUY", daily="BUY", h4="BUY")
    names = {item.name for item in fields(got)}
    assert "score" not in names
    assert "win_probability" not in names
    assert NOT_VALIDATED == "NOT VALIDATED"
