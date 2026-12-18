# T-076 Live desk
## Goal
Desk shows live price, DXY, yields, calendar, COT, score, history, health, source and last-updated. It may read the database.
## FR/AC ids
AC-18; US-10
## Doc anchors
docs/requirements.md (missing); tasks/T-019-desk.md
## Owner | Model tier | Risk tier
delivery-dev | T3 | Medium
## Depends on | Branch
T-019, T-062 | feat/T-076-live-desk
## Files allowed to touch
dashboard/, src/xauusd/delivery/desk.py, tests/delivery/test_desk.py
## Acceptance criteria
- BLOCKED: SPEC until requirements.md exists. Missing feed is DATA UNAVAILABLE. Do not merge.
- No order. No secrets on the page. No equity.
## Out of scope
Broker buttons, CHOSEN pick
## Stop-and-ask triggers
Port or auth unnamed in the spec.
