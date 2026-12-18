"""Chief veto or downgrade only. Model id from config. No order."""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from pathlib import Path

import yaml
from pydantic import BaseModel, ConfigDict, ValidationError

from .claim_verifier import Claim

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
VETO = "VETO"
DOWNGRADE = "DOWNGRADE"
NONE = "NONE"
_ALLOWED = frozenset({VETO, DOWNGRADE, NONE})
_CONFIG = Path("config/config.yaml")
_UNSET = "CONFIGURE_ME"

Transport = Callable[[str, Mapping[str, object]], Mapping[str, object]]


class BlindReport(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")

    claims: tuple[Claim, ...]


class ChiefResult(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")

    status: str
    summary: str | None
    action: str | None
    score_raised: bool
    created_direction: None


class _ChiefOpinion(BaseModel):
    model_config = ConfigDict(extra="forbid")

    summary: str
    action: str


def chief_model_id(config_path: Path = _CONFIG) -> str | None:
    """Read ai.chief_model. Blank or CONFIGURE_ME means unset. Do not pick a vendor."""
    try:
        raw = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    except OSError:
        return None
    if not isinstance(raw, dict):
        return None
    ai = raw.get("ai")
    if not isinstance(ai, dict) or "chief_model" not in ai:
        return None
    value = ai["chief_model"]
    if not isinstance(value, str):
        return None
    text = value.strip()
    if not text or text == _UNSET:
        return None
    return text


def review(
    reports: Sequence[BlindReport],
    *,
    transport: Transport | None,
    config_path: Path = _CONFIG,
) -> ChiefResult:
    """Call Chief only with three or more blind reports and a configured model id."""
    model = chief_model_id(config_path)
    if model is None or transport is None or len(reports) < 3:
        return _unavailable()
    prompt = _prompt(reports)
    if _named_vendor(prompt):
        return _unavailable()
    try:
        payload = transport(model, {"prompt": prompt})
        opinion = _ChiefOpinion.model_validate(payload)
    except (ValidationError, ValueError, OSError):
        return _unavailable()
    action = opinion.action.strip().upper()
    if action not in _ALLOWED:
        return _unavailable()
    if _named_vendor(opinion.summary) or _trade_create(opinion.summary):
        return _unavailable()
    return ChiefResult(
        status="REVIEWED",
        summary=opinion.summary,
        action=action,
        score_raised=False,
        created_direction=None,
    )


def _prompt(reports: Sequence[BlindReport]) -> str:
    lines = ["verified claims only", "agree or differ", "veto or downgrade only"]
    for index, report in enumerate(reports, start=1):
        lines.append(f"Report {index}")
        for claim in report.claims:
            lines.append(f"{claim.path}={claim.claimed_text}")
    return "\n".join(lines)


def _named_vendor(text: str) -> bool:
    lowered = text.lower()
    return any(
        name in lowered
        for name in ("chatgpt", "gemini", "claude", "deepseek", "openai", "anthropic")
    )


def _trade_create(text: str) -> bool:
    lowered = text.lower()
    return "upgrade" in lowered or "create" in lowered


def _unavailable() -> ChiefResult:
    return ChiefResult(
        status=DATA_UNAVAILABLE,
        summary=None,
        action=None,
        score_raised=False,
        created_direction=None,
    )
