# T-102 Lean Home desk
## Goal
Home shows only verdict, score, price, next report, risk today, analyst count. Details, signals, journal, proof stay on their own pages.
## FR/AC ids
AC-18; ADR-0013
## Doc anchors
docs/adr/0013-analyst-panel.md; tasks/T-076-live-desk.md; tasks/T-084-control-room.md
## Owner | Model tier | Risk tier
delivery-dev | T3 | Medium
## Depends on | Branch
T-076, T-084 | feat/T-102-desk-home
## Files allowed to touch
dashboard/, src/xauusd/delivery/desk.py, tests/delivery/test_desk_home.py
## Acceptance criteria
- Stage 1. Branch from origin/main. Home fields are only those six. Empty field is DATA UNAVAILABLE. No keys. No equity. No order button.
- Control Room stays T-084. Signals, journal, proof, report, plan stay separate pages.
- Stage 1 verdict stays NO TRADE. Reviewer different model. Do not merge.
## Out of scope
Live DB bind, Streamlit, vote formula, model HTTP from the browser
## Stop-and-ask triggers
A seventh Home field is requested, or a key would appear on the page.
