# T-018 Failure tests
## Goal
Failing tests for stale price, pause, duplicate send, and a missing feed.
Do not weaken a test to make it pass.
## FR/AC ids
AC-02, AC-03, AC-10, AC-22
## Doc anchors
requirements 18.3; tasks/archive/PLAN-15D.md day 13
## Owner | Model tier | Risk tier
test-dev | T2 | Medium
## Depends on | Branch
T-010, T-011, T-012 | feat/T-018-harden
## Files allowed to touch
tests/
## Acceptance criteria
- Price older than 15 min is STALE and not green.
- Pause produces no signal.
- The same dedupe key does not send twice.
- A missing feed is DATA UNAVAILABLE and not a filled number.
## Out of scope
src/, migrations, order send
## Stop-and-ask triggers
Missing input, unclear spec, or two failed attempts. Use a different model than the author of the code under test.
