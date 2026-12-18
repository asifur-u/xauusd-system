# T-067 Asset config and per-asset lot
## Goal
Config table per asset: contract size, tick value, crypto quantity. Lot path reads those fields. Decimal.
## FR/AC ids
FR-M16-01; ADR-0002; ADR-0012
## Doc anchors
docs/adr/0002-lot-size.md; docs/adr/0012-universe.md
## Owner | Model tier | Risk tier
risk-dev | T1 | High
## Depends on | Branch
T-015 | feat/T-067-asset-config
## Files allowed to touch
config/config.yaml, src/xauusd/risk/asset_config.py, tests/risk/test_asset_config.py
## Acceptance criteria
- Branch from origin/main. XAUUSD, XAGUSD, BTC, ETH rows. Missing field is DATA UNAVAILABLE, not a guessed tick.
- Lot still 0.5% trade / 1% day. No equity in a prompt. Human gate before merge. Do not merge.
- No order. No BUY/SELL. Crypto quantity is size, not a broker send.
## Out of scope
CHOSEN, GRAM, Phase 2–3 assets, changing ADR-0002 percents
## Stop-and-ask triggers
Owner has not named tick value or contract size for silver or crypto.
