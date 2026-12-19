"""T-078 SMOKE TEST. Not paper. No BUY/SELL. No order."""

from __future__ import annotations

from pathlib import Path

import pytest

from xauusd.validation.smoke import (
    NOT_VALIDATED,
    PAPER,
    SMOKE_TEST,
    SmokeRun,
    start_smoke,
)


def test_label_is_smoke_test_not_paper() -> None:
    got = start_smoke()
    assert got.label == SMOKE_TEST
    assert got.label != PAPER
    assert got.counts_as_paper is False
    assert got.days == 7


def test_win_probability_stays_not_validated() -> None:
    got = start_smoke()
    assert got.historical_win_probability == NOT_VALIDATED


def test_stage1_records_no_buy_sell() -> None:
    got = start_smoke()
    assert got.buy_sell_recorded is False
    assert isinstance(got, SmokeRun)


def test_wrong_length_is_rejected() -> None:
    with pytest.raises(ValueError, match="7 days"):
        start_smoke(days=12 * 7)


def test_module_has_no_order_call() -> None:
    text = Path("src/xauusd/validation/smoke.py").read_text(encoding="utf-8")
    assert "order_send" not in text
