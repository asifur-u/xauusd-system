# T-010 Env and pause
## Goal
Docker brings up Postgres and Redis.
Config holds UTC and a pause flag. Secrets stay in env.
## FR/AC ids
FR-M28-08, RULE-13, RULE-22
## Doc anchors
tasks/archive/PLAN-15D.md
## Owner | Model tier | Risk tier
devops-dev | T2 | High
## Depends on | Branch
none | feat/T-010-env
## Files allowed to touch
docker-compose.yml, .env.example, config/config.yaml, docs/runbook-local.md
## Acceptance criteria
- `docker compose up` starts Postgres and Redis
- DB port is not published on 0.0.0.0
- `.env.example` has keys only, no secret values
- Pause flag defaults to off and is read from config
- No file under `src/` or `migrations/` changes
## Out of scope
MT5, Telegram send, schema migration, lot size
## Stop-and-ask triggers
Missing input, unclear spec, or two failed attempts.
