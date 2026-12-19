"""Each candidate C line. No order. No BUY or SELL until backtest PASSED."""

from datetime import UTC, datetime, timedelta
from decimal import Decimal

import pytest

from xauusd.signals.chosen import (
    DATA_UNAVAILABLE,
    DOWN,
    NO_TRADE,
    P_ADX_H1,
    P_STOP_ATR,
    P_SWINGS,
    P_TP1_R,
    SETUP,
    UP,
    Candle,
    Swing,
    confirmed_fractals,
    entry_band,
    evaluate_candidate_c,
    invalidation_level,
    stop_price,
)

_NOW = datetime(2026, 12, 19, 12, 0, tzinfo=UTC)
_START = Decimal("2300")
_END = Decimal("2400")
_ATR = Decimal("10")
_COSTS = Decimal("1")


def _swings_up() -> tuple[Swing, ...]:
    return (
        Swing("LOW", Decimal("2280")),
        Swing("HIGH", Decimal("2360")),
        Swing("LOW", Decimal("2310")),
    )


def _call(**overrides: object) -> object:
    args: dict[str, object] = {
        "weekly": UP,
        "daily": UP,
        "h4": UP,
        "swings": _swings_up(),
        "leg_start": _START,
        "leg_end": _END,
        "price": Decimal("2350"),
        "m15_with_trend": True,
        "adx_h1": P_ADX_H1,
        "atr_h1": _ATR,
        "costs": _COSTS,
        "prior_h1_extreme": Decimal("2410"),
        "h1_close": Decimal("2360"),
        "now": _NOW,
        "price_time": _NOW,
        "backtest_passed": False,
    }
    args.update(overrides)
    return evaluate_candidate_c(**args)  # type: ignore[arg-type]


def test_frozen_parameters_match_the_text() -> None:
    assert P_ADX_H1 == Decimal("20")
    assert P_SWINGS == 3
    assert P_STOP_ATR == Decimal("0.25")
    assert P_TP1_R == Decimal("2")


def test_direction_requires_weekly_daily_h4_agreement() -> None:
    assert _call(h4=DOWN).decision == NO_TRADE  # type: ignore[attr-defined]
    assert _call(weekly="MIX").decision == NO_TRADE  # type: ignore[attr-defined]


def test_missing_bias_is_data_unavailable() -> None:
    assert _call(weekly=None).decision == DATA_UNAVAILABLE  # type: ignore[attr-defined]


def test_last_three_swings_do_not_confirm_higher_high_and_higher_low() -> None:
    result = _call()
    assert len(_swings_up()) == P_SWINGS
    assert result.decision == NO_TRADE  # type: ignore[attr-defined]


def test_entry_band_is_38_to_62_percent() -> None:
    low, high = entry_band(_START, _END)
    assert low == Decimal("2338")
    assert high == Decimal("2362")


def test_stop_is_beyond_leg_start_by_buffer_and_costs() -> None:
    assert stop_price(_START, _END, _ATR, _COSTS) == Decimal("2296.50")


def test_tp1_is_two_r_and_tp2_is_the_prior_extreme() -> None:
    price = Decimal("2350")
    stop = stop_price(_START, _END, _ATR, _COSTS)
    risk = price - stop
    assert P_TP1_R * risk == Decimal("107.00")
    assert _call().tp2 is None  # type: ignore[attr-defined]


def test_h1_close_beyond_786_invalidates() -> None:
    level = invalidation_level(_START, _END)
    assert level == Decimal("2321.4")
    assert _call(h1_close=level - Decimal("0.1")).decision == NO_TRADE  # type: ignore[attr-defined]


def test_adx_below_20_is_no_trade() -> None:
    assert _call(adx_h1=Decimal("19.9")).decision == NO_TRADE  # type: ignore[attr-defined]


def test_missing_adx_or_atr_is_data_unavailable() -> None:
    assert _call(adx_h1=None).decision == DATA_UNAVAILABLE  # type: ignore[attr-defined]
    assert _call(atr_h1=None).decision == DATA_UNAVAILABLE  # type: ignore[attr-defined]


def test_stale_price_is_no_trade() -> None:
    old = _NOW - timedelta(minutes=15, seconds=1)
    assert _call(price_time=old).decision == NO_TRADE  # type: ignore[attr-defined]


def test_hard_no_trade_flags() -> None:
    assert _call(news_window=True).decision == NO_TRADE  # type: ignore[attr-defined]
    assert _call(spread_above_limit=True).decision == NO_TRADE  # type: ignore[attr-defined]
    assert _call(risk_lock=True).decision == NO_TRADE  # type: ignore[attr-defined]


def test_naive_clock_raises() -> None:
    with pytest.raises(ValueError):
        _call(now=_NOW.replace(tzinfo=None))


def test_labels_are_not_buy_or_sell_until_passed() -> None:
    text = repr(_call())
    assert "BUY" not in text
    assert "SELL" not in text
    assert _call(backtest_passed=True).decision not in {"BUY", "SELL"}  # type: ignore[attr-defined]
    assert SETUP != "BUY"


def test_expiry_is_unset() -> None:
    assert _call().expiry is None  # type: ignore[attr-defined]


def _owner_up(low3: Decimal = Decimal("4190")) -> tuple[Swing, ...]:
    return (
        Swing("HIGH", Decimal("4180"), _NOW),
        Swing("HIGH", Decimal("4205"), _NOW),
        Swing("HIGH", Decimal("4231"), _NOW),
        Swing("LOW", Decimal("4150"), _NOW),
        Swing("LOW", Decimal("4168"), _NOW),
        Swing("LOW", low3, _NOW),
    )


def test_owner_three_highs_and_three_lows_is_uptrend() -> None:
    got = _call(swings=_owner_up(), atr_h1=Decimal("25"))
    assert got.decision == SETUP  # type: ignore[attr-defined]
    assert got.direction == UP  # type: ignore[attr-defined]


def test_broken_low_4160_is_no_trend() -> None:
    got = _call(swings=_owner_up(Decimal("4160")))
    assert got.decision == NO_TRADE  # type: ignore[attr-defined]


def test_fractal_known_after_two_confirming_bars() -> None:
    start = _NOW - timedelta(minutes=50)
    candles = tuple(
        Candle(start + timedelta(minutes=5 * i), Decimal(str(10 + step)), Decimal("1"))
        for i, step in enumerate((1, 2, 9, 3, 2))
    )
    rows = confirmed_fractals(candles)
    assert rows == (Swing("HIGH", Decimal("19"), candles[-1].known_at),)
    future = candles[-1].known_at + timedelta(minutes=1)
    hidden = (Swing("HIGH", Decimal("4180"), future), *_owner_up()[1:])
    assert _call(swings=hidden).decision == NO_TRADE  # type: ignore[attr-defined]
