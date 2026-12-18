# T-079 Twelve-week paper plan
## Goal
Paper plan after Stage 2: 12 weeks, took/skipped recorded by the owner. Win probability stays NOT VALIDATED until that sample is in.
## FR/AC ids
AC-21; PLAN-FULL Gate Paper
## Doc anchors
tasks/PLAN-FULL.md Gate Paper; docs/strategy-v1.md#5-backtest-gate
## Owner | Model tier | Risk tier
planner | T1 | High
## Depends on | Branch
T-066, T-064 | feat/T-079-paper-12w
## Files allowed to touch
docs/paper-plan.md, tasks/BOARD.md
## Acceptance criteria
- BLOCKED until Stage 2 (CHOSEN backtest PASSED for the asset). SMOKE TEST is not paper.
- No order. Human gate. Do not merge. Do not start a real-money switch.
## Out of scope
Gate 5 size, broker, filling CHOSEN
## Stop-and-ask triggers
Backtest not PASSED, or owner wants paper before Stage 2.
