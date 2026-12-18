"""Compare model levels to CHOSEN C. Model numbers stay opinion."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal

from xauusd.signals.chosen import Chosen  # type: ignore[import-untyped]

DISAGREES_WITH_RULE = "DISAGREES WITH RULE"
NO_TRADE = "NO TRADE"


@dataclass(frozen=True, slots=True)
class ModelLevels:
    entry: Decimal | None
    stop: Decimal | None
    tp1: Decimal | None
    tp2: Decimal | None


@dataclass(frozen=True, slots=True)
class LivePlan:
    decision: str
    entry_low: Decimal | None
    entry_high: Decimal | None
    stop: Decimal | None
    tp1: Decimal | None
    tp2: Decimal | None
    flag: str | None


def compare(rule: Chosen, model: ModelLevels) -> str | None:
    """Match: no flag. Any stated model level that differs: DISAGREES WITH RULE."""
    if model.entry is not None and not _in_entry_band(rule, model.entry):
        return DISAGREES_WITH_RULE
    pairs = ((model.stop, rule.stop), (model.tp1, rule.tp1), (model.tp2, rule.tp2))
    for offered, coded in pairs:
        if offered is None:
            continue
        if coded is None or offered != coded:
            return DISAGREES_WITH_RULE
    return None


def live_plan(rule: Chosen, model: ModelLevels) -> LivePlan:
    """Stage 1 live decision stays NO TRADE. Levels stay on the code path."""
    return LivePlan(
        decision=NO_TRADE,
        entry_low=rule.entry_low,
        entry_high=rule.entry_high,
        stop=rule.stop,
        tp1=rule.tp1,
        tp2=rule.tp2,
        flag=compare(rule, model),
    )


def _in_entry_band(rule: Chosen, offered: Decimal) -> bool:
    low = rule.entry_low
    high = rule.entry_high
    if not isinstance(low, Decimal) or not isinstance(high, Decimal):
        return False
    return bool(low <= offered <= high)
