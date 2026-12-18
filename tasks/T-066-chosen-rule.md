# T-066 CHOSEN rule implementation
## Goal
Implement only the CHOSEN candidate: entry, SL, TP, invalidation, expiry. Do not invent a rule.
## FR/AC ids
AC-12; strategy-v1 section 6
## Doc anchors
docs/strategy-v1.md#6-choice; ADR-0007; tasks/PLAN-FULL.md Gate Strategy
## Owner | Model tier | Risk tier
signal-dev | T1 | High
## Depends on | Branch
T-064, PR #55 | feat/T-066-chosen-rule
## Files allowed to touch
src/xauusd/signals/chosen.py, tests/signals/test_chosen.py
## Acceptance criteria
- Branch from origin/main (`docs/strategy-v1.md` section 6 is C). Implement only candidate C as written in sections 4 and 1 (ADX `P: 20` on H1).
- Tests encode each CHOSEN line. Decimal. UTC. Do not change a `P:` value. Human gate before merge. Do not merge.
- No order. No BUY/SELL until that asset's backtest PASSED (Stage 2). Ambiguous line: stop.
## Out of scope
Candidates A and B, filling pass thresholds into code, other assets' rules, paper
## Stop-and-ask triggers
A section 4 or 1 line is ambiguous. Two failed attempts.
