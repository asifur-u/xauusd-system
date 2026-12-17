# ADR-0010: Universe
Status: accepted
## Context
The product trades one symbol. A crypto list was named for later research. GRAM is not identified.
## Decision
v1 is XAUUSD only. BTC, ETH, SOL, BNB, HYPE, BCH, LTC, XRP, UNI, and GRAM are a later research-only watchlist. No BUY or SELL for those symbols until each has its own strategy file and its own backtest. Symbol handling stays generic. GRAM is not stored until the owner names the token. No crypto collector is in scope.
## Consequences
Reports and signals for v1 use XAUUSD. A crypto row without a strategy file and a backtest is not a trade. No collector task is opened for this list.
