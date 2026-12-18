# T-064 Backtest engine
## Goal
Implement the engine so T-063 tests pass. No look-ahead. Costs on every trade.
## FR/AC ids
AC-20; strategy-v1 section 5
## Doc anchors
docs/strategy-v1.md#5-backtest-gate; tasks/T-063-backtest-engine-tests.md
## Owner | Model tier | Risk tier
signal-dev | T2 | High
## Depends on | Branch
T-063 | feat/T-064-backtest-engine
## Files allowed to touch
src/xauusd/validation/backtest.py, tests/validation/test_backtest_engine.py
## Acceptance criteria
- Branch from origin/main after T-063. Reviewer is a different model. Human gate before merge. Do not merge yourself.
- Decimal for money. UTC. Under 100 trades = INSUFFICIENT. Do not fill blank pass thresholds.
- No BUY/SELL live path. No order. Score is not a win probability.
## Out of scope
CHOSEN rule, history download, paper, VPS migrate
## Stop-and-ask triggers
T-063 is not on the branch, or a pass threshold is still blank in section 5.
