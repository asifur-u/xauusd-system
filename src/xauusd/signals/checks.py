"""Eleven critical checks and one signal transition at a time.

A gap is DATA UNAVAILABLE, never a filled number. Default result is not green.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from enum import StrEnum

_MIN_EVIDENCE = 3
_MIN_SCORE = 70
_DEFAULT_RR = Decimal("2.0")


class CheckStatus(StrEnum):
    PASS = "PASS"  # noqa: S105  # nosec B105
    FAIL = "FAIL"
    PENDING = "PENDING"
    DATA_UNAVAILABLE = "DATA UNAVAILABLE"


CHECK_NAMES: tuple[str, ...] = (
    "fundamental",
    "macro",
    "higher_timeframe",
    "entry_confirmation",
    "market_data",
    "news_risk",
    "spread",
    "stop_loss",
    "position_size",
    "risk_reward",
    "signal_quality",
)


@dataclass(frozen=True, slots=True)
class GateInput:
    fundamental_aligned: bool | None
    fundamental_evidence: int | None
    macro_opposed: bool | None
    higher_timeframe_opposed: bool | None
    entry_confirmed: bool | None
    feeds_live_or_verified: bool | None
    news_clear: bool | None
    spread_ok: bool | None
    stop_distance: Decimal | None
    atr: Decimal | None
    atr_min_multiple: Decimal | None
    atr_max_multiple: Decimal | None
    position_within_limits: bool | None
    reward_risk: Decimal | None
    score_display: int | None
    score_blocked: bool | None
    min_reward_risk: Decimal = _DEFAULT_RR


def _flag(ok: bool | None) -> CheckStatus:
    if ok is None:
        return CheckStatus.DATA_UNAVAILABLE
    if ok:
        return CheckStatus.PASS
    return CheckStatus.FAIL


def _decimal(value: Decimal | None, name: str) -> Decimal | None:
    if value is None:
        return None
    if not isinstance(value, Decimal):
        raise TypeError(f"{name} must be Decimal")
    return value


def atr_multiples(min_text: str | None, max_text: str | None) -> tuple[Decimal, Decimal] | None:
    """Config strings. Blank stays unset. Numbers are proposed, not validated."""
    if min_text is None or max_text is None or min_text == "" or max_text == "":
        return None
    low = Decimal(min_text)
    high = Decimal(max_text)
    if low <= 0 or high <= 0 or low > high:
        raise ValueError("atr multiples must be positive and ordered")
    return low, high


def stop_loss_check(gate: GateInput) -> CheckStatus:
    distance = _decimal(gate.stop_distance, "stop_distance")
    atr = _decimal(gate.atr, "atr")
    low = _decimal(gate.atr_min_multiple, "atr_min_multiple")
    high = _decimal(gate.atr_max_multiple, "atr_max_multiple")
    if distance is None or atr is None or low is None or high is None or atr <= 0:
        return CheckStatus.DATA_UNAVAILABLE
    if low > high:
        raise ValueError("atr minimum cannot exceed atr maximum")
    if distance <= 0:
        return CheckStatus.FAIL
    multiple = distance / atr
    if low <= multiple <= high:
        return CheckStatus.PASS
    return CheckStatus.FAIL


def _quality(gate: GateInput) -> CheckStatus:
    if gate.score_display is None or gate.score_blocked is None:
        return CheckStatus.DATA_UNAVAILABLE
    if gate.score_blocked or gate.score_display < _MIN_SCORE:
        return CheckStatus.FAIL
    return CheckStatus.PASS


def _reward(gate: GateInput) -> CheckStatus:
    reward = _decimal(gate.reward_risk, "reward_risk")
    minimum = _decimal(gate.min_reward_risk, "min_reward_risk")
    if reward is None or minimum is None:
        return CheckStatus.DATA_UNAVAILABLE
    if reward >= minimum:
        return CheckStatus.PASS
    return CheckStatus.FAIL


def _fundamental(gate: GateInput) -> CheckStatus:
    if gate.fundamental_aligned is None or gate.fundamental_evidence is None:
        return CheckStatus.DATA_UNAVAILABLE
    if gate.fundamental_aligned and gate.fundamental_evidence >= _MIN_EVIDENCE:
        return CheckStatus.PASS
    return CheckStatus.FAIL


def _entry(gate: GateInput) -> CheckStatus:
    if gate.entry_confirmed is None:
        return CheckStatus.DATA_UNAVAILABLE
    if gate.entry_confirmed:
        return CheckStatus.PASS
    return CheckStatus.PENDING


def evaluate(gate: GateInput) -> tuple[CheckStatus, ...]:
    opposed_macro = None if gate.macro_opposed is None else not gate.macro_opposed
    opposed_htf = (
        None if gate.higher_timeframe_opposed is None else not gate.higher_timeframe_opposed
    )
    checks = (
        _fundamental(gate),
        _flag(opposed_macro),
        _flag(opposed_htf),
        _entry(gate),
        _flag(gate.feeds_live_or_verified),
        _flag(gate.news_clear),
        _flag(gate.spread_ok),
        stop_loss_check(gate),
        _flag(gate.position_within_limits),
        _reward(gate),
        _quality(gate),
    )
    if len(checks) != len(CHECK_NAMES):
        raise RuntimeError("check count drifted")
    return checks


class SignalState(StrEnum):
    NEW = "NEW"
    WAITING = "WAITING"
    ACTIVE = "ACTIVE"
    COMPLETED = "COMPLETED"
    EXPIRED = "EXPIRED"
    CANCELLED = "CANCELLED"
    BLOCKED = "BLOCKED"


_EDGES = frozenset(
    {
        (SignalState.NEW, SignalState.WAITING),
        (SignalState.NEW, SignalState.ACTIVE),
        (SignalState.NEW, SignalState.BLOCKED),
        (SignalState.WAITING, SignalState.ACTIVE),
        (SignalState.WAITING, SignalState.BLOCKED),
        (SignalState.WAITING, SignalState.CANCELLED),
        (SignalState.ACTIVE, SignalState.COMPLETED),
        (SignalState.ACTIVE, SignalState.EXPIRED),
        (SignalState.ACTIVE, SignalState.CANCELLED),
        (SignalState.BLOCKED, SignalState.NEW),
    }
)


def step(current: SignalState, target: SignalState) -> SignalState:
    if (current, target) not in _EDGES:
        raise ValueError(f"{current.value} cannot move to {target.value}")
    return target


def validation_target(checks: tuple[CheckStatus, ...]) -> SignalState:
    if len(checks) != 11:
        raise ValueError("eleven checks are required")
    bad = {CheckStatus.FAIL, CheckStatus.DATA_UNAVAILABLE}
    if any(item in bad for item in checks):
        return SignalState.BLOCKED
    if any(item is CheckStatus.PENDING for item in checks):
        return SignalState.WAITING
    if all(item is CheckStatus.PASS for item in checks):
        return SignalState.ACTIVE
    raise ValueError("check status is not recognised")


def apply(current: SignalState, checks: tuple[CheckStatus, ...]) -> SignalState:
    if current in {SignalState.COMPLETED, SignalState.EXPIRED, SignalState.CANCELLED}:
        raise ValueError(f"{current.value} is terminal")
    if current is SignalState.BLOCKED:
        raise ValueError("step BLOCKED to NEW before a new validation")
    target = validation_target(checks)
    if current is SignalState.ACTIVE and target is not SignalState.ACTIVE:
        return step(current, SignalState.CANCELLED)
    if target is current:
        return current
    return step(current, target)
