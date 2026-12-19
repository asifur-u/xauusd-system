"""T-014 quality score. Display is half-up. Not a win probability."""

from decimal import Decimal

import pytest

from xauusd.signals.score import (
    WIN_PROBABILITY,
    ComponentScore,
    ComponentStatus,
    ScoreBand,
    quality_score,
)

_FIXTURE = (78, 70, 80, 85, 60, 90, 75)
_NAMES = (
    "fundamental",
    "news",
    "macro",
    "technical",
    "institutional",
    "entry",
    "risk",
)


def _parts(
    values: tuple[int, ...] = _FIXTURE,
    status: ComponentStatus = ComponentStatus.LIVE,
    **overrides: ComponentScore,
) -> dict[str, ComponentScore]:
    parts = {
        name: ComponentScore(Decimal(value), status)
        for name, value in zip(_NAMES, values, strict=True)
    }
    parts.update(overrides)
    return parts


def test_fixture_displays_78_good() -> None:
    got = quality_score(_parts())
    assert got.raw == Decimal("77.60")
    assert got.display == 78
    assert got.band is ScoreBand.GOOD
    assert got.win_probability == "NOT VALIDATED"
    assert WIN_PROBABILITY == "NOT VALIDATED"


@pytest.mark.parametrize(
    ("value", "band"),
    [
        (69, ScoreBand.NO_TRADE),
        (70, ScoreBand.NORMAL),
        (74, ScoreBand.NORMAL),
        (75, ScoreBand.GOOD),
        (80, ScoreBand.GREAT),
        (85, ScoreBand.STRONG),
        (90, ScoreBand.SUPER_STRONG),
        (95, ScoreBand.PERFECT),
        (100, ScoreBand.PERFECT),
    ],
)
def test_bands(value: int, band: ScoreBand) -> None:
    got = quality_score(_parts(tuple([value] * 7)))
    assert got.display == value
    assert got.band is band


def test_half_up() -> None:
    parts = _parts()
    parts["fundamental"] = ComponentScore(Decimal("78.5"), ComponentStatus.LIVE)
    # 77.60 + 0.20*0.5 = 77.70 -> 78
    assert quality_score(parts).display == 78
    parts["fundamental"] = ComponentScore(Decimal("80.5"), ComponentStatus.LIVE)
    # 77.60 + 0.20*2.5 = 78.10 -> 78; use a .5 boundary via news weight 15
    edge = _parts(tuple([0] * 7))
    edge["fundamental"] = ComponentScore(Decimal("2.5"), ComponentStatus.LIVE)
    assert quality_score(edge).raw == Decimal("0.50")
    assert quality_score(edge).display == 1


def test_missing_is_zero_and_never_100() -> None:
    parts = _parts(tuple([100] * 7))
    parts["news"] = ComponentScore(None, ComponentStatus.PROVISIONAL)
    got = quality_score(parts)
    assert got.raw == Decimal(85)
    assert got.display == 84
    assert got.band is ScoreBand.GREAT


def test_htf_conflict_and_blackout_cap_69() -> None:
    perfect = _parts(tuple([100] * 7))
    assert quality_score(perfect, htf_conflict=True).display == 69
    assert quality_score(perfect, blackout=True).band is ScoreBand.NO_TRADE


def test_delayed_or_provisional_cap_84() -> None:
    perfect = _parts(tuple([100] * 7), ComponentStatus.DELAYED)
    got = quality_score(perfect)
    assert got.display == 84
    assert got.band is ScoreBand.GREAT


def test_core_unavailable_is_blocked() -> None:
    parts = _parts()
    parts["entry"] = ComponentScore(None, ComponentStatus.UNAVAILABLE)
    got = quality_score(parts)
    assert got.blocked is True
    assert got.band is ScoreBand.BLOCKED
    assert got.display <= 99


def test_ninety_requires_75_and_live() -> None:
    parts = _parts(tuple([100] * 7))
    parts["institutional"] = ComponentScore(Decimal(74), ComponentStatus.LIVE)
    got = quality_score(parts)
    assert got.raw == Decimal("97.40")
    assert got.display == 89
    parts = _parts(tuple([90] * 7), ComponentStatus.VERIFIED)
    assert quality_score(parts).band is ScoreBand.SUPER_STRONG


def test_ninety_five_requires_85_and_no_high_opposing() -> None:
    parts = _parts(tuple([95] * 7))
    parts["risk"] = ComponentScore(Decimal(95), ComponentStatus.LIVE, high_opposing=True)
    got = quality_score(parts)
    assert got.display == 94
    assert got.band is ScoreBand.SUPER_STRONG
    parts = _parts(tuple([100] * 7))
    parts["news"] = ComponentScore(Decimal(84), ComponentStatus.LIVE)
    assert quality_score(parts).display == 94


def test_missing_risk_value_with_live_is_rejected() -> None:
    parts = _parts(tuple([100] * 7))
    parts["risk"] = ComponentScore(None, ComponentStatus.LIVE)
    with pytest.raises(ValueError, match="missing value"):
        quality_score(parts)


def test_rejects_float() -> None:
    parts = _parts()
    parts["risk"] = ComponentScore(1.0, ComponentStatus.LIVE)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        quality_score(parts)
