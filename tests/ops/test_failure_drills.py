"""T-077 drills: API down, bad payload, DST/UTC, delivery fail. No restore invented."""

from __future__ import annotations

from datetime import UTC, datetime
from zoneinfo import ZoneInfo

import httpx
import pytest

from xauusd.data.fed_docs import DATA_UNAVAILABLE, FedRead, collect_fed_documents
from xauusd.delivery.telegram import send_telegram
from xauusd.ops.beat import app
from xauusd.ops.pause import emit_signal

NOW = datetime(2026, 3, 8, 7, 0, tzinfo=UTC)


class _Writer:
    def __init__(self) -> None:
        self.rows: list[dict[str, object]] = []

    def insert_documents(self, sql: str, rows: list[dict[str, object]]) -> None:
        self.rows.extend(rows)


def test_api_down_is_data_unavailable_and_writes_nothing() -> None:
    writer = _Writer()

    def _down(timeout_s: float) -> str:
        raise httpx.ConnectTimeout("api down")

    got = collect_fed_documents(writer, now=NOW, fetch=_down)
    assert got == FedRead(DATA_UNAVAILABLE, NOW, ())
    assert writer.rows == []
    assert got.status == "DATA UNAVAILABLE"


def test_bad_news_payload_is_data_unavailable() -> None:
    writer = _Writer()
    got = collect_fed_documents(writer, now=NOW, fetch=lambda timeout_s: "not-xml<<<")
    assert got.status == DATA_UNAVAILABLE
    assert writer.rows == []


def test_naive_clock_is_rejected() -> None:
    writer = _Writer()
    with pytest.raises(ValueError, match="UTC"):
        collect_fed_documents(
            writer,
            now=datetime(2026, 3, 8, 7, 0),  # noqa: DTZ001 — naive on purpose
            fetch=lambda timeout_s: "<rss/>",
        )


def test_hourly_beat_stays_utc_across_dst() -> None:
    assert app.conf.timezone == "UTC"
    assert app.conf.enable_utc is True
    ny = NOW.astimezone(ZoneInfo("America/New_York"))
    assert ny.tzinfo is not None
    assert NOW.tzinfo is UTC
    assert NOW.hour == 7


def test_delivery_fail_does_not_consume_the_key() -> None:
    calls = {"n": 0}

    def _fail(token: str, chat_id: int, text: str) -> None:
        calls["n"] += 1
        raise RuntimeError("telegram send failed")

    tok = "t077-fixture"
    sent = send_telegram(
        token=tok,
        chat_id=1,
        whitelist=frozenset({1}),
        text="hello",
        key="sig-t077|ACTIVE|hourly",
        post=_fail,
        attempts=3,
    )
    assert sent is False
    assert calls["n"] == 3
    sent_ok = send_telegram(
        token=tok,
        chat_id=1,
        whitelist=frozenset({1}),
        text="hello",
        key="sig-t077|ACTIVE|hourly",
        post=lambda token, chat_id, text: None,
        attempts=1,
    )
    assert sent_ok is True


def test_restore_steps_unnamed_keep_pause_not_green() -> None:
    """No restore runbook is named. Do not invent steps. Pause still blocks."""
    assert emit_signal(paused=True, proposal="LONG") is None
