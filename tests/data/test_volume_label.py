"""MT5 volume stays approximate. Missing count is DATA UNAVAILABLE."""

from decimal import Decimal

from xauusd.data.volume_label import APPROXIMATE, DATA_UNAVAILABLE, label_mt5_volume


def test_tick_count_is_approximate() -> None:
    row = label_mt5_volume(120)
    assert row.status == "OK"
    assert row.tick_volume == Decimal(120)
    assert row.label == APPROXIMATE
    assert row.source == "MT5"


def test_missing_volume_is_unavailable() -> None:
    row = label_mt5_volume(None)
    assert row.status == DATA_UNAVAILABLE
    assert row.label == DATA_UNAVAILABLE
