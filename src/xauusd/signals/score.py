"""Deterministic 0-100 signal quality score. Not a win probability."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal
from enum import StrEnum

_HUNDRED = Decimal(100)
_ONE = Decimal(1)
WIN_PROBABILITY = "NOT VALIDATED"

WEIGHTS: dict[str, Decimal] = {
    "fundamental": Decimal(20),
    "news": Decimal(15),
    "macro": Decimal(15),
    "technical": Decimal(20),
    "institutional": Decimal(10),
    "entry": Decimal(10),
    "risk": Decimal(10),
}

_BLOCK_KEYS = frozenset({"fundamental", "technical", "entry", "risk"})
_LIVE = frozenset({"LIVE", "VERIFIED"})


class ComponentStatus(StrEnum):
    LIVE = "LIVE"
    VERIFIED = "VERIFIED"
    DELAYED = "DELAYED"
    PROVISIONAL = "PROVISIONAL"
    UNAVAILABLE = "UNAVAILABLE"


class ScoreBand(StrEnum):
    NO_TRADE = "NO TRADE"
    NORMAL = "NORMAL"
    GOOD = "GOOD"
    GREAT = "GREAT"
    STRONG = "STRONG"
    SUPER_STRONG = "SUPER STRONG"
    PERFECT = "PERFECT"
    BLOCKED = "BLOCKED"


@dataclass(frozen=True, slots=True)
class ComponentScore:
    value: Decimal | None
    status: ComponentStatus
    high_opposing: bool = False

    def points(self) -> Decimal:
        if self.value is None or self.status is ComponentStatus.UNAVAILABLE:
            return Decimal(0)
        if not isinstance(self.value, Decimal):
            raise TypeError("component value must be Decimal")
        if self.value < 0 or self.value > _HUNDRED:
            raise ValueError("component value must be 0 to 100")
        return self.value


@dataclass(frozen=True, slots=True)
class QualityScore:
    raw: Decimal
    display: int
    band: ScoreBand
    blocked: bool
    win_probability: str = WIN_PROBABILITY


def _band(display: int) -> ScoreBand:
    if display < 70:
        return ScoreBand.NO_TRADE
    if display <= 74:
        return ScoreBand.NORMAL
    if display <= 79:
        return ScoreBand.GOOD
    if display <= 84:
        return ScoreBand.GREAT
    if display <= 89:
        return ScoreBand.STRONG
    if display <= 94:
        return ScoreBand.SUPER_STRONG
    return ScoreBand.PERFECT


def quality_score(
    components: dict[str, ComponentScore],
    *,
    htf_conflict: bool = False,
    blackout: bool = False,
) -> QualityScore:
    """Weighted score, half-up display, then caps. Category uses the integer."""
    if set(components) != set(WEIGHTS):
        raise ValueError("components must be the seven named scores")
    for item in components.values():
        if not isinstance(item.status, ComponentStatus):
            raise TypeError("component status must be ComponentStatus")
        if item.value is None and item.status in (
            ComponentStatus.LIVE,
            ComponentStatus.VERIFIED,
            ComponentStatus.DELAYED,
        ):
            raise ValueError("missing value cannot be LIVE, VERIFIED, or DELAYED")
        item.points()

    raw = (
        sum(
            (WEIGHTS[name] * components[name].points() for name in WEIGHTS),
            Decimal(0),
        )
        / _HUNDRED
    )
    display = int(raw.quantize(_ONE, rounding=ROUND_HALF_UP))

    gap = any(
        item.value is None or item.status is ComponentStatus.UNAVAILABLE
        for item in components.values()
    )
    if gap:
        display = min(display, 99)
    soft = any(
        item.status in (ComponentStatus.DELAYED, ComponentStatus.PROVISIONAL)
        for item in components.values()
    )
    if soft:
        display = min(display, 84)
    if htf_conflict or blackout:
        display = min(display, 69)

    points = [components[name].points() for name in WEIGHTS]
    statuses = [components[name].status for name in WEIGHTS]
    live = all(status.value in _LIVE for status in statuses)
    if display >= 95 and (
        any(point < 85 for point in points)
        or not live
        or any(item.high_opposing for item in components.values())
    ):
        display = 94
    if display >= 90 and (any(point < 75 for point in points) or not live):
        display = 89

    blocked = any(
        components[name].status is ComponentStatus.UNAVAILABLE or components[name].value is None
        for name in _BLOCK_KEYS
    )
    band = ScoreBand.BLOCKED if blocked else _band(display)
    return QualityScore(raw=raw, display=display, band=band, blocked=blocked)
