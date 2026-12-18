"""Control Room next to Now/Report. No keys. No order. Stage 1 NO TRADE."""

from pathlib import Path

from xauusd.delivery.desk import ANALYST_CARDS, DATA_UNAVAILABLE, NO_TRADE, control_room

ROOT = Path("dashboard")


def _html() -> str:
    return (ROOT / "index.html").read_text(encoding="utf-8")


def _css() -> str:
    return (ROOT / "styles.css").read_text(encoding="utf-8")


def test_control_tab_sits_with_now_and_report() -> None:
    text = _html()
    now = text.index('data-tab="now"')
    report = text.index('data-tab="report"')
    control = text.index('data-tab="control"')
    assert now < report < control
    assert 'id="control"' in text


def test_layout_slots() -> None:
    text = _html()
    assert "CURRENT VERDICT" in text or "Decision" in text
    assert "Why steps" in text
    assert "Chief" in text
    assert "Mismatch log" in text
    assert "Integrity" in text
    for name in ANALYST_CARDS:
        assert name in text
    assert "Grok" not in text
    assert "Mistral" not in text
    assert "Qwen" not in text


def test_missing_reports_and_stage_one() -> None:
    room = control_room()
    assert room.decision == NO_TRADE
    assert room.chief == DATA_UNAVAILABLE
    assert set(room.reports) == set(ANALYST_CARDS)
    assert all(value == DATA_UNAVAILABLE for value in room.reports.values())
    html = _html()
    assert "NO TRADE" in html
    assert "DATA UNAVAILABLE" in html
    assert "Place order" not in html
    assert "order_send" not in html


def test_no_keys_equity_or_tokens_on_the_page() -> None:
    html = _html()
    start = html.index('id="control"')
    end = html.index('id="report"')
    blob = html[start:end]
    lowered = blob.lower()
    assert "api_key" not in lowered
    assert "token" not in lowered
    assert "equity" not in lowered
    assert "sk-" not in blob
