"""DXY and Treasury yield moves from injected prints. Not a trade signal."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import datetime, timedelta
from decimal import Decimal

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
UP = "UP"
DOWN = "DOWN"
FLAT = "FLAT"


@dataclass(frozen=True, slots=True)
class Print:
    known_at: datetime
    value: Decimal


@dataclass(frozen=True, slots=True)
class DollarYieldBoard:
    status: str
    dxy: str
    two_y: str
    ten_y: str
    real_yield: str
    nominal_minus_real: Decimal | str
    gold_dxy_correlation: str


def dollar_yield_board(
    now: datetime,
    *,
    dxy: Sequence[Print] | None,
    two_y: Sequence[Print] | None,
    ten_y: Sequence[Print] | None,
    real_yield: Sequence[Print] | None,
) -> DollarYieldBoard:
    """Last vs prior print only. Missing series is DATA UNAVAILABLE. No BUY/SELL."""
    if now.utcoffset() != timedelta(0):
        raise ValueError("now must be timezone-aware UTC")
    dxy_move = _move(dxy, now)
    two_move = _move(two_y, now)
    ten_move = _move(ten_y, now)
    real_move = _move(real_yield, now)
    spread: Decimal | str = DATA_UNAVAILABLE
    if ten_y is not None and real_yield is not None:
        last_ten = _last(ten_y, now)
        last_real = _last(real_yield, now)
        if last_ten is not None and last_real is not None:
            spread = last_ten - last_real
    status = (
        DATA_UNAVAILABLE
        if all(item is None for item in (dxy, two_y, ten_y, real_yield))
        else "OK"
    )
    return DollarYieldBoard(
        status=status,
        dxy=dxy_move,
        two_y=two_move,
        ten_y=ten_move,
        real_yield=real_move,
        nominal_minus_real=spread,
        gold_dxy_correlation=DATA_UNAVAILABLE,
    )


def _move(rows: Sequence[Print] | None, now: datetime) -> str:
    if rows is None or len(rows) < 2:
        return DATA_UNAVAILABLE
    valid = [item for item in (_valid(item, now) for item in rows) if item is not None]
    if len(valid) < 2:
        return DATA_UNAVAILABLE
    valid.sort(key=lambda item: item.known_at)
    prior, last = valid[-2], valid[-1]
    if last.value > prior.value:
        return UP
    if last.value < prior.value:
        return DOWN
    return FLAT


def _last(rows: Sequence[Print], now: datetime) -> Decimal | None:
    valid = [item for item in (_valid(item, now) for item in rows) if item is not None]
    if not valid:
        return None
    valid.sort(key=lambda item: item.known_at)
    return valid[-1].value


def _valid(item: Print, now: datetime) -> Print | None:
    if item.known_at.utcoffset() != timedelta(0):
        return None
    if item.known_at > now:
        return None
    return item
