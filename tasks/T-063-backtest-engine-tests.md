# T-063 Backtest engine tests
## Goal
Failing tests for the backtest engine before any engine code. Encode known_at, no look-ahead, costs, split, walk-forward, INSUFFICIENT.
## FR/AC ids
AC-20; strategy-v1 section 5
## Doc anchors
docs/strategy-v1.md#5-backtest-gate; tasks/PLAN-FULL.md Gate Strategy
## Owner | Model tier | Risk tier
test-dev | T2 | High
## Depends on | Branch
none | feat/T-063-backtest-engine-tests
## Files allowed to touch
tests/validation/test_backtest_engine.py
## Acceptance criteria
- Branch from origin/main. Different model than the engine author (T-064). Do not merge.
- Tests require: `known_at` only, no look-ahead, spread, slippage, commission, 60/20/20 split, walk-forward, under 100 trades = INSUFFICIENT.
- Win probability stays NOT VALIDATED. No order. No CHOSEN rule invented. Human gate before merge.
## Out of scope
Engine implementation, Parquet loader, entry rule, paper
## Stop-and-ask triggers
A line in section 5 is blank (pass thresholds). Do not invent the blank numbers.
