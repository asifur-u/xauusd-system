# T-066-r1 — Strict R1 trend and no look-ahead
## Goal
Lock owner R1 on main Candidate C. Do not rewrite the module. Unknown timestamps cannot confirm a swing.
## FR/AC ids
AC-12; T-104 package 066; RN-R1; strategy-v1 §6.
## Doc anchors
[T-104 066](T-104-multi-asset-plan.md#work-packages-and-dependencies) · [T-066](T-066-chosen-rule.md) · strategy-v1 §6
## Owner | Model tier | Risk tier
signal-dev | T1 | High
## Depends on | Branch | Worktree
089 in review (owner authorized next) | `feat/T-066-r1-verify` | `C:/projects/wt-T-066-run`
## Files allowed to touch
`src/xauusd/signals/chosen.py`, `tests/signals/test_chosen.py`, `docs/handoffs/T-066-r1-trend.md`
Keep `Candle`, `Swing`, `confirmed_fractals`, `evaluate_candidate_c`. Do not rename to H1Bar.
## Acceptance criteria
- 4180/4205/4231 highs and 4150/4168/4190 lows = uptrend SETUP. Last low 4160 = NO TRADE.
- Equal swing is not higher/lower. Fewer than 3 highs or 3 lows = NO TRADE.
- 5-bar fractal known_at is the second confirming bar close. Future known_at unused.
- `Swing.known_at is None` is not confirmed in replay. Naive timestamps raise.
- Start from origin/main. Read `C:/projects/wt-T-066-r1` as draft only. No wholesale copy.
- Existing Candidate C P: values unchanged. Stage 1 no BUY/SELL.
## Out of scope
Candidates A/B, lot, sessions, merge/push/deploy.
## Stop-and-ask
Ambiguous §4 line, changing ADX/P: values, or >400-line PR. Two failures: stop.
