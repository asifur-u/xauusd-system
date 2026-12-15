"""Telegram gate. Unknown chats are ignored. Nothing is sent from this module."""

from __future__ import annotations


def chat_allowed(chat_id: int, whitelist: frozenset[int]) -> bool:
    return chat_id in whitelist


def dedupe_key(signal_id: str, state: str, message_type: str) -> str:
    if not signal_id or not state or not message_type:
        raise ValueError("signal id, state, and message type are required")
    return f"{signal_id}|{state}|{message_type}"
