# T-016 Checks and state
## Goal
Eleven critical checks and the signal state machine.
Any critical FAIL or DATA UNAVAILABLE is BLOCKED. Default is NO TRADE.
## FR/AC ids
AC-08, AC-09, AC-12, AC-13
## Doc anchors
requirements 13.1 and 13.3
## Owner | Model tier | Risk tier
signal-dev | T2 | High
## Depends on | Branch
T-013, T-014 | feat/T-016-state
## Files allowed to touch
src/xauusd/signals/, tests/signals/
## Acceptance criteria
- Checks, in order: Fundamental, Macro, Higher timeframe, Entry confirmation, Market data, News risk, Spread, Stop loss, Position size, Risk/Reward, Signal quality. Each is PASS, FAIL, PENDING, or DATA UNAVAILABLE.
- Market data passes only when critical feeds are LIVE or VERIFIED. Quality passes only at score 70 or more and inside the caps.
- States: NEW, WAITING, ACTIVE, COMPLETED, EXPIRED, CANCELLED, BLOCKED. One allowed transition at a time. ACTIVE only when all eleven pass.
## Out of scope
Telegram send, new swing rules, order send
## Stop-and-ask triggers
Swing parameters are in ADR-0003. Missing ATR multiples stay DATA UNAVAILABLE (ADR-0005). Do not invent them.
