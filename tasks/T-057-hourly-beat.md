# T-057 Hourly Celery Beat
## Goal
Fire the existing hourly report once each UTC hour. Do not write a new report body.
## FR/AC ids
FR-M21-02; D-Q4
## Doc anchors
config/config.yaml schedule.hourly_report; tasks/T-025-hourly-local.md
## Owner | Model tier | Risk tier
devops-dev | T2 | Medium
## Depends on | Branch
T-025 | feat/T-057-hourly-beat
## Files allowed to touch
src/xauusd/ops/beat.py, tests/ops/test_beat.py, pyproject.toml
## Acceptance criteria
- Branch from origin/main. Celery Beat only. Same UTC hour still sends once.
- `schedule.hourly_report` false or pause true: no send. Missing token: no send.
- Tests use a fake clock. No live Telegram. No VPS. Do not merge.
- No order. No new score. Empty sections stay DATA UNAVAILABLE.
## Out of scope
Instant alerts, a new report section, DXY, the four-model vote
## Stop-and-ask triggers
A second scheduler is required, or two failed attempts.
