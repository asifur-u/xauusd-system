"""Chief veto/downgrade. Fake transport. No vendor hardcoded. No key material."""

from pathlib import Path

from xauusd.ai.chief import (
    DATA_UNAVAILABLE,
    DOWNGRADE,
    VETO,
    BlindReport,
    chief_model_id,
    review,
)
from xauusd.ai.claim_verifier import Claim


def _reports(count: int) -> tuple[BlindReport, ...]:
    return tuple(
        BlindReport(claims=(Claim(path="spot", claimed_text="2650.40"),)) for _ in range(count)
    )


def _config(path: Path, model: str) -> Path:
    path.write_text(f"ai:\n  chief_model: {model}\n", encoding="utf-8")
    return path


def test_chief_model_comes_from_config_not_a_vendor_name(tmp_path: Path) -> None:
    path = _config(tmp_path / "config.yaml", "panel-chief-v1")
    assert chief_model_id(path) == "panel-chief-v1"
    assert chief_model_id(_config(tmp_path / "blank.yaml", "CONFIGURE_ME")) is None


def test_under_three_reports_does_not_call(tmp_path: Path) -> None:
    path = _config(tmp_path / "config.yaml", "panel-chief-v1")

    def transport(name: str, body: dict[str, object]) -> dict[str, object]:
        raise AssertionError(name)

    result = review(_reports(2), transport=transport, config_path=path)
    assert result.status == DATA_UNAVAILABLE
    assert result.action is None
    assert result.score_raised is False
    assert result.created_direction is None


def test_unset_chief_model_does_not_pick_a_vendor(tmp_path: Path) -> None:
    path = _config(tmp_path / "config.yaml", "CONFIGURE_ME")

    def transport(name: str, body: dict[str, object]) -> dict[str, object]:
        raise AssertionError(name)

    result = review(_reports(3), transport=transport, config_path=path)
    assert result.status == DATA_UNAVAILABLE


def test_prompt_is_blind_and_veto_or_downgrade_only(tmp_path: Path) -> None:
    path = _config(tmp_path / "config.yaml", "panel-chief-v1")
    seen: list[str] = []

    def transport(name: str, body: dict[str, object]) -> dict[str, object]:
        seen.append(name)
        prompt = str(body["prompt"])
        assert "Report 1" in prompt and "Report 2" in prompt and "Report 3" in prompt
        assert "ChatGPT" not in prompt
        assert "Gemini" not in prompt
        assert "Claude" not in prompt
        assert "DeepSeek" not in prompt
        return {"summary": "differ on spot", "action": "veto"}

    result = review(_reports(3), transport=transport, config_path=path)
    assert seen == ["panel-chief-v1"]
    assert result.status == "REVIEWED"
    assert result.action == VETO
    assert result.summary == "differ on spot"
    assert result.score_raised is False
    assert result.created_direction is None


def test_upgrade_or_new_side_is_dropped(tmp_path: Path) -> None:
    path = _config(tmp_path / "config.yaml", "panel-chief-v1")

    def transport(name: str, body: dict[str, object]) -> dict[str, object]:
        return {"summary": "upgrade to BUY", "action": "UPGRADE"}

    result = review(_reports(3), transport=transport, config_path=path)
    assert result.status == DATA_UNAVAILABLE
    assert result.created_direction is None
    assert result.score_raised is False


def test_downgrade_is_allowed(tmp_path: Path) -> None:
    path = _config(tmp_path / "config.yaml", "panel-chief-v1")

    def transport(name: str, body: dict[str, object]) -> dict[str, object]:
        return {"summary": "agree on claims", "action": DOWNGRADE}

    result = review(_reports(4), transport=transport, config_path=path)
    assert result.action == DOWNGRADE
    assert result.score_raised is False


def test_repo_config_does_not_name_a_vendor() -> None:
    assert chief_model_id() is None


def test_no_transport_stays_unavailable(tmp_path: Path) -> None:
    path = _config(tmp_path / "config.yaml", "panel-chief-v1")
    result = review(_reports(3), transport=None, config_path=path)
    assert result.status == DATA_UNAVAILABLE
