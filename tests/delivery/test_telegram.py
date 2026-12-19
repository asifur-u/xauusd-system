"""Whitelist and dedupe for Telegram. No network."""

import pytest

from xauusd.delivery.telegram import chat_allowed, dedupe_key

ALLOWED = frozenset({1001})


def test_whitelist_accepts_only_listed_chat() -> None:
    assert chat_allowed(1001, ALLOWED) is True
    assert chat_allowed(1002, ALLOWED) is False


def test_dedupe_key_is_stable() -> None:
    assert dedupe_key("s1", "ACTIVE", "instant") == "s1|ACTIVE|instant"


def test_dedupe_key_rejects_blank() -> None:
    with pytest.raises(ValueError):
        dedupe_key("", "ACTIVE", "instant")
