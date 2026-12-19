"""Private Home gate. Deny by default. Stage 1 NO TRADE. No orders."""

from __future__ import annotations

from datetime import UTC, datetime
from typing import Any

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
NO_TRADE = "NO TRADE"
MFA_PROVIDER = "CONFIGURE_ME"

_HOME_KEYS = (
    "verdict",
    "score",
    "price",
    "next_report",
    "risk_today",
    "analyst_count",
)
_revoked_ids: set[str] = set()


def _field(obj: Any, name: str, default: Any = None) -> Any:
    if obj is None:
        return default
    if isinstance(obj, dict):
        return obj.get(name, default)
    return getattr(obj, name, default)


def _denied() -> dict[str, str]:
    return {
        "verdict": NO_TRADE,
        "score": DATA_UNAVAILABLE,
        "price": DATA_UNAVAILABLE,
        "next_report": DATA_UNAVAILABLE,
        "risk_today": DATA_UNAVAILABLE,
        "analyst_count": DATA_UNAVAILABLE,
    }


def _present(value: Any) -> Any:
    if value is None or value == "":
        return DATA_UNAVAILABLE
    return value


def logout(session: Any) -> Any:
    """Revoke this session for later private_home calls. No IdP."""
    if session is None:
        return None
    sid = _field(session, "session_id")
    if sid:
        _revoked_ids.add(str(sid))
    if isinstance(session, dict):
        session["logged_out"] = True
        session["revoked"] = True
        return session
    if hasattr(session, "logged_out"):
        session.logged_out = True
    if hasattr(session, "revoked"):
        session.revoked = True
    return session


def private_home(session: Any, snapshot: Any) -> dict[str, Any]:
    """Six T-102 fields, or a denied NO TRADE board. Never leak secrets."""
    if session is None:
        return _denied()

    expires = _field(session, "expires")
    if isinstance(expires, datetime):
        offset = expires.utcoffset()
        if offset is None or offset.total_seconds() != 0:
            raise ValueError("expires must be timezone-aware UTC")

    sid = _field(session, "session_id")
    revoked = bool(_field(session, "revoked", False))
    logged_out = bool(_field(session, "logged_out", False))
    mfa_ok = bool(_field(session, "mfa_ok", False))
    if (
        revoked
        or logged_out
        or not mfa_ok
        or (sid is not None and str(sid) in _revoked_ids)
    ):
        return _denied()

    now = datetime.now(UTC)
    if not isinstance(expires, datetime) or expires <= now:
        return _denied()

    if snapshot is None or isinstance(snapshot, (str, bytes, int)):
        return _denied()

    if _field(snapshot, "user_id") != _field(session, "user_id"):
        return _denied()

    return {key: _present(_field(snapshot, key)) for key in _HOME_KEYS}
