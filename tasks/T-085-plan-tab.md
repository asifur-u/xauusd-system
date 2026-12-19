# T-085 Desk Plan tab
## Goal
Control/Now/Report ke pashe ekta Plan tab. Proti task row merge hole tick hoy. Status file dashboard theke pora.
## FR/AC ids
AC-18; D-DEC25
## Doc anchors
tasks/BOARD.md; tasks/PLAN-FULL.md; canvases not in repo
## Owner | Model tier | Risk tier
delivery-dev | T3 | Medium
## Depends on | Branch
T-084 | feat/T-085-plan-tab
## Files allowed to touch
dashboard/, src/xauusd/delivery/desk.py, tests/delivery/test_plan_tab.py
## Acceptance criteria
- Branch from origin/main. Tab `Plan` next to Control. Rows: remaining + on-main slices from BOARD. Status values: review, assigned, blocked, skipped. Missing file = DATA UNAVAILABLE.
- `dashboard/plan.json` is the only status source. No GitHub token on the page. No live HTTP. When a listed PR is on main, that row is `review` not invented `done`.
- Stage 1 decision stays NO TRADE. No order. No keys. No equity. Do not merge.
## Out of scope
Marking `done`, vote formula, BUY/SELL, inventing a percent complete beyond BOARD
## Stop-and-ask triggers
A token or GitHub secret would appear on the page. Two failed attempts.
