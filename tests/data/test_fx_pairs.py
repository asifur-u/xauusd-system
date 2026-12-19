"""Injected FX bids. No HTTP. A missing pair stays DATA UNAVAILABLE."""

from datetime import UTC, datetime
from decimal import Decimal

import pytest

from xauusd.data.fx_pairs import DATA_UNAVAILABLE, PAIRS, FxTick, read_fx_pairs

_NOW = datetime(2026, 12, 19, 12, 0, tzinfo=UTC)


def test_five_pairs_are_named() -> None:
    assert PAIRS == ("EURUSD", "USDJPY", "GBPUSD", "USDCHF", "USDCNH")


def test_missing_feed_is_unavailable() -> None:
    rows = read_fx_pairs(_NOW, None)
    assert len(rows) == 5
    assert all(row.status == DATA_UNAVAILABLE for row in rows)


def test_usdcnh_can_be_missing() -> None:
    ticks = {
        "EURUSD": FxTick(Decimal("1.08"), _NOW),
        "USDJPY": FxTick(Decimal("150.1"), _NOW),
        "GBPUSD": FxTick(Decimal("1.27"), _NOW),
        "USDCHF": FxTick(Decimal("0.88"), _NOW),
    }
    rows = {row.symbol: row for row in read_fx_pairs(_NOW, ticks)}
    assert rows["EURUSD"].bid == Decimal("1.08")
    assert rows["USDCNH"].status == DATA_UNAVAILABLE


def test_bid_without_source_time_is_unavailable() -> None:
    rows = {row.symbol: row for row in read_fx_pairs(_NOW, {"EURUSD": Decimal("1.08")})}
    assert rows["EURUSD"].status == DATA_UNAVAILABLE


def test_future_source_time_is_unavailable() -> None:
    later = datetime(2026, 12, 20, 12, 0, tzinfo=UTC)
    rows = read_fx_pairs(_NOW, {"EURUSD": FxTick(Decimal("1.08"), later)})
    assert rows[0].status == DATA_UNAVAILABLE


def test_naive_now_raises() -> None:
    with pytest.raises(ValueError):
        read_fx_pairs(_NOW.replace(tzinfo=None), {})
