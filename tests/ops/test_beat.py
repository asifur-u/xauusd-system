"""Celery Beat hourly slot. Fake clock. No Telegram and no broker."""

from collections.abc import Iterator
from datetime import UTC, datetime, timedelta
from decimal import Decimal

import pytest
from celery.schedules import crontab

from xauusd.delivery import telegram
from xauusd.ops.beat import app, fire_hourly

_NOW = datetime(2026, 12, 18, 1, 5, tzinfo=UTC)
_ENV = {"TELEGRAM_BOT_TOKEN": "token", "TELEGRAM_CHAT_ID": "7"}


@pytest.fixture(autouse=True)
def _keep_telegram_dedupe() -> Iterator[None]:
    before = set(telegram._sent)
    telegram._sent.clear()
    yield
    telegram._sent.clear()
    telegram._sent.update(before)


def test_beat_is_utc_minute_zero() -> None:
    entry = app.conf.beat_schedule["hourly-report"]
    schedule = entry["schedule"]
    assert entry["task"] == "xauusd.ops.beat.hourly_report"
    assert isinstance(schedule, crontab)
    assert schedule.minute == {0}
    assert app.conf.timezone == "UTC"
    assert app.conf.enable_utc is True


def test_same_utc_hour_sends_once() -> None:
    seen: set[str] = set()
    posts: list[tuple[str, int, str]] = []

    def capture(token: str, chat_id: int, text: str) -> None:
        posts.append((token, chat_id, text))

    assert fire_hourly(_NOW, seen, env=_ENV, paused=False, enabled=True, post=capture) is True
    later = _NOW + timedelta(minutes=20)
    assert fire_hourly(later, seen, env=_ENV, paused=False, enabled=True, post=capture) is False
    assert len(posts) == 1
    assert "DATA UNAVAILABLE" in posts[0][2]


def test_pause_or_disabled_does_not_send() -> None:
    posts: list[tuple[str, int, str]] = []

    def capture(token: str, chat_id: int, text: str) -> None:
        posts.append((token, chat_id, text))

    assert fire_hourly(_NOW, set(), env=_ENV, paused=True, enabled=True, post=capture) is False
    assert fire_hourly(_NOW, set(), env=_ENV, paused=False, enabled=False, post=capture) is False
    assert posts == []


def test_dxy_tick_is_printed_on_macro() -> None:
    posts: list[tuple[str, int, str]] = []

    def capture(token: str, chat_id: int, text: str) -> None:
        posts.append((token, chat_id, text))

    sent = fire_hourly(
        _NOW,
        set(),
        env=_ENV,
        paused=False,
        enabled=True,
        post=capture,
        price_status="LIVE",
        dxy=Decimal("104.25"),
    )
    assert sent is True
    assert "A. Macro: 104.25" in posts[0][2]


def test_missing_token_does_not_send() -> None:
    posts: list[tuple[str, int, str]] = []

    def capture(token: str, chat_id: int, text: str) -> None:
        posts.append((token, chat_id, text))

    sent = fire_hourly(_NOW, set(), env={}, paused=False, enabled=True, post=capture)
    assert sent is False
    assert posts == []
