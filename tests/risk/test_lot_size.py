"""T-015 lot size. Caps come from config/config.yaml (0.5% and 1.0%)."""

from decimal import Decimal

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from xauusd.risk.lot import LotStatus, RiskLimitError, lot_size

_POS = st.decimals(
    min_value="0.01", max_value="10000", places=4, allow_nan=False, allow_infinity=False
)


def _call(**overrides: Decimal):
    args = dict(
        equity=Decimal("10000"),
        risk_percent=Decimal("0.005"),
        entry=Decimal("2000"),
        stop_loss=Decimal("1990"),
        tick_value=Decimal("1"),
        tick_size=Decimal("0.1"),
        lot_step=Decimal("0.01"),
        min_lot=Decimal("0.01"),
        max_lot=Decimal("5"),
        spread=Decimal("0.2"),
        expected_slippage=Decimal("0.1"),
        commission_per_lot=Decimal("0"),
        daily_risk_used=Decimal("0"),
    )
    args.update(overrides)
    return lot_size(**args)


def test_floors_and_loss_stays_inside_risk() -> None:
    got = _call(tick_value=Decimal("1.5"))
    assert got.status is LotStatus.OK
    assert got.lot == Decimal("0.32")
    assert got.lot * got.loss_per_lot <= got.risk_amount


def test_commission_lowers_the_lot() -> None:
    plain = _call()
    with_fee = _call(commission_per_lot=Decimal("20"))
    assert with_fee.loss_per_lot > plain.loss_per_lot
    assert with_fee.lot < plain.lot


def test_below_min_lot_is_no_trade() -> None:
    got = _call(equity=Decimal("100"), tick_value=Decimal("10"), min_lot=Decimal("0.01"))
    assert got.status is LotStatus.NO_TRADE
    assert got.lot == Decimal(0)
    assert got.reason == "BELOW_MIN_LOT"


def test_caps_at_max_lot_floored_to_step() -> None:
    got = _call(max_lot=Decimal("0.155"), tick_value=Decimal("0.1"))
    assert got.status is LotStatus.OK
    assert got.lot == Decimal("0.15")


def test_stop_equal_entry_raises() -> None:
    with pytest.raises(ValueError):
        _call(stop_loss=Decimal("2000"))


def test_rejects_float() -> None:
    with pytest.raises(TypeError):
        lot_size(
            10000.0,  # type: ignore[arg-type]
            Decimal("0.005"),
            Decimal("2000"),
            Decimal("1990"),
            Decimal("1"),
            Decimal("0.1"),
            Decimal("0.01"),
            Decimal("0.01"),
            Decimal("5"),
            Decimal("0"),
            Decimal("0"),
            Decimal("0"),
            Decimal("0"),
        )


def test_negative_spread_is_rejected() -> None:
    with pytest.raises(ValueError, match="non-negative"):
        _call(spread=Decimal("-0.5"))


def test_negative_daily_usage_is_rejected() -> None:
    with pytest.raises(ValueError, match="non-negative"):
        _call(daily_risk_used=Decimal("-0.01"))


def test_risk_above_per_trade_cap_raises() -> None:
    with pytest.raises(RiskLimitError):
        _call(risk_percent=Decimal("0.0051"))


def test_daily_cap_consumed_locks() -> None:
    got = _call(daily_risk_used=Decimal("0.01"))
    assert got.status is LotStatus.RISK_LOCK
    assert got.lot == Decimal(0)


def test_risk_above_remaining_is_no_trade() -> None:
    got = _call(daily_risk_used=Decimal("0.006"), risk_percent=Decimal("0.005"))
    assert got.status is LotStatus.NO_TRADE
    assert got.reason == "DAILY_LIMIT"


def test_risk_equal_to_remaining_is_ok() -> None:
    got = _call(daily_risk_used=Decimal("0.005"), risk_percent=Decimal("0.005"))
    assert got.status is LotStatus.OK
    assert got.lot > 0


@given(
    equity=_POS,
    distance=_POS,
    tick_value=_POS,
    tick_size=st.decimals(
        min_value="0.0001", max_value="1", places=4, allow_nan=False, allow_infinity=False
    ),
    commission=st.decimals(
        min_value="0", max_value="50", places=2, allow_nan=False, allow_infinity=False
    ),
    lot_step=st.sampled_from([Decimal("0.01"), Decimal("0.1"), Decimal("1")]),
    spread=st.decimals(
        min_value="0", max_value="2", places=2, allow_nan=False, allow_infinity=False
    ),
    slip=st.decimals(min_value="0", max_value="2", places=2, allow_nan=False, allow_infinity=False),
)
@settings(max_examples=40)
def test_never_exceeds_risk_and_never_rounds_up(
    equity: Decimal,
    distance: Decimal,
    tick_value: Decimal,
    tick_size: Decimal,
    commission: Decimal,
    lot_step: Decimal,
    spread: Decimal,
    slip: Decimal,
) -> None:
    entry = Decimal("2000")
    got = lot_size(
        equity,
        Decimal("0.005"),
        entry,
        entry - distance,
        tick_value,
        tick_size,
        lot_step,
        Decimal("0.01"),
        Decimal("100"),
        spread,
        slip,
        commission,
        Decimal("0"),
    )
    assert got.lot * got.loss_per_lot <= equity * Decimal("0.005")
    assert got.lot % lot_step == 0
    raw = got.risk_amount / got.loss_per_lot
    assert got.lot <= raw
