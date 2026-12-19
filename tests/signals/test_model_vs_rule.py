"""Model levels vs CHOSEN C. Stage 1 stays NO TRADE. No order."""

from decimal import Decimal

from xauusd.signals.chosen import Chosen
from xauusd.signals.model_vs_rule import (
    DISAGREES_WITH_RULE,
    NO_TRADE,
    LivePlan,
    ModelLevels,
    compare,
    live_plan,
)


def _rule() -> Chosen:
    return Chosen(
        decision="SETUP",
        direction="UP",
        entry_low=Decimal("2338"),
        entry_high=Decimal("2362"),
        stop=Decimal("2296.50"),
        tp1=Decimal("2457"),
        tp2=Decimal("2410"),
        invalidation=Decimal("2321.4"),
        expiry=None,
    )


def _model(**overrides: Decimal | None) -> ModelLevels:
    args: dict[str, Decimal | None] = {
        "entry": None,
        "stop": Decimal("2296.50"),
        "tp1": Decimal("2457"),
        "tp2": Decimal("2410"),
    }
    args.update(overrides)
    return ModelLevels(**args)


def test_matching_stated_levels_have_no_flag() -> None:
    assert compare(_rule(), _model()) is None
    assert compare(_rule(), _model(entry=Decimal("2350"))) is None


def test_different_stop_disagrees() -> None:
    assert compare(_rule(), _model(stop=Decimal("2290"))) == DISAGREES_WITH_RULE


def test_live_plan_keeps_code_levels_and_no_trade() -> None:
    model = _model(stop=Decimal("1"), tp1=Decimal("2"), tp2=Decimal("3"), entry=Decimal("4"))
    plan = live_plan(_rule(), model)
    rule = _rule()
    assert plan.decision == NO_TRADE
    assert plan.entry_low == rule.entry_low
    assert plan.entry_high == rule.entry_high
    assert plan.stop == rule.stop
    assert plan.tp1 == rule.tp1
    assert plan.tp2 == rule.tp2
    assert plan.flag == DISAGREES_WITH_RULE
    assert plan != LivePlan(
        decision="BUY",
        entry_low=model.entry,
        entry_high=model.entry,
        stop=model.stop,
        tp1=model.tp1,
        tp2=model.tp2,
        flag=None,
    )


def test_stage_one_is_never_buy_or_sell() -> None:
    plan = live_plan(_rule(), _model())
    assert plan.decision == NO_TRADE
    assert "BUY" not in repr(plan.decision)
    assert "SELL" not in repr(plan.decision)
