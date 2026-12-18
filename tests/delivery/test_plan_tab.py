"""Plan tab next to Control. Status from plan.json only. No done. No order."""

from pathlib import Path

from xauusd.delivery.desk import DATA_UNAVAILABLE, NO_TRADE, load_plan

ROOT = Path("dashboard")
PLAN = ROOT / "plan.json"


def _html() -> str:
    return (ROOT / "index.html").read_text(encoding="utf-8")


def test_plan_tab_sits_with_now_report_control() -> None:
    text = _html()
    now = text.index('data-tab="now"')
    report = text.index('data-tab="report"')
    control = text.index('data-tab="control"')
    plan = text.index('data-tab="plan"')
    assert now < report < control < plan
    assert 'id="plan"' in text
    assert "NO TRADE" in text


def test_plan_json_statuses_are_only_the_four_labels() -> None:
    board = load_plan()
    assert board.status == "OK"
    assert board.decision == NO_TRADE
    assert board.rows
    allowed = {"review", "assigned", "blocked", "skipped"}
    assert {row.status for row in board.rows} <= allowed
    assert all(row.status != "done" for row in board.rows)
    html = _html()
    for row in board.rows:
        assert row.id in html
        assert f'data-st="{row.status}"' in html


def test_missing_plan_file_is_data_unavailable(tmp_path: Path) -> None:
    missing = tmp_path / "plan.json"
    board = load_plan(missing)
    assert board.status == DATA_UNAVAILABLE
    assert board.rows == ()
    assert board.decision == NO_TRADE


def test_page_has_no_keys_tokens_or_order() -> None:
    start = _html().index('id="plan"')
    end = _html().index('id="report"')
    blob = _html()[start:end] + PLAN.read_text(encoding="utf-8")
    lowered = blob.lower()
    assert "api_key" not in lowered
    assert "token" not in lowered
    assert "github.com" not in lowered
    assert "Place order" not in blob
    assert "order_send" not in blob
    assert "sk-" not in blob
