"""T-076 desk shell. Layout only. No order. No invented live quote."""

from pathlib import Path

ROOT = Path("dashboard")


def _html() -> str:
    return (ROOT / "index.html").read_text(encoding="utf-8")


def test_manual_only_and_no_trade() -> None:
    text = _html()
    assert "MANUAL TRADING ONLY" in text
    assert "NO TRADE" in text
    assert "order_send" not in text
    assert "Place order" not in text


def test_missing_feeds_are_data_unavailable() -> None:
    text = _html()
    assert "DATA UNAVAILABLE" in text
    assert "NOT VALIDATED" in text
    assert "4,231.40" not in text


def test_all_slots_exist() -> None:
    text = _html()
    for label in (
        "11 safety checks",
        "Data health",
        "A to J",
        "Risk guard",
        "Trade plan",
        "MT5 prices",
        "Economic calendar",
        "Yields and dollar index",
        "News headlines",
        "COT positions",
    ):
        assert label in text
