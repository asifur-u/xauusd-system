# T-096 — Losing-streak risk cut
## Goal
After 3 closed TOOK losses, halve risk_percent, then size. Do not cut an already-rounded lot.
## FR/AC ids
Sprint4; T-104 package 096; ADR-0002; RN-STREAK.
## Doc anchors
[T-104 096](T-104-multi-asset-plan.md#work-packages-and-dependencies) · [Board](BOARD.md) · [ADR-0002](../docs/adr/0002-lot-size.md)
## Owner | Model tier | Risk tier
risk-dev | T1 | High
## Depends on | Branch | Worktree
T-089 in review (owner authorized next) | `feat/T-096-risk-cut` | `C:/projects/wt-T-096-run`
## Files allowed to touch
`src/xauusd/risk/streak.py`, `tests/risk/test_streak.py`, `docs/handoffs/T-096-streak-cut.md`
Keep `apply_streak` so compose still imports. Do not edit `lot.py`.
## Acceptance criteria
- OWNER DEFAULT: after_n=3, cut_pct=50. Label remains OWNER DEFAULT, NOT VALIDATED.
- Count closed TOOK LOSS only. WIN resets. SKIPPED and BREAKEVEN neither count nor reset.
- losses=2 unchanged; losses>=3: risk_percent * 0.5 then lot_size. 0.5% → 0.25%.
- Decimal only. Never raise risk. Invalid/blank config: DATA UNAVAILABLE, original risk unchanged.
- Cut below min_lot after sizing is NO_TRADE via existing lot_size. Daily lock unchanged.
- Do not apply the cut to a floored lot. Start from origin/main. Read `C:/projects/wt-T-096` as draft only.
## Out of scope
Broker time, Rule C, dashboard, merge/push/deploy, live risk changes.
## Stop-and-ask
Unknown outcome types, changing lot.py, or >400-line PR. Two failures: stop.
