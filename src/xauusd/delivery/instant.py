"""Instant Telegram for named spec events. Whitelist and dedupe. No order."""

from __future__ import annotations

from collections.abc import Callable, Mapping

from xauusd.delivery.telegram import (  # type: ignore[import-untyped]
    chat_allowed,
    dedupe_key,
    publish_once,
)

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
NO_TRADE = "NO TRADE"
TRIGGERS = frozenset(
    {
        "CPI",
        "NFP",
        "PCE",
        "FOMC",
        "SPEECH",
        "STRUCTURE_BREAK",
        "BIAS_CHANGE",
        "DOLLAR_MOVE",
        "YIELD_MOVE",
        "GOLD_VOL",
        "FEED_FAILURE",
        "STRONG_SIGNAL",
        "VALID_SETUP",
    }
)


def format_instant(event: str, fields: Mapping[str, str]) -> str:
    """Build the short text. Unknown event is DATA UNAVAILABLE. No secrets."""
    if event not in TRIGGERS:
        return DATA_UNAVAILABLE
    lines = [
        "XAUUSD INSTANT",
        f"Event: {event}",
        f"Decision: {fields.get('decision', NO_TRADE)}",
        f"Note: {fields.get('note', DATA_UNAVAILABLE)}",
        "MANUAL TRADING ONLY",
    ]
    return "\n".join(lines)


def send_instant(
    *,
    event: str,
    fields: Mapping[str, str],
    signal_id: str,
    chat_id: int,
    whitelist: frozenset[int],
    token: str | None,
    send: Callable[[str], None],
) -> bool:
    """One send per signal_id|INSTANT|event. Outside whitelist or no token: False."""
    body = format_instant(event, fields)
    if body == DATA_UNAVAILABLE:
        return False
    if not chat_allowed(chat_id, whitelist):
        return False
    key = dedupe_key(signal_id, "INSTANT", event)
    return bool(publish_once(token, key, body, send))
