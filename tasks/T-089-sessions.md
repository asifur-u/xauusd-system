# T-089 — Session clocks and DST
## Goal
Owner-default Asia/London/New York windows with zoneinfo DST. Missing bars stay DATA UNAVAILABLE.
## FR/AC ids
§16; T-104 package 089; AC-12 related session evidence.
## Doc anchors
[T-104 089](T-104-multi-asset-plan.md#work-packages-and-dependencies) · [Board](BOARD.md) · strategy-v1 §16 if present.
## Owner | Model tier | Risk tier
signal-dev | T2 | Medium
## Depends on | Branch | Worktree
PM reconcile | `feat/T-089-session-clocks` | `C:/projects/wt-T-089-run`
## Files allowed to touch
`src/xauusd/analysis/sessions.py`, `tests/analysis/test_sessions.py`, `docs/handoffs/T-089-sessions.md`
## Acceptance criteria
- OWNER DEFAULT: Asia 00–08 UTC; London 08–17 Europe/London; New York 08–17 America/New_York.
- Overlap is London ∩ New York. Winter and aligned summer = 4h; 2026-03-08 and 2026-10-25 = 5h; 2026-03-29 and 2026-11-01 = 4h.
- Test open/close boundaries, no previous-day or future bars, empty window = DATA UNAVAILABLE. Naive timestamps raise.
- Preserve caller-supplied windows for tests. Do not invent extra sessions or trading rules.
- Start from `origin/main`. Use `C:/projects/wt-T-089` only as a draft reference. Do not copy that whole tree.
## Out of scope
Broker time (T-103), risk cut, Rule C, dashboard copy, merge/push/deploy.
## Stop-and-ask
Unknown DST date, conflicting clocks, or >400-line PR. Two failures: stop.
