"""T-065 history dump. Fakes only. No keys, no network, no order."""

from __future__ import annotations

from datetime import UTC, datetime
from decimal import Decimal

import pytest

from xauusd.data.history_parquet import (
    DATA_UNAVAILABLE,
    MemorySink,
    dump_history,
)

NOW = datetime(2026, 12, 18, 6, 0, tzinfo=UTC)
BAR = datetime(2026, 12, 18, 5, 55, tzinfo=UTC)


def _rate(when: datetime = BAR) -> dict[str, object]:
    return {
        "time": int(when.timestamp()),
        "open": "2640.1",
        "high": "2641.5",
        "low": "2639.2",
        "close": "2640.8",
    }


class FakeMt5:
    def __init__(self, rates: list[dict[str, object]] | None = None) -> None:
        self.rates = rates if rates is not None else [_rate()]
        self.calls: list[tuple[str, str, int]] = []

    def copy_rates(
        self, symbol: str, timeframe: str, count: int, *, timeout_s: float
    ) -> list[dict[str, object]]:
        self.calls.append((symbol, timeframe, count))
        return self.rates


class FakeCrypto:
    def __init__(self, rates: list[dict[str, object]] | None = None) -> None:
        self.rates = rates if rates is not None else [_rate()]
        self.calls: list[str] = []

    def fetch_ohlc(self, symbol: str, *, count: int) -> list[dict[str, object]]:
        self.calls.append(symbol)
        return self.rates


def test_xauusd_mt5_writes_decimal_bars() -> None:
    sink = MemorySink()
    mt5 = FakeMt5()
    got = dump_history(
        symbol="XAUUSD",
        timeframe="M5",
        count=1,
        known_at=NOW,
        mt5=mt5,
        sink=sink,
    )
    assert got == "OK"
    assert sink.rows[0]["open"] == Decimal("2640.1")
    assert sink.rows[0]["known_at"] == NOW
    assert mt5.calls[0][0] == "XAUUSD"


def test_xagusd_mt5_is_phase1() -> None:
    sink = MemorySink()
    mt5 = FakeMt5()
    got = dump_history(
        symbol="XAGUSD",
        timeframe="M5",
        count=1,
        known_at=NOW,
        mt5=mt5,
        sink=sink,
    )
    assert got == "OK"
    assert mt5.calls[0][0] == "XAGUSD"


def test_btc_eth_use_public_fetch_not_mt5() -> None:
    sink = MemorySink()
    crypto = FakeCrypto()
    mt5 = FakeMt5()
    btc = dump_history(
        symbol="BTC", timeframe="M5", count=1, known_at=NOW, crypto=crypto, sink=sink
    )
    eth = dump_history(
        symbol="ETH", timeframe="M5", count=1, known_at=NOW, crypto=crypto, sink=sink
    )
    assert btc == "OK"
    assert eth == "OK"
    assert crypto.calls == ["BTC", "ETH"]
    assert mt5.calls == []


def test_empty_mt5_is_data_unavailable() -> None:
    sink = MemorySink()
    got = dump_history(
        symbol="XAUUSD",
        timeframe="M5",
        count=1,
        known_at=NOW,
        mt5=FakeMt5([]),
        sink=sink,
    )
    assert got == DATA_UNAVAILABLE
    assert sink.rows == []


def test_missing_ohlc_is_data_unavailable() -> None:
    sink = MemorySink()
    got = dump_history(
        symbol="BTC",
        timeframe="M5",
        count=1,
        known_at=NOW,
        crypto=FakeCrypto([{"time": int(BAR.timestamp())}]),
        sink=sink,
    )
    assert got == DATA_UNAVAILABLE
    assert sink.rows == []


def test_phase2_symbol_is_data_unavailable() -> None:
    sink = MemorySink()
    got = dump_history(
        symbol="SOL", timeframe="M5", count=1, known_at=NOW, crypto=FakeCrypto(), sink=sink
    )
    assert got == DATA_UNAVAILABLE
    assert sink.rows == []


def test_naive_known_at_raises() -> None:
    with pytest.raises(ValueError, match="UTC"):
        dump_history(
            symbol="XAUUSD",
            timeframe="M5",
            count=1,
            known_at=datetime(2026, 12, 18, 6, 0),  # noqa: DTZ001 — naive on purpose
            mt5=FakeMt5(),
            sink=MemorySink(),
        )


def test_no_api_key_names_in_module() -> None:
    from pathlib import Path

    text = Path("src/xauusd/data/history_parquet.py").read_text(encoding="utf-8")
    for needle in ("API_KEY", "SECRET", "api_key", "Bearer"):
        assert needle not in text
