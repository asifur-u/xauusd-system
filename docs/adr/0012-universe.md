# ADR-0012: Universe
Status: accepted
Supersedes: ADR-0010
## Context
ADR-0010 locked v1 to XAUUSD only and kept crypto as an unnamed later list. The owner expanded live scope and named research phases. GRAM is a TON jetton; the contract address is not yet supplied. No calendar dates: go live when each gate in `tasks/PLAN-FULL.md` passes.
## Decision
Live scope v1 is XAUUSD and XAGUSD. BTC, ETH, SOL, BNB, HYPE, BCH, LTC, XRP, UNI, and GRAM (TON jetton; contract address pinned by the owner) are a research-only watchlist. No BUY or SELL for any asset until that asset has its own strategy file, config, costs, and backtest PASSED. DXY stays a feed (ADR-0011).

Phase 1 research: gold, silver, BTC, ETH. Phase 2: SOL, BNB, XRP, LTC, BCH, UNI. Phase 3: HYPE, GRAM. GRAM is not collected until the owner pins the contract.

Stage 1 = analysis live, no BUY/SELL. Stage 2 = BUY/SELL only after backtest PASSED for that asset. Paper starts after Stage 2. A 7-day forward run is a SMOKE TEST only and never replaces the 12-week paper.
## Consequences
ADR-0010 is superseded. Collectors may read watchlist candles. They do not emit BUY or SELL. T-066 stays BLOCKED: OWNER until `docs/strategy-v1.md` section 6 is CHOSEN. T-070 stays BLOCKED: OWNER until the GRAM contract is pinned. Symbol handling stays generic.
