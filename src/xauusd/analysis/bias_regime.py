"""Bias and regime labels. One print does not move bias. No gold promise."""

from __future__ import annotations

from dataclasses import dataclass

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
BIASES = frozenset({"STRONG BULLISH", "BULLISH", "NEUTRAL", "BEARISH", "STRONG BEARISH"})
INFLATION = frozenset({"HIGH", "LOW"})
GROWTH = frozenset({"STRONG", "WEAK"})
POLICY = frozenset({"TIGHT", "EASING"})
CYCLE = frozenset({"EXPANSION", "SLOWDOWN", "RECESSION RISK"})


@dataclass(frozen=True, slots=True)
class BiasBoard:
    status: str
    bias: str
    changed: bool


@dataclass(frozen=True, slots=True)
class RegimeBoard:
    status: str
    inflation: str
    growth: str
    policy: str
    cycle: str
    gold_history: str


def fundamental_bias(*, prior: str | None, proposed: str | None, prints: int) -> BiasBoard:
    """Fewer than two prints keeps the prior bias. No prior and one print is unavailable."""
    if prints < 0:
        raise ValueError("prints must be >= 0")
    if prior is not None and prior not in BIASES:
        return BiasBoard(DATA_UNAVAILABLE, DATA_UNAVAILABLE, False)
    if prints < 2:
        if prior is None:
            return BiasBoard(DATA_UNAVAILABLE, DATA_UNAVAILABLE, False)
        return BiasBoard("OK", prior, False)
    if proposed is None or proposed not in BIASES:
        return BiasBoard(DATA_UNAVAILABLE, DATA_UNAVAILABLE, False)
    return BiasBoard("OK", proposed, proposed != prior)


def macro_regime(
    *,
    inflation: str | None,
    growth: str | None,
    policy: str | None,
    cycle: str | None = None,
) -> RegimeBoard:
    """Tags only. Gold's past behaviour is never a future result."""
    if inflation not in INFLATION or growth not in GROWTH or policy not in POLICY:
        return _regime_blank()
    if cycle is not None and cycle not in CYCLE:
        return _regime_blank()
    if inflation is None or growth is None or policy is None:
        return _regime_blank()
    return RegimeBoard(
        status="OK",
        inflation=inflation,
        growth=growth,
        policy=policy,
        cycle=cycle if cycle is not None else DATA_UNAVAILABLE,
        gold_history=DATA_UNAVAILABLE,
    )


def _regime_blank() -> RegimeBoard:
    return RegimeBoard(
        DATA_UNAVAILABLE,
        DATA_UNAVAILABLE,
        DATA_UNAVAILABLE,
        DATA_UNAVAILABLE,
        DATA_UNAVAILABLE,
        DATA_UNAVAILABLE,
    )
