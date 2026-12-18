"""Control Room slots. Missing reports are DATA UNAVAILABLE. No order."""

from __future__ import annotations

from dataclasses import dataclass

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
NO_TRADE = "NO TRADE"
ANALYST_CARDS = (
    "ChatGPT",
    "Gemini",
    "Claude",
    "DeepSeek",
    "Code",
)


@dataclass(frozen=True, slots=True)
class ControlRoom:
    decision: str
    why: tuple[str, ...]
    reports: dict[str, str]
    chief: str
    mismatch_log: tuple[str, ...]
    integrity: str


def control_room() -> ControlRoom:
    """Stage 1 Control Room. Stance is opinion. Decision stays NO TRADE."""
    return ControlRoom(
        decision=NO_TRADE,
        why=(
            "Code keeps score, lot, and levels.",
            "Analyst stance is opinion only.",
            "Chief may veto or downgrade, never create or upgrade.",
            "BUY/SELL waits for that asset's backtest PASSED.",
        ),
        reports={name: DATA_UNAVAILABLE for name in ANALYST_CARDS},
        chief=DATA_UNAVAILABLE,
        mismatch_log=(),
        integrity=(
            "No keys on this page. Hash then reveal together. "
            "EXTERNAL UNVERIFIED cannot change score or gate."
        ),
    )
