"""First four analysts. Fake transport only. No key material in this file."""

from datetime import UTC, datetime

import pytest

from xauusd.ai.analyst_runner import (
    DATA_UNAVAILABLE,
    EXTERNAL_UNVERIFIED,
    research_hash,
    run_panel,
)
from xauusd.ai.claim_verifier import FrozenSnapshot

_AT = datetime(2026, 12, 18, 12, 0, tzinfo=UTC)
_FIELDS = {"spot": "2650.40", "atr_14": "12.50"}


def _snapshot() -> FrozenSnapshot:
    return FrozenSnapshot(fields=dict(_FIELDS), known_at=_AT)


def _env(count: int) -> dict[str, str]:
    names = (
        "OPENAI_API_KEY",
        "GEMINI_API_KEY",
        "ANTHROPIC_API_KEY",
        "DEEPSEEK_API_KEY",
    )
    return {name: "set" if index < count else "" for index, name in enumerate(names)}


def _body(stance: str = "NO TRADE", research: bool = False) -> dict[str, object]:
    payload: dict[str, object] = {
        "stance": stance,
        "comment": "spot matches the frozen print",
        "claims": [{"path": "spot", "claimed_text": "2650.40"}],
    }
    if research:
        payload["research"] = [
            {"url": "https://example.test/note", "fetch_hash": "abc", "label": "x"}
        ]
    return payload


def test_fewer_than_three_keys_does_not_call() -> None:
    def transport(name: str, body: dict[str, object]) -> dict[str, object]:
        raise AssertionError(name)

    for count in (0, 2):
        result = run_panel(_env(count), _snapshot(), _AT, transport)
        assert result.status == DATA_UNAVAILABLE
        assert result.reports == ()
        assert result.score_changed is False
        assert result.gate_changed is False


def test_blank_key_does_not_count() -> None:
    env = _env(3)
    env["DEEPSEEK_API_KEY"] = "   "
    seen: list[str] = []

    def transport(name: str, body: dict[str, object]) -> dict[str, object]:
        seen.append(name)
        assert "equity" not in str(body).lower()
        return _body()

    result = run_panel(env, _snapshot(), _AT, transport)
    assert seen == ["ChatGPT", "Gemini", "Claude"]
    assert [item.analyst for item in result.reports] == seen
    assert result.status == "REVEALED"


def test_same_snapshot_hash_then_reveal() -> None:
    def transport(name: str, body: dict[str, object]) -> dict[str, object]:
        text = str(body["prompt"])
        assert "spot=2650.40" in text
        assert "atr_14=12.50" in text
        assert name not in text
        return _body("BUY" if name == "ChatGPT" else "NO TRADE")

    result = run_panel(_env(4), _snapshot(), _AT, transport)
    assert result.status == "REVEALED"
    assert {item.stance for item in result.reports} <= {"BUY", "SELL", "NO TRADE"}
    assert len({item.submit_hash for item in result.reports}) == 4
    assert all(len(item.submit_hash) == 64 for item in result.reports)
    assert result.score_changed is False and result.gate_changed is False


def test_bad_claim_is_dropped_and_can_leave_the_panel_unavailable() -> None:
    def transport(name: str, body: dict[str, object]) -> dict[str, object]:
        if name == "ChatGPT":
            return {
                "stance": "SELL",
                "comment": "spot matches the frozen print",
                "claims": [{"path": "spot", "claimed_text": "9999.00"}],
            }
        return _body()

    result = run_panel(_env(3), _snapshot(), _AT, transport)
    assert result.status == DATA_UNAVAILABLE
    assert result.reports == ()


def test_research_is_external_and_does_not_move_score_or_gate() -> None:
    def transport(name: str, body: dict[str, object]) -> dict[str, object]:
        return _body(research=True)

    result = run_panel(_env(3), _snapshot(), _AT, transport)
    note = result.reports[0].research[0]
    assert note.label == EXTERNAL_UNVERIFIED
    assert note.url == "https://example.test/note"
    assert research_hash(b"page") == research_hash(b"page")
    assert result.score_changed is False
    assert result.gate_changed is False


def test_no_transport_does_not_raise_and_stays_unavailable() -> None:
    result = run_panel(_env(4), _snapshot(), _AT, None)
    assert result.status == DATA_UNAVAILABLE


def test_naive_known_at_raises() -> None:
    snapshot = FrozenSnapshot(fields=dict(_FIELDS), known_at=_AT.replace(tzinfo=None))
    with pytest.raises(ValueError):
        run_panel(_env(0), snapshot, _AT, None)
