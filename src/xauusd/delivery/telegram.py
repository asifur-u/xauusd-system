"""Telegram gate. The network send is optional and never logs the token."""

from __future__ import annotations

from collections.abc import Callable

import httpx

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


def post_telegram(
    token: str,
    chat_id: int,
    text: str,
    client: httpx.Client | None = None,
) -> None:
    """POST sendMessage. Failure text never includes the token."""
    if not token:
        raise ValueError("telegram token is missing")
    owns_client = client is None
    http = client or httpx.Client(timeout=10.0)
    try:
        try:
            response = http.post(
                f"https://api.telegram.org/bot{token}/sendMessage",
                json={"chat_id": chat_id, "text": text},
            )
            response.raise_for_status()
            payload = response.json()
            if not isinstance(payload, dict) or payload.get("ok") is not True:
                raise RuntimeError("telegram send failed")
        except (httpx.HTTPError, ValueError, TypeError):
            raise RuntimeError("telegram send failed") from None
    finally:
        if owns_client:
            http.close()


def send_telegram(
    *,
    token: str | None,
    chat_id: int,
    whitelist: frozenset[int],
    text: str,
    key: str,
    post: Callable[[str, int, str], None],
    attempts: int = 3,
) -> bool:
    """Whitelist, then up to three tries. A failed try does not consume the key."""
    if not token or not key or not chat_allowed(chat_id, whitelist) or key in _sent:
        return False
    if attempts < 1:
        raise ValueError("attempts must be positive")
    for _ in range(attempts):
        try:
            post(token, chat_id, text)
        except RuntimeError:
            continue
        _sent.add(key)
        return True
    return False
