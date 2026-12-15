"""T-016 gates. Missing ATR multiples do not become a stop distance."""

from dataclasses import replace
from decimal import Decimal

from xauusd.signals.checks import CHECK_NAMES, CheckStatus, GateInput, evaluate

_D = Decimal


def _open() -> GateInput:
    return GateInput(
        fundamental_aligned=True,
        fundamental_evidence=3,
        macro_opposed=False,
        higher_timeframe_opposed=False,
        entry_confirmed=True,
        feeds_live_or_verified=True,
        news_clear=True,
        spread_ok=True,
        stop_distance=_D("4"),
        atr=_D("2"),
        atr_min_multiple=_D("1"),
        atr_max_multiple=_D("3"),
        position_within_limits=True,
        reward_risk=_D("2.0"),
        score_display=78,
        score_blocked=False,
    )


def test_eleven_names_and_all_pass() -> None:
    assert len(CHECK_NAMES) == 11
    assert evaluate(_open()) == tuple(CheckStatus.PASS for _ in CHECK_NAMES)


def test_missing_atr_multiple_is_data_unavailable() -> None:
    checks = evaluate(replace(_open(), atr_min_multiple=None, atr_max_multiple=None))
    assert checks[CHECK_NAMES.index("stop_loss")] is CheckStatus.DATA_UNAVAILABLE


def test_score_below_70_fails_quality() -> None:
    checks = evaluate(replace(_open(), score_display=69))
    assert checks[CHECK_NAMES.index("signal_quality")] is CheckStatus.FAIL


def test_reward_below_two_fails() -> None:
    checks = evaluate(replace(_open(), reward_risk=Decimal("1.9")))
    assert checks[CHECK_NAMES.index("risk_reward")] is CheckStatus.FAIL


def test_entry_not_confirmed_is_pending() -> None:
    checks = evaluate(replace(_open(), entry_confirmed=False))
    assert checks[CHECK_NAMES.index("entry_confirmation")] is CheckStatus.PENDING
