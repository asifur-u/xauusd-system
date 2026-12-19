# T-110 — Macro batch: releases, revisions, calendar windows
## Goal
Bind injected Fed/BLS/BEA/FRED/COT/yields/calendar into one UTC batch. No invented prints. No calendar vendor HTTP.
## FR/AC ids
AC-03; T-104 package MAC; T-072; T-047/T-090 related.
## Doc anchors
[T-104 MAC](T-104-multi-asset-plan.md#work-packages-and-dependencies) · [T-072](T-072-calendar.md) · [calendar](../src/xauusd/data/calendar.py)
## Owner | Model tier | Risk tier
data-dev | T2 | Medium
## Depends on | Branch | Worktree
SNAP T-109 in review (owner authorized next) | `feat/T-110-macro-batch` | `C:/projects/wt-T-110-run`
## Files allowed to touch
`src/xauusd/data/macro_batch.py`, `tests/data/test_macro_batch.py`, `docs/handoffs/T-110-macro-batch.md`
Do not pick a calendar vendor. Do not edit `.env`. No live HTTP.
## Acceptance criteria
- Batch keys include fed, bls, bea, fred, cot, yields, calendar. Missing/outage → DATA UNAVAILABLE.
- Dedupe (source, event_id). A later revision is a new row; it does not mutate the first known_at/as_of.
- Future release_at is not treated as current. Gaps are DATA UNAVAILABLE, not filled numbers.
- Surprise only when actual and approved forecast both exist (reuse `surprise()`). COT is not live flow.
- Calendar uses `load_calendar` 24h/48h/7d; vendor argument still forbidden. Naive now raises. UTC. Stage 1 no orders.
## Out of scope
NEWS licence, HOME, live FRED key, merge/push/deploy.
## Stop-and-ask
Owner names a calendar vendor, or >400-line PR. Two failures: stop.
