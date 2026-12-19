"""MT5 candle volume is approximate. It is not CME volume. No order."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
APPROXIMATE = "APPROXIMATE"
SOURCE = "MT5"


@dataclass(frozen=True, slots=True)
class VolumeLabel:
    status: str
    tick_volume: Decimal | str
    label: str
    source: str


def label_mt5_volume(tick_volume: int | None) -> VolumeLabel:
    """A missing tick count is DATA UNAVAILABLE. A present count stays APPROXIMATE."""
    if tick_volume is None or tick_volume < 0:
        return VolumeLabel(DATA_UNAVAILABLE, DATA_UNAVAILABLE, DATA_UNAVAILABLE, SOURCE)
    return VolumeLabel("OK", Decimal(tick_volume), APPROXIMATE, SOURCE)
