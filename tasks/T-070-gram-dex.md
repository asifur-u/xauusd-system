# T-070 GRAM DEX collector
## Goal
Collect GRAM (TON jetton) only after the owner pins the contract address.
## FR/AC ids
ADR-0012 Phase 3
## Doc anchors
docs/adr/0012-universe.md
## Owner | Model tier | Risk tier
data-dev | T2 | High
## Depends on | Branch
T-069 | feat/T-070-gram-dex
## Files allowed to touch
src/xauusd/data/gram_dex.py, tests/data/test_gram_dex.py, config/config.yaml
## Acceptance criteria
- BLOCKED: OWNER until the contract address is pinned in config by the owner (not by an agent).
- No keys in repo. Missing feed is DATA UNAVAILABLE. No BUY/SELL. No order. Human gate. Do not merge.
## Out of scope
Inventing a contract, TON wallet, trades
## Stop-and-ask triggers
Address not supplied. Do not search for it.
