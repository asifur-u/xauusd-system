"""Key-count gate. No real keys, no HTTP, no equity."""

from __future__ import annotations

from pathlib import Path

import pytest

from xauusd.ai.gate import VoteNotImplemented, gate

_KEYS = (
    "OPENAI_API_KEY",
    "ANTHROPIC_API_KEY",
    "DEEPSEEK_API_KEY",
    "GEMINI_API_KEY",
)


def _env(count: int, *, blank: str = "") -> dict[str, str]:
    env = {name: blank for name in _KEYS}
    env.update({name: "set" for name in _KEYS[:count]})
    env["TWELVEDATA_API_KEY"] = "set"
    return env


def _config(path: Path, minimum: int) -> Path:
    path.write_text(f"ai:\n  consensus_min: {minimum}\n", encoding="utf-8")
    return path


def test_below_min_is_data_unavailable(tmp_path: Path) -> None:
    result = gate(_env(2), config_path=_config(tmp_path / "config.yaml", 3))
    assert result.veto is False
    assert result.status == "DATA UNAVAILABLE"


def test_blank_and_other_keys_do_not_count(tmp_path: Path) -> None:
    env = _env(2)
    env["OPENAI_API_KEY"] = "   "
    env["ANTHROPIC_API_KEY"] = ""
    result = gate(env, config_path=_config(tmp_path / "config.yaml", 1))
    assert result.veto is False
    assert result.status == "DATA UNAVAILABLE"


def test_at_min_stops_for_vote(tmp_path: Path) -> None:
    with pytest.raises(VoteNotImplemented, match="vote not implemented"):
        gate(_env(3), config_path=_config(tmp_path / "config.yaml", 3))


def test_missing_consensus_min_does_not_guess(tmp_path: Path) -> None:
    path = tmp_path / "config.yaml"
    path.write_text("ai: {}\n", encoding="utf-8")
    with pytest.raises(ValueError, match="consensus_min"):
        gate(_env(0), config_path=path)
