"""DXY tick from a faked MT5 terminal. No live login."""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from decimal import Decimal
from pathlib import Path

import pytest
import yaml

import xauusd.data.dxy as dxy
from xauusd.data.dxy import DATA_UNAVAILABLE, collect_dxy, dxy_symbol, peek_dxy_bid
from xauusd.data.feeds import feed_status

NOW = datetime(2026, 12, 18, 8, 0, tzinfo=UTC)
CONFIG = Path("config/config.yaml")
SOURCE = Path(dxy.__file__)


class _Tick:
    def __init__(self, stamp: int, *, bid: object = 104.25, ask: object = 104.27) -> None:
        self.time = stamp
        self.bid = bid
        self.ask = ask


class FakeTerminal:
    def __init__(
        self,
        tick: object | None,
        *,
        selected: bool = True,
        error: BaseException | None = None,
    ) -> None:
        self.tick = tick
        self.selected = selected
        self.error = error
        self.symbols: list[str] = []

    def symbol_select(self, symbol: str, enable: bool) -> bool:
        self.symbols.append(symbol)
        return self.selected

    def symbol_info_tick(self, symbol: str) -> object:
        if self.error is not None:
            raise self.error
        return self.tick


class MemoryWriter:
    def __init__(self) -> None:
        self.rows: list[dict[str, object]] = []
        self.sql: str | None = None

    def insert_prices(self, sql: str, rows: list[dict[str, object]]) -> None:
        self.sql = sql
        self.rows.extend(rows)


def _tick(when: datetime = NOW) -> _Tick:
    return _Tick(int(when.timestamp()))


def test_config_dxy_symbol_is_dxy() -> None:
    raw = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
    assert raw["market"]["dxy_symbol"] == "DXY"
    assert dxy_symbol(CONFIG) == "DXY"


def test_feed_status_unavailable_until_live_tick() -> None:
    writer = MemoryWriter()
    terminal = FakeTerminal(tick=None)
    assert feed_status("dxy") == DATA_UNAVAILABLE
    assert collect_dxy(terminal, writer, known_at=NOW) == DATA_UNAVAILABLE
    assert writer.rows == []
    terminal.tick = _tick(NOW)
    assert collect_dxy(terminal, writer, known_at=NOW) == "OK"
    assert len(writer.rows) == 1


def test_peek_dxy_bid_does_not_store() -> None:
    writer = MemoryWriter()
    terminal = FakeTerminal(_tick(NOW))
    assert peek_dxy_bid(terminal, known_at=NOW) == Decimal("104.25")
    assert writer.rows == []
    assert peek_dxy_bid(FakeTerminal(tick=None), known_at=NOW) is None


def test_live_tick_is_decimal_on_market_prices() -> None:
    writer = MemoryWriter()
    terminal = FakeTerminal(_tick(NOW))
    result = collect_dxy(terminal, writer, known_at=NOW)
    assert result == "OK"
    assert writer.sql is not None
    assert "market.prices" in writer.sql
    assert "UPDATE" not in writer.sql.upper()
    row = writer.rows[0]
    assert row["symbol"] == "DXY"
    assert row["bid"] == Decimal("104.25")
    assert row["ask"] == Decimal("104.27")
    assert isinstance(row["bid"], Decimal)
    assert row["known_at"] == NOW
    assert terminal.symbols == ["DXY"]


def test_missing_symbol_stores_nothing() -> None:
    writer = MemoryWriter()
    terminal = FakeTerminal(_tick(NOW), selected=False)
    assert collect_dxy(terminal, writer, known_at=NOW) == DATA_UNAVAILABLE
    assert writer.rows == []


def test_blank_tick_stores_nothing() -> None:
    writer = MemoryWriter()
    terminal = FakeTerminal(_Tick(int(NOW.timestamp()), bid=None, ask=None))
    assert collect_dxy(terminal, writer, known_at=NOW) == DATA_UNAVAILABLE
    assert writer.rows == []


def test_error_stores_nothing() -> None:
    writer = MemoryWriter()
    terminal = FakeTerminal(_tick(NOW), error=OSError("terminal"))
    assert collect_dxy(terminal, writer, known_at=NOW) == DATA_UNAVAILABLE
    assert writer.rows == []


def test_stale_quote_stores_nothing() -> None:
    writer = MemoryWriter()
    old = NOW - timedelta(minutes=16)
    terminal = FakeTerminal(_tick(old))
    assert collect_dxy(terminal, writer, known_at=NOW) == DATA_UNAVAILABLE
    assert writer.rows == []


def test_naive_known_at_raises() -> None:
    with pytest.raises(ValueError, match="known_at"):
        collect_dxy(
            FakeTerminal(_tick(NOW)),
            MemoryWriter(),
            known_at=NOW.replace(tzinfo=None),
        )


def test_source_has_no_order_or_score() -> None:
    text = SOURCE.read_text(encoding="utf-8").lower()
    for banned in (
        "order_send",
        "buy",
        "sell",
        "strength_score",
        "momentum",
        "correlation",
        "usdx",
    ):
        assert banned not in text
    assert "MetaTrader5" not in SOURCE.read_text(encoding="utf-8")
