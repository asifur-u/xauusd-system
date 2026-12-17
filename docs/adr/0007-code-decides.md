# ADR-0007: Code decides, AI is veto only
Status: accepted
## Context
The mission spec says the AI produces the signal score and the BUY, SELL, or NO TRADE decision. The locked product rule says the code decides the score, the lot, and the stop and targets. The AI may only veto or comment.
## Decision
This ADR overrides that spec line. Scores, lot size, stop, and targets stay deterministic code. The AI does not set them. A missing model key does not become a number or a trade. No code path places a broker order.
## Consequences
Collectors may store official figures. They do not score a setup or emit BUY or SELL. Entry, stop, and targets wait for a chosen rule in `docs/strategy-v1.md`.
