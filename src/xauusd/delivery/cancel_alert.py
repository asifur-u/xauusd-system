"""One cancellation Telegram per signal id. Stage 1 NO TRADE does not send."""

from __future__ import annotations

from collections.abc import Callable

from xauusd.delivery.telegram import (  # type: ignore[import-untyped]
    chat_allowed,
    dedupe_key,
    publish_once,
)

NO_TRADE = "NO TRADE"


def format_cancel(signal_id: str, reason: str) -> str:
    """Plain cancel text. Reason comes from the caller. No secrets."""
    return "\n".join(
        (
            "XAUUSD SIGNAL CANCELLED",
            f"Signal: {signal_id}",
            f"Reason: {reason}",
            "MANUAL TRADING ONLY",
        )
    )


def send_cancel(
    *,
    signal_id: str,
    reason: str,
    live_decision: str,
    chat_id: int,
    whitelist: frozenset[int],
    token: str | None,
    send: Callable[[str], None],
) -> bool:
    """Stage 1 live_decision NO TRADE: no send. Else one cancel per signal id."""
    if live_decision == NO_TRADE:
        return False
    if not chat_allowed(chat_id, whitelist):
        return False
    key = dedupe_key(signal_id, "CANCELLED", "cancel")
    return bool(publish_once(token, key, format_cancel(signal_id, reason), send))
