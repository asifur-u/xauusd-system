"""T-018 failure cases: stale price, pause, duplicate send, missing feed.

Contracts the product must meet (not implemented here):
- ``xauusd.ops.pause.emit_signal(paused, proposal)`` returns None when paused.
- ``xauusd.delivery.telegram.deliver_once(key, send)`` invokes send only the first time.
"""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from decimal import Decimal

from xauusd.data.freshness import STALE, allows_green, xauusd_price_status
from xauusd.data.mt5_candles import DATA_UNAVAILABLE, collect_candles
from xauusd.delivery.telegram import dedupe_key

NOW = datetime(2026, 12, 27, 8, 0, tzinfo=UTC)


class _EmptyFeed:
    def copy_rates(
        self, symbol: str, timeframe: str, count: int, *, timeout_s: float
    ) -> list[dict[str, object]]:
        return []


class _Writer:
    def __init__(self) -> None:
        self.rows: list[dict[str, object]] = []

    def insert_candles(self, sql: str, rows: list[dict[str, object]]) -> None:
        self.rows.extend(rows)


def test_price_older_than_15_min_is_stale_and_not_green() -> None:
    status = xauusd_price_status(timedelta(minutes=15, seconds=1))
    assert status == STALE
    assert allows_green(status) is False


def test_pause_produces_no_signal() -> None:
    from xauusd.ops.pause import emit_signal

    assert emit_signal(paused=True, proposal="LONG") is None


def test_same_dedupe_key_does_not_send_twice() -> None:
    from xauusd.delivery.telegram import deliver_once

    sent: list[str] = []
    key = dedupe_key("sig-t018", "ACTIVE", "instant")

    def _send(dedupe: str) -> None:
        sent.append(dedupe)

    assert deliver_once(key, _send) is True
    assert deliver_once(key, _send) is False
    assert sent == [key]


def test_missing_feed_is_data_unavailable_not_a_number() -> None:
    writer = _Writer()
    result = collect_candles(
        _EmptyFeed(),
        writer,
        symbol="XAUUSD",
        timeframe="M1",
        count=1,
        freshness=timedelta(minutes=15),
        timeout_s=5.0,
        now=NOW,
    )
    assert result == DATA_UNAVAILABLE
    assert result == "DATA UNAVAILABLE"
    assert writer.rows == []
    assert not isinstance(result, Decimal)
