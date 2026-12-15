"""Proposed ATR band from config text. Blank stays unset."""

from decimal import Decimal

import pytest

from xauusd.signals.checks import atr_multiples


def test_proposed_band_parses() -> None:
    assert atr_multiples("1.0", "3.0") == (Decimal("1.0"), Decimal("3.0"))


def test_blank_band_is_unset() -> None:
    assert atr_multiples("", "3.0") is None
    assert atr_multiples(None, None) is None


def test_unordered_band_raises() -> None:
    with pytest.raises(ValueError):
        atr_multiples("3.0", "1.0")
