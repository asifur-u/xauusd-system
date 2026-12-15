# T-017 Hourly report
## Goal
Build the hourly report and the instant-signal text.
Do not send without a token. One dedupe key, one message.
## FR/AC ids
FR-M21-02, FR-M23-05, AC-10
## Doc anchors
requirements 15.3 and 15.4
## Owner | Model tier | Risk tier
delivery-dev | T3 | Medium
## Depends on | Branch
T-012, T-014, T-016 | feat/T-017-report
## Files allowed to touch
src/xauusd/delivery/, tests/delivery/
## Acceptance criteria
- Hourly text has decision, status, score, data health, and sections A-J: Macro, Fundamental, News, Institutional, Technical, Scores, Position and risk, Model views, Philosophy checks, Next update.
- Instant text has id, direction, score, entry zone, SL, TP, R:R, lot, invalidation, and expiry in UTC and UTC+6.
- Both end with Historical Win Probability: NOT VALIDATED.
- No model key means model views are unavailable. No second message for the same dedupe key.
## Out of scope
Network send, AI calls, order send
## Stop-and-ask triggers
Missing input, unclear spec, or two failed attempts.
