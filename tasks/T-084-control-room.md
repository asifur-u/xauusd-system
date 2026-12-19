# T-084 Control Room page
## Goal
Desk Control Room: decision, why steps, five report cards, Chief card, mismatch log, integrity panel. No keys on the page.
## FR/AC ids
AC-18; ADR-0013
## Doc anchors
docs/adr/0013-analyst-panel.md; tasks/T-076-live-desk.md
## Owner | Model tier | Risk tier
delivery-dev | T3 | Medium
## Depends on | Branch
T-076, T-081 | feat/T-084-control-room
## Files allowed to touch
dashboard/, src/xauusd/delivery/desk.py, tests/delivery/test_control_room.py
## Acceptance criteria
- Stage 1. Branch from origin/main after T-076. Control Room is its own page. Layout: decision, why steps, five analyst cards, Chief card, mismatch log, integrity panel.
- Missing reports are DATA UNAVAILABLE. No equity. No tokens. No order button. Stage 1 decision stays NO TRADE.
- Lean Home is T-102, not this PR. Reviewer different model. Do not merge.
## Out of scope
Inventing a vote, live HTTP from the browser, broker buttons, Home layout
## Stop-and-ask triggers
A sixth first-wave card is requested, or a key would appear on the page.
