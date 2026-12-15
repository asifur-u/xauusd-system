"""Real send path with a fake transport. No network and no token in errors."""

import httpx

from xauusd.delivery.telegram import post_telegram, send_telegram

_CHAT = 1001
_ALLOW = frozenset({_CHAT})
_TOKEN = "t"  # noqa: S105


class _Flaky:
    def __init__(self, fails: int) -> None:
        self.fails = fails
        self.calls = 0

    def __call__(self, token: str, chat_id: int, text: str) -> None:
        self.calls += 1
        if self.calls <= self.fails:
            raise RuntimeError("telegram send failed")


def test_retries_then_one_success() -> None:
    post = _Flaky(2)
    assert (
        send_telegram(
            token=_TOKEN,
            chat_id=_CHAT,
            whitelist=_ALLOW,
            text="hi",
            key="k-retry",
            post=post,
        )
        is True
    )
    assert post.calls == 3
    assert (
        send_telegram(
            token=_TOKEN,
            chat_id=_CHAT,
            whitelist=_ALLOW,
            text="hi",
            key="k-retry",
            post=post,
        )
        is False
    )
    assert post.calls == 3


def test_no_token_or_unknown_chat_does_not_post() -> None:
    post = _Flaky(0)
    assert (
        send_telegram(
            token=None,
            chat_id=_CHAT,
            whitelist=_ALLOW,
            text="hi",
            key="k-none",
            post=post,
        )
        is False
    )
    assert (
        send_telegram(
            token=_TOKEN,
            chat_id=9,
            whitelist=_ALLOW,
            text="hi",
            key="k-chat",
            post=post,
        )
        is False
    )
    assert post.calls == 0


def test_three_failures_leave_the_key_free() -> None:
    post = _Flaky(9)
    assert (
        send_telegram(
            token=_TOKEN,
            chat_id=_CHAT,
            whitelist=_ALLOW,
            text="hi",
            key="k-fail",
            post=post,
        )
        is False
    )
    assert post.calls == 3


def test_http_error_hides_the_token() -> None:
    def handler(_request: httpx.Request) -> httpx.Response:
        return httpx.Response(500)

    client = httpx.Client(transport=httpx.MockTransport(handler))
    try:
        post_telegram("secret-token", _CHAT, "hi", client=client)
    except RuntimeError as exc:
        assert str(exc) == "telegram send failed"
        assert "secret-token" not in str(exc)
    else:
        raise AssertionError("expected a send failure")
    finally:
        client.close()
