# T-058 DXY from MT5
## Goal
Read the dollar index from the terminal as `DXY`. A missing symbol or tick stores nothing.
## FR/AC ids
ADR-0011
## Doc anchors
docs/adr/0011-dxy-symbol.md; docs/adr/0010-universe.md; src/xauusd/data/feeds.py
## Owner | Model tier | Risk tier
data-dev | T2 | Medium
## Depends on | Branch
T-021 | feat/T-058-dxy-mt5
## Files allowed to touch
src/xauusd/data/dxy.py, tests/data/test_dxy.py, config/config.yaml
## Acceptance criteria
- Branch from origin/main. Symbol name is `DXY` in `market.dxy_symbol`. Do not invent another id.
- Missing symbol, blank tick, or error: no row, status `DATA UNAVAILABLE`. `feed_status("dxy")` stays unavailable until a live tick exists in the test fake.
- A real tick is `Decimal`. `known_at` is timezone-aware UTC or the call raises. Investor login only. No order. No BUY or SELL. No `strength_score`.
- Tests fake the terminal. Do not merge. Do not migrate the VPS.
## Out of scope
Currency pairs, CME, crypto, entry rules, dollar_data score math
## Stop-and-ask triggers
The terminal uses a different name than `DXY` in a fixture you cannot map, or two failed attempts.
