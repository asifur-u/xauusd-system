"""Vote weekly, daily, and H4 bias labels. Mix or a gap is NO TRADE."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
NOT_VALIDATED = "NOT VALIDATED"


class BiasDirection(StrEnum):
    BUY = "BUY"
    SELL = "SELL"
    NO_TRADE = "NO TRADE"


class VoteStatus(StrEnum):
    OK = "OK"
    DATA_UNAVAILABLE = DATA_UNAVAILABLE


@dataclass(frozen=True, slots=True)
class HtfVote:
    direction: BiasDirection
    status: VoteStatus


def vote(*, weekly: str | None, daily: str | None, h4: str | None) -> HtfVote:
    """Return the shared side only when all three labels agree."""
    labels = (weekly, daily, h4)
    if any(item is None or item == "" or item == DATA_UNAVAILABLE for item in labels):
        return HtfVote(BiasDirection.NO_TRADE, VoteStatus.DATA_UNAVAILABLE)
    if all(item == BiasDirection.BUY for item in labels):
        return HtfVote(BiasDirection.BUY, VoteStatus.OK)
    if all(item == BiasDirection.SELL for item in labels):
        return HtfVote(BiasDirection.SELL, VoteStatus.OK)
    return HtfVote(BiasDirection.NO_TRADE, VoteStatus.OK)
