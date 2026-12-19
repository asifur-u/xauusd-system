"""Proof page text comes from the modules. No invented backtest."""

from pathlib import Path

from xauusd.delivery.desk import NO_TRADE, proof_lines


def test_proof_html_matches_the_modules() -> None:
    html = Path("dashboard/index.html").read_text(encoding="utf-8")
    blob = html[html.index('id="proof"') : html.index("<footer>")]
    for line in proof_lines():
        assert line in blob
    assert "NOT VALIDATED" in blob
    assert NO_TRADE in blob
    assert "order_send" not in blob
