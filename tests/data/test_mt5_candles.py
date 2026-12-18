"""MT5 read-only candle collector: retries, freshness, known_at."""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from decimal import Decimal
from pathlib import Path

import pytest

import xauusd.data.mt5_candles as mt5_candles
from xauusd.data.freshness import allows_green
from xauusd.data.mt5_candles import (
    DATA_UNAVAILABLE,
    STALE,
    TIMEFRAMES,
    CandleWriter,
    Mt5Rates,
    collect_candles,
    investor_credentials_from_env,
    silver_symbol,
    terminal_price_status,
)

NOW = datetime(2026, 12, 15, 7, 19, tzinfo=UTC)
BAR = datetime(2026, 12, 15, 7, 18, tzinfo=UTC)


def _rate(when: datetime = BAR) -> dict[str, object]:
    return {
        "time": int(when.timestamp()),
        "open": 2640.1,
        "high": 2641.5,
        "low": 2639.2,
        "close": 2640.8,
        "tick_volume": 120,
        "spread": 18,
        "real_volume": 0,
    }


class FlakyGateway:
    def __init__(self, rates: list[dict[str, object]], fails: int = 0) -> None:
        self.rates = rates
        self.fails = fails
        self.calls: list[tuple[str, str, int, float]] = []

    def copy_rates(
        self, symbol: str, timeframe: str, count: int, *, timeout_s: float
    ) -> list[dict[str, object]]:
        self.calls.append((symbol, timeframe, count, timeout_s))
        if self.fails:
            self.fails -= 1
            raise TimeoutError("terminal busy")
        return self.rates


class MemoryWriter:
    def __init__(self) -> None:
        self.rows: list[dict[str, object]] = []
        self.sql: str | None = None

    def insert_candles(self, sql: str, rows: list[dict[str, object]]) -> None:
        self.sql = sql
        self.rows.extend(rows)


def test_writes_normalized_candle_with_known_at() -> None:
    gateway = FlakyGateway([_rate()])
    writer = MemoryWriter()
    result = collect_candles(
        gateway,
        writer,
        symbol="XAUUSD",
        timeframe="M1",
        count=1,
        freshness=timedelta(minutes=2),
        timeout_s=5.0,
        now=NOW,
    )
    assert result == "OK"
    assert writer.sql is not None
    assert "market.candles" in writer.sql
    assert "known_at" in writer.sql
    assert "UPDATE" not in writer.sql.upper()
    row = writer.rows[0]
    assert row["symbol"] == "XAUUSD"
    assert row["open"] == Decimal("2640.1")
    assert row["high"] == Decimal("2641.5")
    assert row["low"] == Decimal("2639.2")
    assert row["close"] == Decimal("2640.8")
    assert row["bar_open"] == BAR
    assert row["known_at"] == NOW
    assert row["raw"]["open"] == 2640.1
    assert gateway.calls == [("XAUUSD", "M1", 1, 5.0)]


def test_retries_timeout_then_writes() -> None:
    gateway = FlakyGateway([_rate()], fails=2)
    writer = MemoryWriter()
    result = collect_candles(
        gateway,
        writer,
        symbol="XAUUSD",
        timeframe="M1",
        count=1,
        freshness=timedelta(minutes=2),
        timeout_s=1.0,
        now=NOW,
    )
    assert result == "OK"
    assert len(gateway.calls) == 3
    assert len(writer.rows) == 1


def test_stale_bar_is_not_written_and_blocks_green() -> None:
    old = NOW - timedelta(minutes=15, seconds=1)
    gateway = FlakyGateway([_rate(old)])
    writer = MemoryWriter()
    result = collect_candles(
        gateway,
        writer,
        symbol="XAUUSD",
        timeframe="M5",
        count=1,
        freshness=timedelta(minutes=15),
        timeout_s=5.0,
        now=NOW,
    )
    assert result == STALE
    assert allows_green(result) is False
    assert writer.rows == []


def test_past_freshness_under_15_min_is_unavailable() -> None:
    old = NOW - timedelta(minutes=10)
    writer = MemoryWriter()
    result = collect_candles(
        FlakyGateway([_rate(old)]),
        writer,
        symbol="XAUUSD",
        timeframe="M5",
        count=1,
        freshness=timedelta(minutes=2),
        timeout_s=5.0,
        now=NOW,
    )
    assert result == DATA_UNAVAILABLE
    assert writer.rows == []


def test_seven_timeframes_include_weekly() -> None:
    assert TIMEFRAMES == ("M5", "M15", "M30", "H1", "H4", "D1", "W1")
    writer = MemoryWriter()
    for timeframe in TIMEFRAMES:
        result = collect_candles(
            FlakyGateway([_rate()]),
            writer,
            symbol="XAUUSD",
            timeframe=timeframe,
            count=1,
            freshness=timedelta(minutes=15),
            timeout_s=5.0,
            now=NOW,
        )
        assert result == "OK"
    assert [row["timeframe"] for row in writer.rows] == list(TIMEFRAMES)


def test_missing_login_is_data_unavailable() -> None:
    with pytest.raises(LookupError, match=DATA_UNAVAILABLE):
        investor_credentials_from_env({})


