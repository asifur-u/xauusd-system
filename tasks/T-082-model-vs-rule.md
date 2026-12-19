# T-082 Model levels vs Rule C
## Goal
Model entry/SL/TP is opinion. If it differs from CHOSEN C, show DISAGREES WITH RULE. Lot and levels stay in code.
## FR/AC ids
ADR-0007; D-CHOSEN
## Doc anchors
docs/strategy-v1.md#6-choice; docs/adr/0007-code-decides.md; docs/adr/0013-analyst-panel.md
## Owner | Model tier | Risk tier
signal-dev | T2 | High
## Depends on | Branch
T-066, T-080 | feat/T-082-model-vs-rule
## Files allowed to touch
src/xauusd/signals/model_vs_rule.py, tests/signals/test_model_vs_rule.py
## Acceptance criteria
- Stage 1. Branch from origin/main after T-066. Compare model levels to CHOSEN C only. Match: no flag. Differ: DISAGREES WITH RULE.
- Do not copy model levels into the live plan. Lot, stop, and targets remain the code path (Decimal, UTC).
- Stage 1 still NO TRADE. No order. Human line-by-line review. Do not merge.
## Out of scope
Changing Rule C, vote weights, Chief HTTP
## Stop-and-ask triggers
T-066 is not on the branch, or a P: value would need changing.
