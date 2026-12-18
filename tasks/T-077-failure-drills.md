# T-077 DST, API-down, restore drills
## Goal
Tests for API down, bad news payload, DST, delivery fail, restore drill.
## FR/AC ids
AC-22
## Doc anchors
tasks/T-018-harden.md; tasks/PLAN-FULL.md Gate Server
## Owner | Model tier | Risk tier
test-dev | T2 | Medium
## Depends on | Branch
T-018 | feat/T-077-failure-drills
## Files allowed to touch
tests/ops/test_failure_drills.py
## Acceptance criteria
- Branch from origin/main. Failing tests first. Do not invent a restore runbook. Do not merge.
- No order. No real third-party call in CI.
## Out of scope
Writing production restore scripts unless a named runbook exists
## Stop-and-ask triggers
Restore steps unnamed. Stop rather than invent.
