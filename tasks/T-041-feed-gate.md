# T-041 Missing-feed gate
## Goal
Macro, calendar, news, yields, DXY, COT, futures, and sentiment stay DATA UNAVAILABLE until a source is named.
## FR/AC ids
FEED-GATE
## Doc anchors
tasks/PLAN-FULL.md 10 Jan through 6 Feb rows
## Owner | Model tier | Risk tier
data-dev | T2 | Medium
## Depends on | Branch
none | feat/T-041-feed-gate
## Files allowed to touch
src/xauusd/data/feeds.py, tests/data/test_feeds.py
## Acceptance criteria
- One function returns `DATA UNAVAILABLE` for each of those eight names.
- No HTTP. No vendor. No API key name. No fabricated number.
- Tests cover all eight names. No order call.
## Out of scope
Fetchers, COT math, backtest, AI
## Stop-and-ask triggers
A source URL or vendor is required, or two failed attempts.
