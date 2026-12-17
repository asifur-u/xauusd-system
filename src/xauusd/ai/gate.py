"""Stop model calls when fewer than ai.consensus_min provider keys are set."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path

import yaml

_CONFIG = Path("config/config.yaml")
_PROVIDER_KEYS = (
    "OPENAI_API_KEY",
    "ANTHROPIC_API_KEY",
    "DEEPSEEK_API_KEY",
    "GEMINI_API_KEY",
)
_UNAVAILABLE = "DATA UNAVAILABLE"


class VoteNotImplemented(RuntimeError):
    """Raised when enough keys are set and the vote rule is still unspecified."""


@dataclass(frozen=True, slots=True)
class GateResult:
    veto: bool
    status: str


def consensus_min(config_path: Path = _CONFIG) -> int:
    """Read ai.consensus_min. Missing or unreadable config is an error."""
    try:
        text = config_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise ValueError("consensus_min cannot be read") from exc
    raw = yaml.safe_load(text)
    if not isinstance(raw, dict):
        raise ValueError("consensus_min cannot be read")
    ai = raw.get("ai")
    if not isinstance(ai, dict) or "consensus_min" not in ai:
        raise ValueError("consensus_min cannot be read")
    value = ai["consensus_min"]
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError("consensus_min cannot be read")
    return value


def provider_key_count(env: Mapping[str, str]) -> int:
    """Count non-blank provider keys. Other env names are ignored."""
    count = 0
    for name in _PROVIDER_KEYS:
        value = env.get(name)
        if isinstance(value, str) and value.strip():
            count += 1
    return count


def gate(env: Mapping[str, str], config_path: Path = _CONFIG) -> GateResult:
    """Veto stays false. Below consensus_min the status is DATA UNAVAILABLE.

    At or above consensus_min this does not call a model. It stops so the vote
    rule can be specified.
    """
    minimum = consensus_min(config_path)
    if provider_key_count(env) < minimum:
        return GateResult(veto=False, status=_UNAVAILABLE)
    raise VoteNotImplemented("vote not implemented")
