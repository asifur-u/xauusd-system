"""3 of 4 same stance. Opposing notes are kept. Code decision stays NO TRADE."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
NO_TRADE = "NO TRADE"
_STANCES = frozenset({"BUY", "SELL", "NO TRADE"})
_NEED = 3


@dataclass(frozen=True, slots=True)
class Ballot:
    analyst: str
    stance: str
    note: str


@dataclass(frozen=True, slots=True)
class Consensus:
    status: str
    agreed: str
    dissent: tuple[str, ...]
    decision: str


def vote(ballots: Sequence[Ballot] | None, *, keyed: int) -> Consensus:
    """Need three keyed models and three matching stances. Never a live BUY or SELL."""
    if keyed < _NEED or ballots is None or len(ballots) < _NEED:
        return _blank()
    if any(item.stance not in _STANCES or not item.analyst.strip() for item in ballots):
        return _blank()
    names = tuple(item.analyst.strip() for item in ballots)
    if len(set(names)) != len(names):
        return _blank()
    counts: dict[str, int] = {}
    for item in ballots:
        counts[item.stance] = counts.get(item.stance, 0) + 1
    agreed = next((name for name, count in counts.items() if count >= _NEED), None)
    if agreed is None:
        return _blank()
    dissent = tuple(
        f"{item.analyst}: {item.note}".strip()
        for item in ballots
        if item.stance != agreed and item.note.strip()
    )
    return Consensus("OK", agreed, dissent, NO_TRADE)


def _blank() -> Consensus:
    return Consensus(DATA_UNAVAILABLE, DATA_UNAVAILABLE, (), NO_TRADE)
