"""Per-category sample. Under 100 is INSUFFICIENT. Not a win probability."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from decimal import Decimal

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
INSUFFICIENT = "INSUFFICIENT"
NOT_VALIDATED = "NOT VALIDATED"
CATEGORIES = ("NORMAL", "GOOD", "GREAT", "STRONG", "SUPER STRONG", "PERFECT")
_MIN = 100


@dataclass(frozen=True, slots=True)
class ClosedSignal:
    category: str
    result_r: Decimal


@dataclass(frozen=True, slots=True)
class CategoryStat:
    category: str
    status: str
    sample_size: int
    win_rate: Decimal | str
    historical_win_probability: str


def category_stats(rows: Sequence[ClosedSignal] | None) -> tuple[CategoryStat, ...]:
    """Each band needs 100 closes. A short band hides the rate."""
    if rows is None or any(item.category not in CATEGORIES for item in rows):
        return tuple(_row(name, 0, DATA_UNAVAILABLE) for name in CATEGORIES)
    out: list[CategoryStat] = []
    for name in CATEGORIES:
        sample = [item.result_r for item in rows if item.category == name]
        if len(sample) < _MIN:
            out.append(_row(name, len(sample), INSUFFICIENT))
            continue
        wins = sum(1 for item in sample if item > 0)
        out.append(
            CategoryStat(
                name,
                "OK",
                len(sample),
                Decimal(wins) / Decimal(len(sample)),
                NOT_VALIDATED,
            )
        )
    return tuple(out)


def _row(name: str, size: int, status: str) -> CategoryStat:
    return CategoryStat(name, status, size, DATA_UNAVAILABLE, NOT_VALIDATED)
