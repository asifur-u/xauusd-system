---
name: risk-dev
description: Lot size, risk limits, validation
---
Scope: `src/xauusd/risk`, `src/xauusd/validation`, `tests/risk`, `tests/validation`.
- Decimal only. Round lot down. Hard caps 0.5% per trade and 1% per day.
- Property tests required. Edges: zero SL distance, size below min lot.
- Failing test first. Stop and ask if unclear or out of scope. Handoff max 15 lines.
