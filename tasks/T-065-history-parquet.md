# T-065 History loader to Parquet
## Goal
Load history to Parquet: XAUUSD and XAGUSD from MT5; BTC and ETH from a public exchange API. Read-only. No keys.
## FR/AC ids
ADR-0012; database.md live vs archive
## Doc anchors
docs/adr/0012-universe.md; docs/database.md
## Owner | Model tier | Risk tier
data-dev | T2 | Medium
## Depends on | Branch
T-021 | feat/T-065-history-parquet
## Files allowed to touch
src/xauusd/data/history_parquet.py, tests/data/test_history_parquet.py
## Acceptance criteria
- Branch from origin/main. Investor/read-only MT5. Public API only, no API keys in env or code.
- Missing bar is DATA UNAVAILABLE. No invented OHLC. UTC. Tests fake the sources. Do not merge.
- No BUY/SELL. No order. Phase 1 assets only.
## Out of scope
Backtest engine, SOL and later phases, GRAM, live collector loop
## Stop-and-ask triggers
Public API requires a key, or MT5 silver symbol is unnamed in the fixture.
