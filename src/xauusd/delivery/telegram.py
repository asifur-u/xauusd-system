"""Telegram gate. Unknown chats are ignored. This module does not open a network send."""

from __future__ import annotations

from collections.abc import Callable

_sent: set[str] = set()


def chat_allowed(chat_id: int, whitelist: frozenset[int]) -> bool:
    return chat_id in whitelist


def dedupe_key(signal_id: str, state: str, message_type: str) -> str:
    if not signal_id or not state or not message_type:
        raise ValueError("signal id, state, and message type are required")
    return f"{signal_id}|{state}|{message_type}"


def _take(key: str, payload: str, send: Callable[[str], None]) -> bool:
    if not key or key in _sent:
        return False
    send(payload)
    _sent.add(key)
    return True


def deliver_once(key: str, send: Callable[[str], None]) -> bool:
    return _take(key, key, send)


def publish_once(
    token: str | None,
    key: str,
    body: str,
    send: Callable[[str], None],
) -> bool:
    if not token:
        return False
    return _take(key, body, send)
