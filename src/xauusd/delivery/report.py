"""Hourly report text and one whitelist send. Tests pass a fake post."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta, timezone
from decimal import Decimal

from .telegram import send_telegram

_NOT_VALIDATED = "Historical Win Probability: NOT VALIDATED"
_UNAVAILABLE = "DATA UNAVAILABLE"
_UTC_PLUS_6 = timezone(timedelta(hours=6))


@dataclass(frozen=True)
class ReportDraft:
    decision: str | None
    status: str | None
    score: Decimal | None
    data_health: str | None
    macro: str | None
    fundamental: str | None
    news: str | None
    institutional: str | None
    technical: str | None
    scores: str | None
    position_and_risk: str | None
    model_views: str | None
    philosophy_checks: str | None
    next_update: str | None
    model_key: str | None


@dataclass(frozen=True)
class InstantSignal:
    signal_id: str
    direction: str
    score: Decimal | None
    entry_zone: str | None
    stop_loss: Decimal | None
    take_profit: Decimal | None
    reward_risk: Decimal | None
    lot: Decimal | None
    invalidation: str | None
    expires_at: datetime | None


def _text(value: str | None) -> str:
    if value is None or value == "":
        return _UNAVAILABLE
    return value


def _decimal(value: Decimal | None) -> str:
    if value is None:
        return _UNAVAILABLE
    return format(value, "f")


def render_hourly(draft: ReportDraft) -> str:
    views = "unavailable" if not draft.model_key else _text(draft.model_views)
    lines = (
        f"Decision: {_text(draft.decision)}",
        f"Status: {_text(draft.status)}",
        f"Score: {_decimal(draft.score)}",
        f"Data health: {_text(draft.data_health)}",
        f"A. Macro: {_text(draft.macro)}",
        f"B. Fundamental: {_text(draft.fundamental)}",
        f"C. News: {_text(draft.news)}",
        f"D. Institutional: {_text(draft.institutional)}",
        f"E. Technical: {_text(draft.technical)}",
        f"F. Scores: {_text(draft.scores)}",
        f"G. Position and risk: {_text(draft.position_and_risk)}",
        f"H. Model views: {views}",
        f"I. Philosophy checks: {_text(draft.philosophy_checks)}",
        f"J. Next update: {_text(draft.next_update)}",
        _NOT_VALIDATED,
    )
    return "\n".join(lines)


def send_hourly_report(
    draft: ReportDraft,
    *,
    token: str | None,
    chat_id: int,
    whitelist: frozenset[int],
    key: str,
    post: Callable[[str, int, str], None],
) -> tuple[str, bool]:
    """Render the hourly text, then send it once to a whitelisted chat."""
    text = render_hourly(draft)
    sent = send_telegram(
        token=token,
        chat_id=chat_id,
        whitelist=whitelist,
        text=text,
        key=key,
        post=post,
    )
    return text, sent


def _expiry(expires_at: datetime | None) -> tuple[str, str]:
    if expires_at is None or expires_at.tzinfo is None:
        return _UNAVAILABLE, _UNAVAILABLE
    utc = expires_at.astimezone(UTC)
    local = expires_at.astimezone(_UTC_PLUS_6)
    utc_text = utc.strftime("%Y-%m-%d %H:%M UTC")
    plus_text = local.strftime("%Y-%m-%d %H:%M UTC+6")
    return utc_text, plus_text


def render_instant(signal: InstantSignal) -> str:
    expiry_utc, expiry_plus = _expiry(signal.expires_at)
    lines = (
        f"Id: {_text(signal.signal_id)}",
        f"Direction: {_text(signal.direction)}",
        f"Score: {_decimal(signal.score)}",
        f"Entry zone: {_text(signal.entry_zone)}",
        f"SL: {_decimal(signal.stop_loss)}",
        f"TP: {_decimal(signal.take_profit)}",
        f"R:R: {_decimal(signal.reward_risk)}",
        f"Lot: {_decimal(signal.lot)}",
        f"Invalidation: {_text(signal.invalidation)}",
        f"Expiry UTC: {expiry_utc}",
        f"Expiry UTC+6: {expiry_plus}",
        _NOT_VALIDATED,
    )
    return "\n".join(lines)
