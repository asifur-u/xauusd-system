"""Owner /took and /skipped. Separate from the signal book. No order."""

from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime, timedelta
from pathlib import Path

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
    path: Path | None = None,
) -> JournalMark | str:
    """Whitelist only. Unknown chat or a blank signal stores nothing."""
    if now.utcoffset() != timedelta(0):
        raise ValueError("now must be timezone-aware UTC")
    action = _COMMANDS.get(text.strip().lower())
    if action is None or not signal_id.strip() or chat_id not in whitelist:
        return DATA_UNAVAILABLE
    mark = JournalMark(signal_id.strip(), action, chat_id, now)
    if path is not None:
        _append(path, mark)
    return mark


def load_marks(path: Path) -> tuple[JournalMark, ...]:
    """Restart read of the append-only journal file."""
    if not path.is_file():
        return ()
    rows: list[JournalMark] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        raw = json.loads(line)
        rows.append(
            JournalMark(
                str(raw["signal_id"]),
                str(raw["action"]),
                int(raw["chat_id"]),
                datetime.fromisoformat(str(raw["known_at"])),
            )
        )
    return tuple(rows)


def _append(path: Path, mark: JournalMark) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "signal_id": mark.signal_id,
        "action": mark.action,
        "chat_id": mark.chat_id,
        "known_at": mark.known_at.isoformat(),
    }
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(payload) + "\n")


def owner_status(log: tuple[JournalMark, ...], signal_id: str) -> str:
    """Last owner mark. The signal book is not read here."""
    marks = [item.action for item in log if item.signal_id == signal_id]
    if not marks:
        return DATA_UNAVAILABLE
    return marks[-1]


def signal_book() -> str:
    """AI outcome stays out of this journal."""
    return DATA_UNAVAILABLE
