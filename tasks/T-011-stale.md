# T-011 Price age
## Goal
XAUUSD price age is LIVE, DELAYED, or STALE.
Green is allowed only for LIVE or VERIFIED.
## FR/AC ids
AC-02, RULE-03
## Doc anchors
requirements 6.3; tasks/archive/PLAN-15D.md days 3-4
## Owner | Model tier | Risk tier
data-dev | T2 | Medium
## Depends on | Branch
T-000 | feat/T-011-stale
## Files allowed to touch
src/xauusd/data/freshness.py, src/xauusd/data/mt5_candles.py, tests/data/
## Acceptance criteria
- Age <= 5 min is LIVE. Age <= 15 min is DELAYED. Older is STALE. Negative age raises.
- `allows_green` is true only for LIVE or VERIFIED.
- A candle older than 15 min is not inserted. Status is STALE.
- DELAYED does not allow a green signal.
## Out of scope
Scoring, Telegram, migrations, order send
## Stop-and-ask triggers
Missing input, unclear spec, or two failed attempts.
