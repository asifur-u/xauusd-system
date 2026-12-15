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


def deliver_once(key: str, send: Callable[[str], None]) -> bool:
    if key in _sent:
        return False
    send(key)
    _sent.add(key)
    return True
