# T-059 DXY on the hourly report
## Goal
Section A Macro shows the DXY tick or DATA UNAVAILABLE. Do not add a letter.
## FR/AC ids
ADR-0011; FR-M21-02
## Doc anchors
docs/adr/0011-dxy-symbol.md; tasks/T-017-report.md; tasks/T-058-dxy-mt5.md
## Owner | Model tier | Risk tier
delivery-dev | T3 | Medium
## Depends on | Branch
T-058 | feat/T-059-dxy-report
## Files allowed to touch
src/xauusd/delivery/report.py, tests/delivery/test_hourly_local.py
## Acceptance criteria
- Branch from `feat/T-058-dxy-mt5`. Do not merge.
- Missing DXY tick: Macro is `DATA UNAVAILABLE`. A Decimal tick is printed. No strength_score. No BUY or SELL.
- Sections A–J stay. Win probability stays NOT VALIDATED. Decision stays NO TRADE until a CHOSEN entry exists.
- Tests fake the tick. No live Telegram. No order.
## Out of scope
New section K, CME, news, entry rules, Celery
## Stop-and-ask triggers
A new report letter is required, or two failed attempts.
