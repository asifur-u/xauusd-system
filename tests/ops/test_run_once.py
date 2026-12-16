"""One local hourly pass. No network. Missing price stays NO TRADE."""

from collections.abc import Iterator
from datetime import UTC, datetime

import pytest

from xauusd.data.freshness import LIVE, STALE
from xauusd.delivery import telegram
from xauusd.delivery.report import build_draft, run_once, telegram_from_env


@pytest.fixture(autouse=True)
def _keep_telegram_dedupe() -> Iterator[None]:
    before = set(telegram._sent)
    telegram._sent.clear()
    yield
    telegram._sent.clear()
    telegram._sent.update(before)


_NOW = datetime(2026, 12, 16, 8, 10, tzinfo=UTC)
_TOKEN = "t"  # noqa: S105


class _Posts:
    def __init__(self) -> None:
        self.calls = 0

    def __call__(self, token: str, chat_id: int, text: str) -> None:
        self.calls += 1


def test_missing_price_is_no_trade_and_does_not_send() -> None:
    post = _Posts()
    text, sent = run_once(
        _NOW,
        set(),
        paused=False,
        enabled=True,
        price_status=None,
        token=None,
        chat_id=None,
        whitelist=frozenset(),
        post=post,
    )
    assert sent is False
    assert post.calls == 0
    assert "Decision: NO TRADE" in text
    assert "Status: BLOCKED" in text
    assert "Data health: DATA UNAVAILABLE" in text
    assert "A. Macro: DATA UNAVAILABLE" in text
    assert text.endswith("Historical Win Probability: NOT VALIDATED")


def test_stale_price_is_blocked() -> None:
    draft = build_draft(paused=False, price_status=STALE, now=_NOW)
    assert draft.decision == "NO TRADE"
    assert draft.status == "BLOCKED"
    assert draft.data_health == STALE


def test_live_price_still_defaults_to_no_trade() -> None:
    draft = build_draft(paused=False, price_status=LIVE, now=_NOW)
    assert draft.decision == "NO TRADE"
    assert draft.status == "WATCH"


def test_pause_skips_the_hour() -> None:
    post = _Posts()
    text, sent = run_once(
        _NOW,
        set(),
        paused=True,
        enabled=True,
        price_status=LIVE,
        token=_TOKEN,
        chat_id=1,
        whitelist=frozenset({1}),
        post=post,
    )
    assert text == ""
    assert sent is False
    assert post.calls == 0


def test_same_hour_sends_once() -> None:
    post = _Posts()
    seen: set[str] = set()
    kwargs = {
        "paused": False,
        "enabled": True,
        "price_status": LIVE,
        "token": _TOKEN,
        "chat_id": 7,
        "whitelist": frozenset({7}),
        "post": post,
    }
    _text, first = run_once(_NOW, seen, **kwargs)  # type: ignore[arg-type]
    _again, second = run_once(_NOW, seen, **kwargs)  # type: ignore[arg-type]
    assert first is True
    assert second is False
    assert post.calls == 1


def test_env_without_secrets_sends_nowhere() -> None:
    token, chat_id, whitelist = telegram_from_env({})
    assert token is None
    assert chat_id is None
    assert whitelist == frozenset()
