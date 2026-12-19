"""T-111 private Home gate. Deny by default. Stage 1 NO TRADE."""

from __future__ import annotations

from dataclasses import asdict, dataclass, is_dataclass
from datetime import UTC, datetime
from decimal import Decimal
from typing import Any

import pytest

from xauusd.delivery.desk import DATA_UNAVAILABLE, NO_TRADE

# public API: xauusd.delivery.home_gate
from xauusd.delivery.home_gate import MFA_PROVIDER, logout, private_home  # noqa: F401


@dataclass
class FakeSession:
    session_id: str
    user_id: str
    expires: datetime
    revoked: bool = False
    logged_out: bool = False
    mfa_ok: bool = False


def _as_dict(obj: Any) -> dict[str, Any]:
    if isinstance(obj, dict):
        return obj
    if hasattr(obj, "model_dump"):
        return obj.model_dump()  # type: ignore[no-any-return]
    if is_dataclass(obj):
        return asdict(obj)
    if hasattr(obj, "__dict__"):
        return dict(obj.__dict__)
    raise TypeError(f"Unsupported result type: {type(obj)!r}")


def _snapshot(**overrides: Any) -> dict[str, Any]:
    base: dict[str, Any] = {
        "snapshot_id": "snap-1",
        "user_id": "u-1",
        # T-102 six fields (may be empty/None -> DATA UNAVAILABLE)
        "verdict": "NO TRADE",
        "score": Decimal("72"),
        "price": "2450.10",
        "next_report": "2026-12-19T09:00:00Z",
        "risk_today": "LOW",
        "analyst_count": 5,
        # must never leak
        "api_key": "SHOULD_NOT_LEAK",
        "token": "SHOULD_NOT_LEAK",
        "equity": "SHOULD_NOT_LEAK",
        "openai": "KEY-SHOULD_NOT-LEAK",
        "analyst_body": "secret opinion SHOULD_NOT_LEAK",
    }
    return {**base, **overrides}


def _denied_fields(result: Any) -> dict[str, Any]:
    data = _as_dict(result)
    assert set(data) == {
        "verdict",
        "score",
        "price",
        "next_report",
        "risk_today",
        "analyst_count",
    }
    assert data["verdict"] == NO_TRADE
    for key in ("score", "price", "next_report", "risk_today", "analyst_count"):
        assert data[key] == DATA_UNAVAILABLE
    blob = " | ".join(str(v) for v in data.values()).lower()
    assert "api_key" not in blob
    assert "token" not in blob
    assert "equity" not in blob
    assert "sk-" not in blob
    assert "secret opinion" not in blob
    return data


def test_mfa_provider_is_not_configured_yet() -> None:
    assert MFA_PROVIDER in {"CONFIGURE_ME", DATA_UNAVAILABLE}


def test_deny_when_session_is_none() -> None:
    _denied_fields(private_home(None, _snapshot()))


def test_deny_when_snapshot_id_is_passed_without_session() -> None:
    _denied_fields(private_home(None, "snap-1"))


def test_deny_when_session_is_expired() -> None:
    sess = FakeSession(
        session_id="sess-1",
        user_id="u-1",
        expires=datetime(2000, 1, 1, tzinfo=UTC),
        mfa_ok=True,
    )
    _denied_fields(private_home(sess, _snapshot()))


def test_deny_when_user_mismatch() -> None:
    sess = FakeSession(
        session_id="sess-2",
        user_id="u-2",
        expires=datetime(2100, 1, 1, tzinfo=UTC),
        mfa_ok=True,
    )
    _denied_fields(private_home(sess, _snapshot(user_id="u-1")))


@pytest.mark.parametrize(
    "overrides",
    [
        {"revoked": True},
        {"logged_out": True},
        {"mfa_ok": False},
    ],
)
def test_deny_when_revoked_logged_out_or_mfa_false(overrides: dict[str, Any]) -> None:
    sess = FakeSession(
        session_id="sess-3",
        user_id="u-1",
        expires=datetime(2100, 1, 1, tzinfo=UTC),
        **{"mfa_ok": True, **overrides},
    )
    _denied_fields(private_home(sess, _snapshot()))


def test_logout_revokes_session_for_later_calls() -> None:
    sess = FakeSession(
        session_id="sess-4",
        user_id="u-1",
        expires=datetime(2100, 1, 1, tzinfo=UTC),
        mfa_ok=True,
    )
    after = logout(sess) or sess
    _denied_fields(private_home(after, _snapshot()))


def test_timezone_naive_expires_raises_value_error() -> None:
    sess = FakeSession(
        session_id="sess-5",
        user_id="u-1",
        expires=datetime(2026, 12, 19, 0, 0),  # noqa: DTZ001 — naive on purpose
        mfa_ok=True,
    )
    with pytest.raises(ValueError):
        private_home(sess, _snapshot())


def test_granted_session_returns_only_six_fields_and_no_secrets() -> None:
    sess = FakeSession(
        session_id="sess-6",
        user_id="u-1",
        expires=datetime(2100, 1, 1, tzinfo=UTC),
        mfa_ok=True,
    )
    snap = _snapshot(
        verdict="WATCH",
        score=None,  # empty -> DATA UNAVAILABLE
        price="",
        next_report=None,
        risk_today="MEDIUM",
        analyst_count=2,
    )
    data = _as_dict(private_home(sess, snap))
    assert set(data) == {
        "verdict",
        "score",
        "price",
        "next_report",
        "risk_today",
        "analyst_count",
    }
    assert data["verdict"] != DATA_UNAVAILABLE
    assert data["verdict"] == "WATCH"
    assert data["risk_today"] == "MEDIUM"
    assert data["analyst_count"] == 2
    assert data["score"] == DATA_UNAVAILABLE
    assert data["price"] == DATA_UNAVAILABLE
    assert data["next_report"] == DATA_UNAVAILABLE
    blob = " | ".join(str(v) for v in data.values()).lower()
    assert "api_key" not in blob
    assert "token" not in blob
    assert "equity" not in blob
    assert "sk-" not in blob
    assert "should_not_leak" not in blob
