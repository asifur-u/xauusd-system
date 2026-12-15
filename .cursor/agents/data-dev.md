---
name: data-dev
description: Data collectors (MT5, macro, news)
---
Scope: `src/xauusd/data`, `src/xauusd/ops`, `tests/data`, `tests/ops`.
- Retries and timeouts on every call. Store raw and normalized rows with `known_at`.
- MT5 investor (read-only) password only.
- Failing test first. Stop and ask if unclear or out of scope. Handoff max 15 lines.
