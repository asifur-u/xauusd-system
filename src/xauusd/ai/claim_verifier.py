"""Check independent analyst submits against one frozen snapshot."""

from __future__ import annotations

import hashlib
import json
import re
from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict

_NUMBER = re.compile(r"\d+\.\d+")


class PromptLeakError(ValueError):
    """A prompt contains another analyst's report."""


class FrozenSnapshot(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")

    fields: dict[str, str]
    known_at: datetime


class Claim(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")

    path: str
    claimed_text: str


class AnalystSubmit(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")

    analyst: str
    body: dict[str, Any]
    claims: tuple[Claim, ...]
    submitted_at: datetime


class Discrepancy(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")

    path: str
    claimed_text: str
    stored_text: str
    known_at: datetime


class VerifyResult(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")

    accepted: bool
    discrepancies: tuple[Discrepancy, ...]


class CopyFlag(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")

    analyst: str
    copy_flag: str


def build_prompts(snapshot: FrozenSnapshot, analysts: tuple[str, ...]) -> dict[str, str]:
    """Give every analyst the same snapshot text and nothing else."""
    body = "\n".join(f"{path}: {value}" for path, value in snapshot.fields.items())
    return {analyst: body for analyst in analysts}


def check_prompt_independence(text: str, *, foreign_reports: tuple[str, ...] = ()) -> None:
    """Reject a prompt that contains another analyst report."""
    for report in foreign_reports:
        if report and report in text:
            raise PromptLeakError("prompt contains another analyst report")


def verify_submit(submit: AnalystSubmit, snapshot: FrozenSnapshot) -> VerifyResult:
    """Reject a claim or a number that is not the stored point-in-time value."""
    stored = snapshot.fields
    found: list[Discrepancy] = []
    for claim in submit.claims:
        stored_text = stored.get(claim.path, "")
        if claim.claimed_text != stored_text:
            found.append(
                Discrepancy(
                    path=claim.path,
                    claimed_text=claim.claimed_text,
                    stored_text=stored_text,
                    known_at=snapshot.known_at,
                )
            )
    known_values = set(stored.values())
    comment = str(submit.body.get("comment", ""))
    for number in _NUMBER.findall(comment):
        if number not in known_values:
            found.append(
                Discrepancy(
                    path="comment",
                    claimed_text=number,
                    stored_text="",
                    known_at=snapshot.known_at,
                )
            )
    return VerifyResult(accepted=not found, discrepancies=tuple(found))


def _body_key(submit: AnalystSubmit) -> str:
    return json.dumps(submit.body, sort_keys=True, separators=(",", ":"))


def classify_copies(submits: tuple[AnalystSubmit, ...]) -> tuple[CopyFlag, ...]:
    """Mark a later verbatim body as SUSPECT_COPY. Different wording stays OK."""
    ordered = sorted(enumerate(submits), key=lambda item: (item[1].submitted_at, item[0]))
    seen: set[str] = set()
    flags: dict[str, str] = {}
    for _, submit in ordered:
        key = _body_key(submit)
        flags[submit.analyst] = "SUSPECT_COPY" if key in seen else "OK"
        seen.add(key)
    return tuple(
        CopyFlag(analyst=submit.analyst, copy_flag=flags[submit.analyst]) for submit in submits
    )


def consensus_pool(submits: tuple[AnalystSubmit, ...]) -> tuple[AnalystSubmit, ...]:
    """Drop verbatim copies. Agreement with different wording stays in the pool."""
    flagged = {item.analyst: item.copy_flag for item in classify_copies(submits)}
    return tuple(submit for submit in submits if flagged[submit.analyst] == "OK")


class SealedSubmit(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")

    analyst: str
    submit_hash: str
    submitted_at: datetime


def hash_submit(submit: AnalystSubmit) -> str:
    """Hash the submit before any other body is revealed."""
    payload = json.dumps(
        {
            "analyst": submit.analyst,
            "body": submit.body,
            "claims": [
                {"path": claim.path, "claimed_text": claim.claimed_text} for claim in submit.claims
            ],
        },
        sort_keys=True,
        separators=(",", ":"),
    )
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def seal_submits(submits: tuple[AnalystSubmit, ...]) -> tuple[SealedSubmit, ...]:
    """Store hashes only. Bodies stay sealed until every submit is present."""
    return tuple(
        SealedSubmit(
            analyst=submit.analyst,
            submit_hash=hash_submit(submit),
            submitted_at=submit.submitted_at,
        )
        for submit in submits
    )


def reveal_together(
    submits: tuple[AnalystSubmit, ...],
    seals: tuple[SealedSubmit, ...],
) -> tuple[AnalystSubmit, ...]:
    """Return every body at once after each hash matches its seal."""
    if len(submits) != len(seals):
        raise ValueError("reveal requires every sealed submit")
    sealed = {item.analyst: item.submit_hash for item in seals}
    if len(sealed) != len(seals) or set(sealed) != {submit.analyst for submit in submits}:
        raise ValueError("reveal requires every sealed submit")
    for submit in submits:
        if hash_submit(submit) != sealed[submit.analyst]:
            raise ValueError("submit hash does not match the sealed hash")
    return submits
