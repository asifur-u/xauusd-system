# T-072 Economic calendar
## Goal
Store 24h / 48h / 7d calendar rows. Missing vendor is DATA UNAVAILABLE.
## FR/AC ids
AC-03; FR-M news/calendar
## Doc anchors
docs/requirements.md (missing); tasks/PLAN-FULL.md Gate Data
## Owner | Model tier | Risk tier
data-dev | T2 | Medium
## Depends on | Branch
T-062 | feat/T-072-calendar
## Files allowed to touch
src/xauusd/data/calendar.py, tests/data/test_calendar.py
## Acceptance criteria
- BLOCKED: SPEC until `docs/requirements.md` exists. Do not pick a vendor.
- No invented print. UTC `known_at`. No order. Do not merge.
## Out of scope
News body, CHOSEN, four-model vote
## Stop-and-ask triggers
No vendor named in the spec, or a licence is required.
