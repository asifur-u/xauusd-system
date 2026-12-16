# T-029 Review the four gates
## Goal
Confirm stale, pause, duplicate, and missing feed already fail closed.
A gap is named. No code change in this task.
## FR/AC ids
AC-02, FR-M23-01
## Doc anchors
tasks/PLAN-FULL.md 21–22 Dec; tasks/T-018-harden.md
## Owner | Model tier | Risk tier
reviewer | T1 | Medium
## Depends on | Branch
T-018, T-021, T-025 | feat/T-029-review
## Files allowed to touch
docs/handoffs/T-029-review.md
## Acceptance criteria
- The handoff names the existing test for each gate: stale not green, pause sends nothing, one dedupe key sends once, missing feed is DATA UNAVAILABLE.
- No src or test edit. A red test stops the task.
## Out of scope
Fixes, a new trading rule, MT5 login, VPS password, the Telegram token
## Stop-and-ask triggers
A gate has no test, a test fails, or two failed attempts.
