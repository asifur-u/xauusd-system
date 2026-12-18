# T-083 Scorecard tables
## Goal
Per-model claims correct %, rejected %, direction vs outcome. Vote weight changes only by a logged rule, never by hand.
## FR/AC ids
ADR-0009; ADR-0013
## Doc anchors
docs/adr/0013-analyst-panel.md; docs/adr/0004-enum-text-check.md
## Owner | Model tier | Risk tier
db-dev | T1 | High
## Depends on | Branch
T-051 | feat/T-083-scorecard
## Files allowed to touch
migrations/versions/20261219_0012_ai_scorecard.py, tests/db/test_ai_scorecard.py
## Acceptance criteria
- Branch from origin/main. New migration after 20261218_0011. Text plus CHECK. Append-only. No PostgreSQL ENUM.
- Columns for correct %, rejected %, direction vs later outcome. No UPDATE/DELETE on audit rows.
- No vote-weight number in this PR. A later logged rule may write weights. Do not invent the formula. Human gate. Do not merge.
## Out of scope
HTTP, Chief, desk, inventing a consensus percent
## Stop-and-ask triggers
Owner asks for a hand-edited weight. Refuse.
