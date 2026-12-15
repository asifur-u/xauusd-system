"""T-016 state machine. One edge at a time. Green only when all eleven pass."""

from dataclasses import replace

import pytest

from tests.signals.test_checks import _open
from xauusd.signals.checks import SignalState, apply, evaluate, step


def test_all_pass_from_new_is_active() -> None:
    assert apply(SignalState.NEW, evaluate(_open())) is SignalState.ACTIVE


def test_missing_confirmation_waits() -> None:
    checks = evaluate(replace(_open(), entry_confirmed=False))
    assert apply(SignalState.NEW, checks) is SignalState.WAITING


def test_data_gap_blocks() -> None:
    checks = evaluate(replace(_open(), feeds_live_or_verified=None))
    assert apply(SignalState.NEW, checks) is SignalState.BLOCKED


def test_active_failure_cancels() -> None:
    checks = evaluate(replace(_open(), score_display=69))
    assert apply(SignalState.ACTIVE, checks) is SignalState.CANCELLED


def test_active_can_complete_or_expire() -> None:
    assert step(SignalState.ACTIVE, SignalState.COMPLETED) is SignalState.COMPLETED
    assert step(SignalState.ACTIVE, SignalState.EXPIRED) is SignalState.EXPIRED


def test_blocked_opens_a_new_cycle() -> None:
    assert step(SignalState.BLOCKED, SignalState.NEW) is SignalState.NEW


def test_terminal_and_skip_raise() -> None:
    with pytest.raises(ValueError):
        step(SignalState.COMPLETED, SignalState.ACTIVE)
    with pytest.raises(ValueError):
        step(SignalState.NEW, SignalState.EXPIRED)
    with pytest.raises(ValueError):
        apply(SignalState.CANCELLED, evaluate(_open()))
