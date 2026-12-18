"""Owner /took and /skipped. Separate from the signal book. No order."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
TOOK = "TOOK"
SKIPPED = "SKIPPED"
_COMMANDS = {"/took": TOOK, "/skipped": SKIPPED}


@dataclass(frozen=True, slots=True)
class JournalMark:
    signal_id: str
    action: str
    chat_id: int
    known_at: datetime


def record_mark(
    text: str,
    *,
    signal_id: str,
    chat_id: int,
    whitelist: frozenset[int],
    now: datetime,
) -> JournalMark | str:
    """Whitelist only. Unknown chat or a blank signal stores nothing."""
    if now.utcoffset() != timedelta(0):
        raise ValueError("now must be timezone-aware UTC")
    action = _COMMANDS.get(text.strip().lower())
    if action is None or not signal_id.strip() or chat_id not in whitelist:
        return DATA_UNAVAILABLE
    return JournalMark(signal_id.strip(), action, chat_id, now)


def owner_status(log: tuple[JournalMark, ...], signal_id: str) -> str:
    """Last owner mark. The signal book is not read here."""
    marks = [item.action for item in log if item.signal_id == signal_id]
    if not marks:
        return DATA_UNAVAILABLE
    return marks[-1]


def signal_book() -> str:
    """AI outcome stays out of this journal."""
    return DATA_UNAVAILABLE
