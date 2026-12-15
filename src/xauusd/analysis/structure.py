"""Closed-candle Williams fractal and Wilder ATR. Deterministic. No orders."""

from dataclasses import dataclass
from decimal import Decimal
from enum import StrEnum
from typing import Literal

DATA_UNAVAILABLE: Literal["DATA UNAVAILABLE"] = "DATA UNAVAILABLE"
ATR_PERIOD = 14
FRACTAL_WING = 2


class SwingKind(StrEnum):
    HIGH = "HIGH"
    LOW = "LOW"


class SwingLabel(StrEnum):
    HH = "HH"
    LH = "LH"
    HL = "HL"
    LL = "LL"


@dataclass(frozen=True, slots=True)
class ClosedBar:
    high: Decimal
    low: Decimal
    close: Decimal

    def __post_init__(self) -> None:
        if not isinstance(self.high, Decimal) or not isinstance(self.low, Decimal):
            raise TypeError("high and low must be Decimal")
        if not isinstance(self.close, Decimal):
            raise TypeError("close must be Decimal")
        if self.high < self.low:
            raise ValueError("high below low")


@dataclass(frozen=True, slots=True)
class Swing:
    index: int
    kind: SwingKind
    price: Decimal
    label: SwingLabel | None


def swings(bars: tuple[ClosedBar, ...] | list[ClosedBar]) -> tuple[Swing, ...]:
    """Label strict 5-bar fractals. A bar confirms only after two closes to its right."""
    found: list[Swing] = []
    last_high: Decimal | None = None
    last_low: Decimal | None = None
    wing = FRACTAL_WING
    for index in range(wing, len(bars) - wing):
        high = bars[index].high
        low = bars[index].low
        if all(high > bars[index + offset].high for offset in (-2, -1, 1, 2)):
            label = _high_label(high, last_high)
            found.append(Swing(index, SwingKind.HIGH, high, label))
            last_high = high
        if all(low < bars[index + offset].low for offset in (-2, -1, 1, 2)):
            label = _low_label(low, last_low)
            found.append(Swing(index, SwingKind.LOW, low, label))
            last_low = low
    return tuple(found)


def wilder_atr(
    bars: tuple[ClosedBar, ...] | list[ClosedBar],
    period: int = ATR_PERIOD,
) -> Decimal | Literal["DATA UNAVAILABLE"]:
    """Wilder ATR on closed bars. Fewer than `period` true ranges is DATA UNAVAILABLE."""
    if period < 1:
        raise ValueError("period must be positive")
    ranges = _true_ranges(bars)
    if len(ranges) < period:
        return DATA_UNAVAILABLE
    atr = sum(ranges[:period], Decimal(0)) / Decimal(period)
    smooth = Decimal(period - 1)
    width = Decimal(period)
    for true_range in ranges[period:]:
        atr = (atr * smooth + true_range) / width
    return atr


def _true_ranges(bars: tuple[ClosedBar, ...] | list[ClosedBar]) -> tuple[Decimal, ...]:
    ranges: list[Decimal] = []
    for index in range(1, len(bars)):
        high = bars[index].high
        low = bars[index].low
        previous = bars[index - 1].close
        ranges.append(max(high - low, abs(high - previous), abs(low - previous)))
    return tuple(ranges)


def _high_label(price: Decimal, previous: Decimal | None) -> SwingLabel | None:
    if previous is None or price == previous:
        return None
    if price > previous:
        return SwingLabel.HH
    return SwingLabel.LH


def _low_label(price: Decimal, previous: Decimal | None) -> SwingLabel | None:
    if previous is None or price == previous:
        return None
    if price > previous:
        return SwingLabel.HL
    return SwingLabel.LL
