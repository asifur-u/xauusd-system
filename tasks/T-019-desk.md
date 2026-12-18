# T-019 Desk live link
## Goal
One link opens the five-page desk.
A missing price stays DATA UNAVAILABLE.
## FR/AC ids
US-10, RULE-05, RULE-03
## Doc anchors
tasks/archive/PLAN-15D.md
## Owner | Model tier | Risk tier
delivery-dev | T3 | Medium
## Depends on | Branch
none | feat/T-019-desk
## Files allowed to touch
dashboard/
## Acceptance criteria
- http://127.0.0.1:8765/ opens Overview, Signal, Score, Risk, Health
- No order button
- Live price cell says DATA UNAVAILABLE
- Score example is marked illustration
- Win probability says NOT VALIDATED
## Out of scope
Telegram send, MT5 login, lot size, src/
## Stop-and-ask triggers
Missing input, unclear spec, or two failed attempts.
