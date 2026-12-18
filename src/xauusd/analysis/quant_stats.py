"""Sample return stats. Not annualized. AI guess stays a separate field."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from decimal import Decimal

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
METHOD = "SAMPLE_STDEV_SIMPLE_RETURN"


@dataclass(frozen=True, slots=True)
class QuantStats:
    status: str
    model_version: str
    method: str
    sample_stdev: Decimal | str
    mean_return: Decimal | str
    observations: int
    ai_guess: str


def quant_stats(closes: Sequence[Decimal] | None, *, model_version: str) -> QuantStats:
    """Needs three positive closes. Blank version is DATA UNAVAILABLE. No AI number."""
    version = model_version.strip()
    if closes is None or not version or len(closes) < 3:
        return _blank(version)
    if any(price <= 0 for price in closes):
        return _blank(version)
    returns: list[Decimal] = []
    for prev, nxt in zip(closes, closes[1:], strict=False):
        returns.append((nxt - prev) / prev)
    if len(returns) < 2:
        return _blank(version)
    mean = sum(returns, Decimal(0)) / Decimal(len(returns))
    var = sum((item - mean) ** 2 for item in returns) / Decimal(len(returns) - 1)
    return QuantStats(
        status="OK",
        model_version=version,
        method=METHOD,
        sample_stdev=var.sqrt(),
        mean_return=mean,
        observations=len(returns),
        ai_guess=DATA_UNAVAILABLE,
    )


def _blank(version: str) -> QuantStats:
    return QuantStats(
        DATA_UNAVAILABLE,
        version or DATA_UNAVAILABLE,
        METHOD,
        DATA_UNAVAILABLE,
        DATA_UNAVAILABLE,
        0,
        DATA_UNAVAILABLE,
    )
