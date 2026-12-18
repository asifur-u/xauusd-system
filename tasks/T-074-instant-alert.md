# T-074 Instant alert
## Goal
Instant Telegram text for named events (CPI, NFP, PCE, FOMC, speech, structure break) after the spec names the triggers.
## FR/AC ids
AC-16; FR-M21
## Doc anchors
docs/requirements.md (missing); tasks/T-012-telegram.md
## Owner | Model tier | Risk tier
delivery-dev | T3 | Medium
## Depends on | Branch
T-012, T-062 | feat/T-074-instant-alert
## Files allowed to touch
src/xauusd/delivery/instant.py, tests/delivery/test_instant.py
## Acceptance criteria
- BLOCKED: SPEC until requirements.md exists. Whitelist only. Dedupe. Do not merge.
- No order. No secrets in the message.
## Out of scope
Cancel alert, live desk, four-model
## Stop-and-ask triggers
Event list unnamed in the spec.
