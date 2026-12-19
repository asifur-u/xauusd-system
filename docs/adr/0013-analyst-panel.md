# ADR-0013: Analyst panel (Stage 1)
Status: accepted
## Context
ADR-0009 freezes a snapshot, hashes submits, and reveals together. The owner named the first four models and a Chief that may only veto or downgrade. Stage 1 stays analysis. Code still decides score, lot, and levels (ADR-0007). The vote-weight formula is still unnamed.
## Decision
First analysts: ChatGPT, Gemini, Claude, DeepSeek. Grok, Mistral, and Qwen wait. Isolated calls, same frozen snapshot, strict JSON, per-claim snapshot refs, hash then reveal together. Stance is BUY, SELL, or NO TRADE as opinion. Own web research is allowed, stored with URL and fetch hash, labelled `EXTERNAL UNVERIFIED`, and cannot change score or gate.

Chief is the strongest model, selected in config, not hardcoded. It reads only verified claims with blind labels Report 1..N. It writes agree/differ and may veto or downgrade. It must not create or upgrade a trade. Fewer than three analyst reports means a code-only run (T-040).

Model entry/SL/TP is opinion. A mismatch with CHOSEN C is `DISAGREES WITH RULE`. Lot and levels come from code only. Scorecard percents may exist; vote weight changes only by a logged rule, never by hand. Keys stay in `.env`. No key in git, prompts of equity, or the desk.

Desk Home is lean (verdict, score, price, next report, risk today, analyst count). Control Room and other pages stay separate. T-102.
## Consequences
T-080–T-084, T-102. Do not invent the vote formula. Stage 1 desk decision stays NO TRADE until that asset’s backtest PASSED.
