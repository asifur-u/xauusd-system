# T-013 Closed-candle structure
## Goal
Closed-candle swing structure is deterministic.
The same candle input returns the same labels.
## FR/AC ids
FR-M12-03, FR-M12-07, FR-M12-08
## Doc anchors
requirements M12; tasks/archive/PLAN-15D.md days 6-7
## Owner | Model tier | Risk tier
signal-dev | T2 | High
## Depends on | Branch
ADR-0003 | feat/T-013-structure
## Files allowed to touch
src/xauusd/analysis/, tests/analysis/
## Acceptance criteria
- Fractal: 2 closed bars each side. Swing high is a strict high. Swing low is a strict low. Ties are not swings.
- Labels versus the previous swing of that kind: HH, LH, HL, LL. The first has none.
- A forming bar does not confirm a swing. The same closed bars always return the same labels.
- Wilder ATR period 14. Fewer than 14 true ranges is DATA UNAVAILABLE.
## Out of scope
Scoring, stop-loss ATR multiple, Telegram, lot size, order send
## Stop-and-ask triggers
Missing input, unclear spec, or two failed attempts.
