# T-068 Silver on the MT5 collector
## Goal
Read XAGUSD candles the same way as XAUUSD. Investor login. Missing tick is DATA UNAVAILABLE.
## FR/AC ids
ADR-0012; AC-02
## Doc anchors
docs/adr/0012-universe.md; tasks/T-021-mt5.md
## Owner | Model tier | Risk tier
data-dev | T2 | Medium
## Depends on | Branch
T-021 | feat/T-068-silver-mt5
## Files allowed to touch
src/xauusd/data/mt5_candles.py, tests/data/test_mt5_candles.py, config/config.yaml
## Acceptance criteria
- Branch from origin/main. Symbol `XAGUSD`. Tests fake the terminal. Do not merge.
- No BUY/SELL. No order. Stale/missing follows T-011. Do not touch DXY files unless a shared helper already exists.
## Out of scope
Crypto, GRAM, CHOSEN, VPS migrate
## Stop-and-ask triggers
Broker silver name is not `XAGUSD` in a fixture you cannot map.
