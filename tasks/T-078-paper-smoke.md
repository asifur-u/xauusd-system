# T-078 Paper smoke test (7 days)
## Goal
Label a 7-day forward run SMOKE TEST. It never replaces the 12-week paper.
## FR/AC ids
AC-21; ADR-0012
## Doc anchors
docs/adr/0012-universe.md; tasks/PLAN-FULL.md Stages
## Owner | Model tier | Risk tier
test-dev | T2 | High
## Depends on | Branch
T-064, Gate Report | feat/T-078-paper-smoke
## Files allowed to touch
src/xauusd/validation/smoke.py, tests/validation/test_smoke.py
## Acceptance criteria
- Status label is SMOKE TEST, not paper. No win probability. Human gate. Do not merge.
- Stage 1: no BUY/SELL recorded as trades. No order.
## Out of scope
12-week paper, Gate 5, filling CHOSEN
## Stop-and-ask triggers
Anyone wants this to count as paper. Refuse.
