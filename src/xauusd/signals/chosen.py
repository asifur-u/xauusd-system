"""Candidate C only. P: values are the frozen section 4 and 1 numbers.

Section 4 names no expiry, so this module does not set one.
Trend uses the last 3 confirmed swing highs and last 3 confirmed swing lows.
A 5-bar fractal is known only after its 2 confirming bars.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import datetime, timedelta
from decimal import Decimal

from xauusd.signals.htf_bias import (  # type: ignore[import-untyped]
    BiasDirection,
    VoteStatus,
    vote,
)

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
NO_TRADE = "NO TRADE"
SETUP = "SETUP"
UP = "UP"
DOWN = "DOWN"

P_ADX_H1 = Decimal("20")
P_SWINGS = 3
P_FRACTAL = 2
P_RETRACE_LOW = Decimal("38") / Decimal("100")
P_RETRACE_HIGH = Decimal("62") / Decimal("100")
P_STOP_ATR = Decimal("25") / Decimal("100")
P_TP1_R = Decimal("2")
P_INVALIDATION = Decimal("786") / Decimal("1000")
ATR_BOUND_LOW = Decimal("1.0")
ATR_BOUND_HIGH = Decimal("3.0")
MIN_RR = Decimal("2.0")
STALE_AFTER = timedelta(minutes=15)


@dataclass(frozen=True, slots=True)
class Candle:
    known_at: datetime
    high: Decimal
    low: Decimal


@dataclass(frozen=True, slots=True)
class Swing:
    kind: str
    price: Decimal
    known_at: datetime | None = None


@dataclass(frozen=True, slots=True)
class Chosen:
    decision: str
    direction: str | None
    entry_low: Decimal | None
    entry_high: Decimal | None
    stop: Decimal | None
    tp1: Decimal | None
    tp2: Decimal | None
    invalidation: Decimal | None
    expiry: None


def _utc(moment: datetime) -> None:
    if moment.utcoffset() != timedelta(0):
        raise ValueError("timestamp must be timezone-aware UTC")


def _blank(decision: str = NO_TRADE) -> Chosen:
    return Chosen(decision, None, None, None, None, None, None, None, None)


def _vote_label(raw: str | None) -> str | None:
    if raw in {UP, "BUY"}:
        return "BUY"
    if raw in {DOWN, "SELL"}:
        return "SELL"
    return raw


def entry_band(start: Decimal, end: Decimal) -> tuple[Decimal, Decimal]:
    """38% to 62% of the impulse leg, nearer to the end at 38%."""
    span = abs(end - start)
    deep = P_RETRACE_HIGH * span
    shallow = P_RETRACE_LOW * span
    if end > start:
        return end - deep, end - shallow
    return end + shallow, end + deep


def stop_price(start: Decimal, end: Decimal, atr: Decimal, costs: Decimal) -> Decimal:
    """Beyond the leg start by P: 0.25 ATR, then costs."""
    buffer = P_STOP_ATR * atr
    if end > start:
        return start - buffer - costs
    return start + buffer + costs


def invalidation_level(start: Decimal, end: Decimal) -> Decimal:
    """78.6% of the leg, measured from the end back toward the start."""
    span = abs(end - start)
    shift = P_INVALIDATION * span
    if end > start:
        return end - shift
    return end + shift


def confirmed_fractals(candles: Sequence[Candle]) -> tuple[Swing, ...]:
    """5-bar fractal. known_at is the close of the second confirming bar."""
    if len(candles) < 5:
        return ()
    rows: list[Swing] = []
    for index in range(P_FRACTAL, len(candles) - P_FRACTAL):
        mid = candles[index]
        wing = (*candles[index - P_FRACTAL : index], *candles[index + 1 : index + 1 + P_FRACTAL])
        known = candles[index + P_FRACTAL].known_at
        if all(mid.high > bar.high for bar in wing):
            rows.append(Swing("HIGH", mid.high, known))
        if all(mid.low < bar.low for bar in wing):
            rows.append(Swing("LOW", mid.low, known))
    return tuple(rows)


def _known(swings: tuple[Swing, ...], now: datetime) -> tuple[Swing, ...]:
    return tuple(item for item in swings if item.known_at is None or item.known_at <= now)


def _sequence(swings: tuple[Swing, ...], direction: str) -> bool:
    highs = [item.price for item in swings if item.kind == "HIGH"][-P_SWINGS:]
    lows = [item.price for item in swings if item.kind == "LOW"][-P_SWINGS:]
    if len(highs) < P_SWINGS or len(lows) < P_SWINGS:
        return False
    if direction == UP:
        return _strict(highs, rising=True) and _strict(lows, rising=True)
    return _strict(highs, rising=False) and _strict(lows, rising=False)


def _strict(prices: list[Decimal], *, rising: bool) -> bool:
    if len(prices) < 2:
        return False
    pairs = zip(prices, prices[1:], strict=False)
    if rising:
        return all(right > left for left, right in pairs)
    return all(right < left for left, right in pairs)


def evaluate_candidate_c(
    *,
    weekly: str | None,
    daily: str | None,
    h4: str | None,
    swings: tuple[Swing, ...] | None,
    leg_start: Decimal,
    leg_end: Decimal,
    price: Decimal,
    m15_with_trend: bool,
    adx_h1: Decimal | None,
    atr_h1: Decimal | None,
    costs: Decimal,
    prior_h1_extreme: Decimal,
    h1_close: Decimal | None,
    now: datetime,
    price_time: datetime,
    news_window: bool = False,
    spread_above_limit: bool = False,
    risk_lock: bool = False,
    backtest_passed: bool = False,
) -> Chosen:
    """Candidate C. A failed line is NO TRADE. No order. No BUY/SELL until PASSED."""
    _utc(now)
    _utc(price_time)
    if adx_h1 is None or atr_h1 is None or swings is None:
        return _blank(DATA_UNAVAILABLE)
    htf = vote(
        weekly=_vote_label(weekly),
        daily=_vote_label(daily),
        h4=_vote_label(h4),
    )
    if htf.status == VoteStatus.DATA_UNAVAILABLE:
        return _blank(DATA_UNAVAILABLE)
    if htf.direction == BiasDirection.NO_TRADE:
        return _blank()
    direction = UP if htf.direction == BiasDirection.BUY else DOWN
    if news_window or spread_above_limit or risk_lock:
        return _blank()
    if now - price_time > STALE_AFTER:
        return _blank()
    if adx_h1 < P_ADX_H1:
        return _blank()
    if not _sequence(_known(swings, now), direction):
        return _blank()
    if (direction == UP and leg_end <= leg_start) or (direction == DOWN and leg_end >= leg_start):
        return _blank()
    if not m15_with_trend:
        return _blank()
    low, high = entry_band(leg_start, leg_end)
    if price < low or price > high:
        return _blank()
    stop = stop_price(leg_start, leg_end, atr_h1, costs)
    risk = abs(price - stop)
    if atr_h1 <= 0 or risk / atr_h1 < ATR_BOUND_LOW or risk / atr_h1 > ATR_BOUND_HIGH:
        return _blank()
    if P_TP1_R < MIN_RR:
        return _blank()
    if direction == UP:
        tp1 = price + P_TP1_R * risk
    else:
        tp1 = price - P_TP1_R * risk
    if h1_close is not None:
        level = invalidation_level(leg_start, leg_end)
        if direction == UP and h1_close < level:
            return _blank()
        if direction == DOWN and h1_close > level:
            return _blank()
    if backtest_passed:
        live = BiasDirection.BUY if direction == UP else BiasDirection.SELL
    else:
        live = SETUP
    return Chosen(
        decision=live,
        direction=direction,
        entry_low=low,
        entry_high=high,
        stop=stop,
        tp1=tp1,
        tp2=prior_h1_extreme,
        invalidation=invalidation_level(leg_start, leg_end),
        expiry=None,
    )
