# Board

Updated 15 Dec 2026, 18:15 UTC+6. Target 30 Dec 2026.
`done` only after a merged PR and green CI. Merged to `main` today: 0.

Left: 8 tasks. In review: 1. Uncommitted: 2. Blocked: 1.

| ID | Title | FR/AC | Agent | Model tier | Risk tier | Depends on | Branch | Status | Parallel group |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T-015 | Lot size and risk locks | FR-M16-01, FR-M16-02, AC-14, RULE-08 | risk-dev | T1 | High | | feat/T-015-risk | review | |
| T-000 | MT5 candle spike | FR-M01-01, RULE-01 | data-dev | T2 | High | | feat/T-000-mt5-candles | review | |
| T-010 | Env, Docker, UTC, pause | FR-M28-08, RULE-13, RULE-22 | devops-dev | T2 | High | | feat/T-010-env | doing | A |
| T-019 | Desk live link | US-10, RULE-05 | delivery-dev | T3 | Medium | | feat/T-019-desk | doing | A |
| T-011 | MT5 candles and stale block | FR-M01-01, AC-02, RULE-03 | data-dev | T2 | High | T-010, T-000 | feat/T-011-mt5 | todo | B |
| T-012 | Telegram whitelist and /status | FR-M23-01, US-12 | delivery-dev | T3 | High | T-010 | feat/T-012-telegram | todo | B |
| T-013 | Closed-candle structure | FR-M12-07, FR-M12-08 | signal-dev | T2 | Medium | T-011 | feat/T-013-structure | todo | C |
| T-014 | Score, caps, default NO TRADE | RULE-04, RULE-05, AC-07 | signal-dev | T2 | High | T-013 | feat/T-014-score | todo | D |
| T-016 | 11 checks and signal state | AC-09, AC-10, RULE-14 | signal-dev | T2 | High | T-014, T-015 | feat/T-016-state | todo | E |
| T-017 | Hourly report and instant alert | FR-M21-01, FR-M23-05 | delivery-dev | T3 | Medium | T-012, T-016 | feat/T-017-report | todo | F |
| T-018 | Failure tests and runbook | AC-02, AC-22, AC-25 | test-dev | T2 | High | T-017 | feat/T-018-harden | todo | G |
| T-020 | Data-status table | RULE-17 | db-dev | T1 | High | | feat/T-020-status | blocked | |

## Where the work sits

| ID | What exists | What is left |
| --- | --- | --- |
| T-015 | Commit `ac4affe` on `feat/T-015-risk` | Merge after your review |
| T-000 | Commit `a07f0ab` on `feat/T-000-mt5-candles` | Stale block is T-011, not this spike |
| T-010 | Uncommitted edits: `docker-compose.yml`, `.env.example`, `config/config.yaml`, `docs/runbook-local.md` | Commit on `feat/T-010-env` |
| T-019 | Uncommitted `dashboard/` on `feat/T-019-desk`. Link http://127.0.0.1:8765/ | Commit. Price stays `DATA UNAVAILABLE` |
| T-011 to T-018 | No branch yet | Build after the row they depend on |
| T-020 | No branch | You pick `text`+`CHECK` or PostgreSQL `ENUM` |

## Still to build before 30 Dec

Telegram, score, 11 checks, hourly report, failure tests, staging. ai-dev has no build task in this cut. Reviewers run only on an open PR, on a different model than the author.

## Decisions

| ID | Question | Decision | Date | Source |
| --- | --- | --- | --- | --- |
| D-15D | Ship in 17 weeks or 15 days? | Production 30 Dec 2026. Live reports and alerts. Gate 5 stays after paper trading. | 2026-12-15 | Product owner |
| D-Q4 | Celery Beat or APScheduler? | Celery Beat for this cut. | 2026-12-15 | Project plan |
| D-ENUM | Enum storage? | Open. T-020 stays blocked until you choose. | 2026-12-15 | Database design sections 2 and 11 |
