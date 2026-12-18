"""Control Room slots and Plan board. Missing files are DATA UNAVAILABLE. No order."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

from xauusd.ai.cost_guard import daily_cap_usd  # type: ignore[import-untyped]
from xauusd.validation.category_stats import category_stats  # type: ignore[import-untyped]

from .feed_health import feed_health

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
NO_TRADE = "NO TRADE"
_PLAN = Path("dashboard/plan.json")
_STATUSES = frozenset({"review", "assigned", "blocked", "skipped"})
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


@dataclass(frozen=True, slots=True)
class PlanRow:
    id: str
    title: str
    status: str


@dataclass(frozen=True, slots=True)
class PlanBoard:
    status: str
    decision: str
    rows: tuple[PlanRow, ...]


def load_plan(path: Path = _PLAN) -> PlanBoard:
    """Read dashboard/plan.json. Missing or bad file is DATA UNAVAILABLE. Never done."""
    if not path.is_file():
        return PlanBoard(DATA_UNAVAILABLE, NO_TRADE, ())
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return PlanBoard(DATA_UNAVAILABLE, NO_TRADE, ())
    if not isinstance(raw, dict):
        return PlanBoard(DATA_UNAVAILABLE, NO_TRADE, ())
    rows_raw = raw.get("rows")
    if not isinstance(rows_raw, list):
        return PlanBoard(DATA_UNAVAILABLE, NO_TRADE, ())
    rows: list[PlanRow] = []
    for item in rows_raw:
        if not isinstance(item, dict):
            return PlanBoard(DATA_UNAVAILABLE, NO_TRADE, ())
        ident = item.get("id")
        title = item.get("title")
        status = item.get("status")
        if not isinstance(ident, str) or not isinstance(title, str) or status not in _STATUSES:
            return PlanBoard(DATA_UNAVAILABLE, NO_TRADE, ())
        rows.append(PlanRow(id=ident, title=title, status=status))
    decision = raw.get("decision")
    if decision != NO_TRADE:
        decision = NO_TRADE
    return PlanBoard(status="OK", decision=decision, rows=tuple(rows))


def proof_lines() -> tuple[str, ...]:
    """Sprint 7 proof page. No stored run, so every figure stays empty. No order."""
    health = feed_health(None)
    lines = [f"{name}: {status}" for name, status in health.rows]
    lines.append(f"Live feeds: {health.live_count} of {len(health.rows)}")
    lines.extend(f"{item.category}: {item.status}" for item in category_stats(None))
    cap = daily_cap_usd()
    cap_text = DATA_UNAVAILABLE if cap is None else format(cap, "f")
    lines.append(f"AI daily cap: {cap_text}")
    lines.append("Backtest result: DATA UNAVAILABLE")
    lines.append("Historical win probability: NOT VALIDATED")
    lines.append(NO_TRADE)
    return tuple(lines)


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
