# T-022 VPS compose
## Goal
The box can start Postgres and Redis from the runbook.
The database port is not public. No secret is in the repo.
## FR/AC ids
FR-M28-08, RULE-13
## Doc anchors
tasks/archive/PLAN-15D.md day 14; docs/runbook-local.md
## Owner | Model tier | Risk tier
devops-dev | T2 | High
## Depends on | Branch
T-010 | feat/T-022-vps
## Files allowed to touch
docker-compose.yml, docs/runbook-local.md, .env.example
## Acceptance criteria
- `docker compose up` starts Postgres and Redis.
- The database port is not published on 0.0.0.0.
- The runbook has the VPS steps and a dry-run. Secret values stay in `.env`.
- `.env.example` has keys only.
## Out of scope
src/, migrations/, broker login, printing a token
## Stop-and-ask triggers
Stop if a VPS password would be written into the repo. Ask for the host, not the secret.
