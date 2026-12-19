"""Return stdev only. AI guess stays empty. No annualization factor."""

from decimal import Decimal

from xauusd.analysis.quant_stats import DATA_UNAVAILABLE, METHOD, quant_stats


def test_blank_version_is_unavailable() -> None:
    board = quant_stats((Decimal(1), Decimal(2), Decimal(3)), model_version="  ")
    assert board.status == DATA_UNAVAILABLE
    assert board.ai_guess == DATA_UNAVAILABLE


def test_three_closes_have_stdev_and_no_ai_number() -> None:
    board = quant_stats((Decimal(100), Decimal(110), Decimal(99)), model_version="q-1")
    assert board.status == "OK"
    assert board.method == METHOD
    assert isinstance(board.sample_stdev, Decimal)
    assert board.observations == 2
    assert board.ai_guess == DATA_UNAVAILABLE


def test_short_series_is_unavailable() -> None:
    assert quant_stats((Decimal(100), Decimal(101)), model_version="q-1").status == DATA_UNAVAILABLE
