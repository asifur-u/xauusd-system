# T-056 Higher-timeframe bias
## Goal
Vote Weekly, Daily, and H4. A tie or a conflict is NO TRADE. A missing timeframe is DATA UNAVAILABLE.
## FR/AC ids
docs/strategy-v1.md section 1
## Doc anchors
docs/strategy-v1.md Shared building blocks; ADR-0003
## Owner | Model tier | Risk tier
signal-dev | T2 | High
## Depends on | Branch
none | feat/T-056-htf-bias
## Files allowed to touch
src/xauusd/signals/htf_bias.py, tests/signals/test_htf_bias.py
## Acceptance criteria
- Branch from origin/main. Do not merge.
- Inputs are three bias labels already computed. Do not invent swing or ADX rules.
- All three agree BUY or all three agree SELL: that side. Any mix, any empty, or DATA UNAVAILABLE: NO TRADE and status DATA UNAVAILABLE when a timeframe is missing.
- No order. No equity. No score change. Win probability stays NOT VALIDATED.
## Out of scope
Entry zone, candidate A/B/C, DXY, news, a vote of the four models
## Stop-and-ask triggers
A fourth timeframe is required, or two failed attempts.
