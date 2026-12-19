"""Whitelist and dedupe for Telegram. No network."""

import httpx
import pytest

from xauusd.delivery.telegram import chat_allowed, dedupe_key, post_telegram

ALLOWED = frozenset({1001})


def test_whitelist_accepts_only_listed_chat() -> None:
    assert chat_allowed(1001, ALLOWED) is True
    assert chat_allowed(1002, ALLOWED) is False


def test_dedupe_key_is_stable() -> None:
    assert dedupe_key("s1", "ACTIVE", "instant") == "s1|ACTIVE|instant"


def test_dedupe_key_rejects_blank() -> None:
    with pytest.raises(ValueError):
        dedupe_key("", "ACTIVE", "instant")


def test_ok_false_is_not_sent() -> None:
    class _Resp:
        def raise_for_status(self) -> None:
            return None

        def json(self) -> dict[str, bool]:
            return {"ok": False}

    class _Client:
        def post(self, *args: object, **kwargs: object) -> _Resp:
            return _Resp()

    with pytest.raises(RuntimeError, match="telegram send failed"):
        post_telegram("token", 1, "hi", client=_Client())  # type: ignore[arg-type]


def test_timeout_becomes_send_failed() -> None:
    class _Client:
        def post(self, *args: object, **kwargs: object) -> object:
            raise httpx.ReadTimeout("simulation")

    with pytest.raises(RuntimeError, match="telegram send failed"):
        post_telegram("token", 1, "hi", client=_Client())  # type: ignore[arg-type]
