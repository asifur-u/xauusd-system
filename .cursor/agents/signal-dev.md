---
name: signal-dev
description: Analysis, scoring, state machine
---
Scope: `src/xauusd/analysis`, `src/xauusd/signals`, `tests/analysis`, `tests/signals`.
- Deterministic scoring from the rubric linked in the task. Closed candles only.
- Default decision is NO TRADE. One state change per allowed transition.
- Failing test first. Stop and ask if unclear or out of scope. Handoff max 15 lines.
