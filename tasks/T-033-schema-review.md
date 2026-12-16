# T-033 Review schema PR
## Goal
Review PR #24 after the category fix is on that branch.
## FR/AC ids
DB-0002
## Doc anchors
docs/database.md, tasks/T-030-core-schema.md, tasks/T-032-category-check.md
## Owner | Model tier | Risk tier
reviewer | T1 | High
## Depends on | Branch
T-032 | feat/T-030-core-schema
## Files allowed to touch
docs/handoffs/T-033-schema-review.md
## Acceptance criteria
- Use a different model than the author.
- Read the PR diff only. Do not edit the migration or the tests.
- Handoff max 15 lines: pass or the exact failing line.
- Confirm text plus CHECK, `NO TRADE` as direction, `NOT VALIDATED`, numeric prices, timestamptz, and the four REVOKE lines.
- Confirm category is only NORMAL, GOOD, GREAT, STRONG, SUPER STRONG, PERFECT.
- Do not merge. Do not apply the migration on the VPS.
## Out of scope
New tables, collectors, vote rules, backtest
## Stop-and-ask triggers
The category fix is not on the PR yet, or two failed attempts.
