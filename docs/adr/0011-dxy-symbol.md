# ADR-0011: DXY MT5 symbol
Status: accepted
## Context
The dollar index is a feed, not a trade. The broker symbol was unnamed, so the DXY slice was blocked. `macro.dollar_data` has no price column. The owner asked to fill the missing name so work can start.
## Decision
The MT5 symbol for this feed is `DXY`. v1 still trades XAUUSD only. A missing symbol, a missing tick, or a stale quote is `DATA UNAVAILABLE`. No BUY or SELL on DXY. Do not invent `strength_score` or a correlation. Prices go through the existing market price path, not a new table.
## Consequences
T-058 may read `DXY` from the terminal. Config key `market.dxy_symbol` is `DXY`. Changing the broker name later is a new decision. GRAM and CME stay unchanged. No entry candidate is marked CHOSEN.
