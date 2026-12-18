# T-075 Cancellation alert
## Goal
Alert when a live signal dies. Stage 2 only; Stage 1 has no BUY/SELL.
## FR/AC ids
AC-17
## Doc anchors
docs/requirements.md (missing); tasks/PLAN-FULL.md Stage 2
## Owner | Model tier | Risk tier
delivery-dev | T3 | Medium
## Depends on | Branch
T-074, T-066 | feat/T-075-cancel-alert
## Files allowed to touch
src/xauusd/delivery/cancel_alert.py, tests/delivery/test_cancel_alert.py
## Acceptance criteria
- BLOCKED: SPEC until requirements.md exists. Also waits on CHOSEN (T-066).
- Whitelist. One cancel per signal id. Do not merge. No order.
## Out of scope
Placing or closing a broker order
## Stop-and-ask triggers
Death condition unnamed in the spec.
