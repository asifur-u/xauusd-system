# T-060 DXY feed status
## Goal
`feed_status("dxy")` follows the DXY tick. Other feed names stay DATA UNAVAILABLE.
## FR/AC ids
ADR-0011; T-041
## Doc anchors
docs/adr/0011-dxy-symbol.md; src/xauusd/data/feeds.py; src/xauusd/data/dxy.py
## Owner | Model tier | Risk tier
data-dev | T2 | Medium
## Depends on | Branch
T-058 | feat/T-060-dxy-feed-status
## Files allowed to touch
src/xauusd/data/feeds.py, tests/data/test_feeds.py
## Acceptance criteria
- Branch from origin/main. Do not merge.
- `dxy` with a Decimal tick in the fake: not `DATA UNAVAILABLE`. Missing tick: `DATA UNAVAILABLE`.
- `macro`, `calendar`, `news`, `yields`, `cot`, `futures`, `sentiment` stay `DATA UNAVAILABLE`.
- No HTTP. No order. No BUY or SELL. No strength_score.
## Out of scope
T-059 report text, other feed collectors, entry rules
## Stop-and-ask triggers
A second feed must change, or two failed attempts.