def test_investor_password_comes_from_env() -> None:
    login, password, server = investor_credentials_from_env(
        {
            "MT5_LOGIN": "1001",
            "MT5_INVESTOR_PASSWORD": "read-only",
            "MT5_SERVER": "Broker-Demo",
        }
    )
    assert (login, password, server) == (1001, "read-only", "Broker-Demo")


class _Tick:
    def __init__(self, stamp: int | None) -> None:
        self.time = stamp


class _PriceModule:
    def __init__(self, tick: _Tick | None) -> None:
        self._tick = tick

    def initialize(self) -> bool:
        return True

    def shutdown(self) -> None:
        return None

    def symbol_select(self, symbol: str, enable: bool) -> bool:
        return True

    def symbol_info_tick(self, symbol: str) -> object:
        return self._tick


def test_fresh_tick_is_live() -> None:
    stamp = int(NOW.timestamp())
    status = terminal_price_status(NOW, module=_PriceModule(_Tick(stamp)))
    assert status == "LIVE"


def test_old_tick_is_stale() -> None:
    stamp = int((NOW - timedelta(minutes=20)).timestamp())
    status = terminal_price_status(NOW, module=_PriceModule(_Tick(stamp)))
    assert status == "STALE"
    assert allows_green(status) is False


def test_symbol_select_runs_before_the_tick() -> None:
    order: list[str] = []

    class _Ordered(_PriceModule):
        def symbol_select(self, symbol: str, enable: bool) -> bool:
            order.append("select")
            return True

        def symbol_info_tick(self, symbol: str) -> object:
            order.append("tick")
            return self._tick

    stamp = int(NOW.timestamp())
    assert terminal_price_status(NOW, module=_Ordered(_Tick(stamp))) == "LIVE"
    assert order == ["select", "tick"]


def test_missing_tick_is_none() -> None:
    assert terminal_price_status(NOW, module=_PriceModule(None)) is None


def test_unselected_symbol_is_none() -> None:
    class _Closed(_PriceModule):
        def symbol_select(self, symbol: str, enable: bool) -> bool:
            return False

    stamp = int(NOW.timestamp())
    assert terminal_price_status(NOW, module=_Closed(_Tick(stamp))) is None


def test_empty_rates_are_data_unavailable() -> None:
    writer = MemoryWriter()
    result = collect_candles(
        FlakyGateway([]),
        writer,
        symbol="XAUUSD",
        timeframe="M1",
        count=10,
        freshness=timedelta(minutes=2),
        timeout_s=5.0,
        now=NOW,
    )
    assert result == DATA_UNAVAILABLE
    assert writer.rows == []


def test_exhausted_retries_raise() -> None:
    gateway = FlakyGateway([_rate()], fails=5)
    with pytest.raises(TimeoutError):
        collect_candles(
            gateway,
            MemoryWriter(),
            symbol="XAUUSD",
            timeframe="M1",
            count=1,
            freshness=timedelta(minutes=2),
            timeout_s=5.0,
            now=NOW,
        )


def test_module_has_no_order_call() -> None:
    source = Path(mt5_candles.__file__).read_text(encoding="utf-8")
    assert "order_send" not in source


def test_silver_symbol_is_xagusd() -> None:
    assert silver_symbol() == "XAGUSD"


def test_collects_xagusd_candles() -> None:
    gateway = FlakyGateway([_rate()])
    writer = MemoryWriter()
    result = collect_candles(
        gateway,
        writer,
        symbol=silver_symbol(),
        timeframe="M5",
        count=1,
        freshness=timedelta(minutes=2),
        timeout_s=5.0,
        now=NOW,
    )
    assert result == "OK"
    assert writer.rows[0]["symbol"] == "XAGUSD"
    assert gateway.calls == [("XAGUSD", "M5", 1, 5.0)]


def test_missing_silver_rates_are_data_unavailable() -> None:
    writer = MemoryWriter()
    result = collect_candles(
        FlakyGateway([]),
        writer,
        symbol=silver_symbol(),
        timeframe="M5",
        count=10,
        freshness=timedelta(minutes=2),
        timeout_s=5.0,
        now=NOW,
    )
    assert result == DATA_UNAVAILABLE
    assert writer.rows == []


def test_missing_silver_tick_is_none() -> None:
    assert terminal_price_status(NOW, symbol=silver_symbol(), module=_PriceModule(None)) is None


def test_blank_silver_symbol_is_unavailable(tmp_path: Path) -> None:
    path = tmp_path / "config.yaml"
    path.write_text("market:\n  silver_symbol: \"\"\n", encoding="utf-8")
    with pytest.raises(LookupError, match=DATA_UNAVAILABLE):
        silver_symbol(path)


def test_protocols_cover_gateway_and_writer() -> None:
    gateway: Mt5Rates = FlakyGateway([_rate()])
    writer: CandleWriter = MemoryWriter()
    assert (
        collect_candles(
            gateway,
            writer,
            symbol="XAUUSD",
            timeframe="M1",
            count=1,
            freshness=timedelta(minutes=2),
            timeout_s=5.0,
            now=NOW,
        )
        == "OK"
    )
