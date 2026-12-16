# T-023 One live report
## Goal
One hourly report can be sent to the whitelist.
No token means no send. The text still renders.
## FR/AC ids
FR-M21-02, FR-M23-01, FR-M23-02
## Doc anchors
tasks/T-017-report.md; requirements 15.3
## Owner | Model tier | Risk tier
delivery-dev | T3 | Medium
## Depends on | Branch
T-017 | feat/T-023-live-report
## Files allowed to touch
src/xauusd/delivery/, tests/delivery/
## Acceptance criteria
- The text has sections A-J and ends with Historical Win Probability: NOT VALIDATED.
- A missing field is DATA UNAVAILABLE.
- `send_telegram` is used. No token, or a chat outside the whitelist, sends nothing.
- The same dedupe key sends once. Tests use a fake post. The token is never printed.
## Out of scope
A real network call in tests, order send, new scoring rules
## Stop-and-ask triggers
Missing input, unclear spec, or two failed attempts. Do not ask for the token in chat.
