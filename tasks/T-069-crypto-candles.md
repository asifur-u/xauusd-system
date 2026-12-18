# T-069 Crypto candle collector
## Goal
Read BTC and ETH candles from a public exchange API. Research watchlist. No keys. No BUY/SELL.
## FR/AC ids
ADR-0012 Phase 1
## Doc anchors
docs/adr/0012-universe.md
## Owner | Model tier | Risk tier
data-dev | T2 | Medium
## Depends on | Branch
T-065 | feat/T-069-crypto-candles
## Files allowed to touch
src/xauusd/data/crypto_candles.py, tests/data/test_crypto_candles.py
## Acceptance criteria
- Branch from origin/main. Public API, no keys. Missing bar is DATA UNAVAILABLE. Tests fake HTTP. Do not merge.
- Phase 1 only: BTC, ETH. No order. No trade endpoints.
## Out of scope
SOL and later, GRAM, DEX, CHOSEN, live BUY/SELL
## Stop-and-ask triggers
Chosen public API requires a key, or the owner has not named the exchange.
