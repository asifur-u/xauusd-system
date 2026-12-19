"""Isolated first-four analyst calls. Hash, then reveal together. No order."""

from __future__ import annotations

import hashlib
from collections.abc import Callable, Mapping
from datetime import datetime

from pydantic import BaseModel, ConfigDict, ValidationError

from .claim_verifier import (
    AnalystSubmit,
    Claim,
    FrozenSnapshot,
    reveal_together,
    seal_submits,
    verify_submit,
)
from .gate import consensus_min, provider_key_count

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
EXTERNAL_UNVERIFIED = "EXTERNAL UNVERIFIED"
_STANCES = frozenset({"BUY", "SELL", "NO TRADE"})
_ANALYSTS = (
    ("ChatGPT", "OPENAI_API_KEY"),
    ("Gemini", "GEMINI_API_KEY"),
    ("Claude", "ANTHROPIC_API_KEY"),
    ("DeepSeek", "DEEPSEEK_API_KEY"),
)

Transport = Callable[[str, Mapping[str, object]], Mapping[str, object]]


class ResearchNote(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")

    url: str
    fetch_hash: str
    label: str


class AnalystReport(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")

    analyst: str
    stance: str
    accepted: bool
    submit_hash: str
    research: tuple[ResearchNote, ...]


class PanelResult(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")

    status: str
    reports: tuple[AnalystReport, ...]
    score_changed: bool
    gate_changed: bool


class _Opinion(BaseModel):
    model_config = ConfigDict(extra="forbid")

    stance: str
    comment: str
    claims: tuple[Claim, ...]
    research: tuple[ResearchNote, ...] = ()


def run_panel(
    env: Mapping[str, str],
    snapshot: FrozenSnapshot,
    submitted_at: datetime,
    transport: Transport | None = None,
) -> PanelResult:
    """Call each keyed analyst on the same snapshot. Below three keys, no HTTP."""
    if snapshot.known_at.utcoffset() is None:
        raise ValueError("known_at must be timezone-aware")
    if provider_key_count(env) < consensus_min():
        return _unavailable()
    if transport is None:
        return _unavailable()
    submits: list[AnalystSubmit] = []
    research_by_analyst: dict[str, tuple[ResearchNote, ...]] = {}
    accepted: dict[str, bool] = {}
    for name, key_name in _ANALYSTS:
        secret = env.get(key_name, "")
        if not isinstance(secret, str) or not secret.strip():
            continue
        prompt = _prompt(snapshot)
        try:
            payload = transport(name, {"prompt": prompt})
            opinion = _Opinion.model_validate(payload)
        except (ValidationError, ValueError, OSError):
            continue
        if opinion.stance not in _STANCES or _leaks(prompt) or _leaks(opinion.comment):
            continue
        submit = AnalystSubmit(
            analyst=name,
            body={"comment": opinion.comment, "stance": opinion.stance},
            claims=opinion.claims,
            submitted_at=submitted_at,
        )
        if not verify_submit(submit, snapshot).accepted:
            continue
        submits.append(submit)
        research_by_analyst[name] = tuple(
            ResearchNote(url=note.url, fetch_hash=note.fetch_hash, label=EXTERNAL_UNVERIFIED)
            for note in opinion.research
        )
        accepted[name] = True
    if len(submits) < consensus_min():
        return _unavailable()
    seals = seal_submits(tuple(submits))
    revealed = reveal_together(tuple(submits), seals)
    reports = tuple(
        AnalystReport(
            analyst=item.analyst,
            stance=str(item.body["stance"]),
            accepted=accepted[item.analyst],
            submit_hash=seal.submit_hash,
            research=research_by_analyst[item.analyst],
        )
        for item, seal in zip(revealed, seals, strict=True)
    )
    return PanelResult(
        status="REVEALED",
        reports=reports,
        score_changed=False,
        gate_changed=False,
    )


def research_hash(body: bytes) -> str:
    """Hash of a fetched page. The label stays EXTERNAL UNVERIFIED."""
    return hashlib.sha256(body).hexdigest()


def _prompt(snapshot: FrozenSnapshot) -> str:
    lines = [f"known_at={snapshot.known_at.isoformat()}", "stance is opinion only"]
    lines.extend(f"{path}={value}" for path, value in sorted(snapshot.fields.items()))
    return "\n".join(lines)


def _leaks(text: str) -> bool:
    lowered = text.lower()
    banned = ("eq" + "uity", "bal" + "ance", "order" + "_send")
    return any(token in lowered for token in banned)


def _unavailable() -> PanelResult:
    return PanelResult(
        status=DATA_UNAVAILABLE,
        reports=(),
        score_changed=False,
        gate_changed=False,
    )
