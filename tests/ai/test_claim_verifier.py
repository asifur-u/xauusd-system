"""Independent report protocol. Fixtures only. No HTTP, no order, no equity, no live key."""

from __future__ import annotations

import hashlib
import json
from datetime import UTC, datetime
from types import ModuleType
from typing import Any

import pytest

_KNOWN_AT = datetime(2026, 12, 17, 15, 0, tzinfo=UTC)
_FIELDS = {
    "spot": "2650.40",
    "atr_14": "12.50",
    "prior_close": "2640.00",
}
_ANALYSTS = ("code", "model_a", "model_b")


def _cv() -> ModuleType:
    import xauusd.ai.claim_verifier as claim_verifier

    return claim_verifier


def _snapshot(cv: ModuleType) -> object:
    return cv.FrozenSnapshot(fields=dict(_FIELDS), known_at=_KNOWN_AT)


def _submit(
    cv: ModuleType,
    *,
    analyst: str,
    comment: str,
    claimed: dict[str, str] | None = None,
    at: datetime,
) -> object:
    claimed = dict(_FIELDS) if claimed is None else claimed
    claims = tuple(cv.Claim(path=path, claimed_text=text) for path, text in claimed.items())
    body = {
        "comment": comment,
        "claims": [{"field": path, "value": text} for path, text in claimed.items()],
    }
    return cv.AnalystSubmit(analyst=analyst, body=body, claims=claims, submitted_at=at)


def test_every_analyst_gets_the_same_frozen_snapshot() -> None:
    cv = _cv()
    snapshot = _snapshot(cv)
    prompts = cv.build_prompts(snapshot, _ANALYSTS)
    assert set(prompts) == set(_ANALYSTS)
    for text in prompts.values():
        assert "equity" not in text.lower()
        assert "order_send" not in text.lower()
        for path, stored in _FIELDS.items():
            assert path in text
            assert stored in text


def test_prompt_that_contains_another_analyst_report_fails() -> None:
    cv = _cv()
    snapshot = _snapshot(cv)
    prompts = cv.build_prompts(snapshot, _ANALYSTS)
    foreign = '{"analyst":"model_b","comment":"range is intact at printed spot"}'
    for text in prompts.values():
        cv.check_prompt_independence(text, foreign_reports=(foreign,))
    leaked = prompts["model_a"] + "\nPEER:\n" + foreign
    with pytest.raises(cv.PromptLeakError):
        cv.check_prompt_independence(leaked, foreign_reports=(foreign,))


def test_number_not_in_snapshot_is_rejected_and_logged() -> None:
    cv = _cv()
    snapshot = _snapshot(cv)
    submit = _submit(
        cv,
        analyst="model_a",
        comment="spot printed 2651.10 which is above the stored print",
        claimed={**_FIELDS, "spot": "2651.10"},
        at=_KNOWN_AT,
    )
    result = cv.verify_submit(submit, snapshot)
    assert result.accepted is False
    assert len(result.discrepancies) >= 1
    mismatch = next(item for item in result.discrepancies if item.path == "spot")
    assert mismatch.claimed_text == "2651.10"
    assert mismatch.stored_text == "2650.40"
    assert mismatch.known_at == _KNOWN_AT


def test_false_claim_about_earlier_data_is_rejected_and_logged() -> None:
    cv = _cv()
    snapshot = _snapshot(cv)
    submit = _submit(
        cv,
        analyst="model_a",
        comment="earlier prior_close was 2630.00",
        claimed={**_FIELDS, "prior_close": "2630.00"},
        at=_KNOWN_AT,
    )
    result = cv.verify_submit(submit, snapshot)
    assert result.accepted is False
    mismatch = next(item for item in result.discrepancies if item.path == "prior_close")
    assert mismatch.claimed_text == "2630.00"
    assert mismatch.stored_text == "2640.00"
    assert mismatch.known_at == _KNOWN_AT


def test_number_absent_from_snapshot_is_discrepancy() -> None:
    cv = _cv()
    snapshot = _snapshot(cv)
    submit = _submit(
        cv,
        analyst="model_a",
        comment="a print of 2800.00 appeared",
        at=_KNOWN_AT,
    )
    result = cv.verify_submit(submit, snapshot)
    assert result.accepted is False
    texts = {item.claimed_text for item in result.discrepancies}
    assert any("2800.00" in text for text in texts)


def test_matching_point_in_time_values_are_not_discrepancies() -> None:
    cv = _cv()
    snapshot = _snapshot(cv)
    submit = _submit(
        cv,
        analyst="code",
        comment="spot, atr_14, and prior_close match the frozen snapshot",
        at=_KNOWN_AT,
    )
    result = cv.verify_submit(submit, snapshot)
    assert result.accepted is True
    assert tuple(result.discrepancies) == ()


