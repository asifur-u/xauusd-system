# T-012 Telegram gate
## Goal
Only a whitelisted chat is accepted.
One dedupe key is one send. This task does not send.
## FR/AC ids
FR-M23-01, FR-M22-02, AC-26, RULE-14
## Doc anchors
requirements 15.2; tasks/archive/PLAN-15D.md day 5
## Owner | Model tier | Risk tier
delivery-dev | T3 | Medium
## Depends on | Branch
none | feat/T-012-telegram
## Files allowed to touch
src/xauusd/delivery/telegram.py, tests/delivery/
## Acceptance criteria
- A chat id outside the whitelist is rejected.
- Dedupe key is `signal id|state|message type`. A blank part raises.
- No network call and no send when the bot token is absent.
## Out of scope
Retry, Bangla or English templates, hourly report, order send
## Stop-and-ask triggers
Missing input, unclear spec, or two failed attempts.