def test_verbatim_copy_is_suspect_and_excluded_from_consensus() -> None:
    cv = _cv()
    comment = "range is intact at printed spot"
    original = _submit(cv, analyst="model_a", comment=comment, at=_KNOWN_AT)
    copied = _submit(
        cv,
        analyst="model_b",
        comment=comment,
        at=datetime(2026, 12, 17, 15, 0, 1, tzinfo=UTC),
    )
    independent = _submit(
        cv,
        analyst="model_c",
        comment="the stored spot field matches the snapshot print",
        at=datetime(2026, 12, 17, 15, 0, 2, tzinfo=UTC),
    )
    submits = (original, copied, independent)
    flags = {item.analyst: item.copy_flag for item in cv.classify_copies(submits)}
    assert flags["model_a"] == "OK"
    assert flags["model_b"] == "SUSPECT_COPY"
    assert flags["model_c"] == "OK"
    pool = {item.analyst for item in cv.consensus_pool(submits)}
    assert pool == {"model_a", "model_c"}


def test_independent_agreement_is_not_penalized() -> None:
    cv = _cv()
    first = _submit(
        cv,
        analyst="model_a",
        comment="range is intact at printed spot",
        at=_KNOWN_AT,
    )
    second = _submit(
        cv,
        analyst="model_b",
        comment="the stored spot field matches the snapshot print",
        at=datetime(2026, 12, 17, 15, 0, 1, tzinfo=UTC),
    )
    submits = (first, second)
    flags = {item.analyst: item.copy_flag for item in cv.classify_copies(submits)}
    assert flags == {"model_a": "OK", "model_b": "OK"}
    pool = {item.analyst for item in cv.consensus_pool(submits)}
    assert pool == {"model_a", "model_b"}


def _payload(submit: Any) -> str:
    return json.dumps(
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


def test_hash_submit_binds_body_and_claims_not_time() -> None:
    cv = _cv()
    first = _submit(cv, analyst="model_a", comment="range is intact at printed spot", at=_KNOWN_AT)
    later = _submit(
        cv,
        analyst="model_a",
        comment="range is intact at printed spot",
        at=datetime(2026, 12, 17, 15, 0, 1, tzinfo=UTC),
    )
    other_body = _submit(
        cv,
        analyst="model_a",
        comment="the stored spot field matches the snapshot print",
        at=_KNOWN_AT,
    )
    other_claim = _submit(
        cv,
        analyst="model_a",
        comment="range is intact at printed spot",
        claimed={**_FIELDS, "spot": "2651.10"},
        at=_KNOWN_AT,
    )
    digest = cv.hash_submit(first)
    assert digest == hashlib.sha256(_payload(first).encode("utf-8")).hexdigest()
    assert digest == cv.hash_submit(later)
    assert digest != cv.hash_submit(other_body)
    assert digest != cv.hash_submit(other_claim)
    assert len(digest) == 64


def test_seal_submits_stores_hash_only() -> None:
    cv = _cv()
    submits = tuple(
        _submit(
            cv,
            analyst=analyst,
            comment=f"{analyst} sees only the frozen snapshot print",
            at=_KNOWN_AT,
        )
        for analyst in _ANALYSTS
    )
    seals = cv.seal_submits(submits)
    assert len(seals) == len(submits)
    for sealed, submit in zip(seals, submits, strict=True):
        assert sealed.analyst == submit.analyst
        assert sealed.submit_hash == cv.hash_submit(submit)
        assert sealed.submitted_at == submit.submitted_at
        assert set(sealed.model_dump()) == {"analyst", "submit_hash", "submitted_at"}
        assert not hasattr(sealed, "body")
        assert "body" not in cv.SealedSubmit.model_fields


def test_reveal_together_after_every_hash_matches() -> None:
    cv = _cv()
    submits = (
        _submit(cv, analyst="code", comment="spot matches the frozen snapshot", at=_KNOWN_AT),
        _submit(
            cv,
            analyst="model_a",
            comment="range is intact at printed spot",
            at=datetime(2026, 12, 17, 15, 0, 1, tzinfo=UTC),
        ),
        _submit(
            cv,
            analyst="model_b",
            comment="the stored spot field matches the snapshot print",
            at=datetime(2026, 12, 17, 15, 0, 2, tzinfo=UTC),
        ),
    )
    seals = cv.seal_submits(submits)
    revealed = cv.reveal_together(submits, seals)
    assert revealed == submits
    with pytest.raises(ValueError, match="reveal requires every sealed submit"):
        cv.reveal_together(submits[:2], seals)


def test_tampered_body_fails_reveal() -> None:
    cv = _cv()
    original = _submit(
        cv, analyst="model_a", comment="range is intact at printed spot", at=_KNOWN_AT
    )
    peer = _submit(
        cv,
        analyst="model_b",
        comment="the stored spot field matches the snapshot print",
        at=datetime(2026, 12, 17, 15, 0, 1, tzinfo=UTC),
    )
    seals = cv.seal_submits((original, peer))
    tampered = _submit(
        cv,
        analyst="model_a",
        comment="the stored spot field matches the snapshot print",
        at=_KNOWN_AT,
    )
    with pytest.raises(ValueError, match="submit hash does not match the sealed hash"):
        cv.reveal_together((tampered, peer), seals)
