# Board

Updated 16 Dec 2026, 01:30 UTC+6. Target 30 Dec 2026.
`done` only after you confirm green CI. Pushed to `main` this session: T-015, T-000.

| ID | Title | Agent | Branch | Status |
| --- | --- | --- | --- | --- |
| T-010 | Docker, env, pause | devops-dev | main (via T-019) | review |
| T-015 | Lot size | risk-dev | main | review |
| T-019 | Desk link | delivery-dev | main | review |
| T-000 | MT5 candle spike | data-dev | main | review |
| T-011 | Price age: LIVE / DELAYED / STALE, green only if LIVE or VERIFIED | data-dev | feat/T-011-stale | doing |
| T-012 | Telegram whitelist and dedupe key, no send without a token | delivery-dev | feat/T-012-telegram | doing |
| T-013 | Closed-candle structure | signal-dev | feat/T-013-structure | todo |
| T-014 | Score and caps | signal-dev | feat/T-014-score | todo |
| T-016 | 11 checks and state | signal-dev | feat/T-016-state | todo |
| T-017 | Hourly report | delivery-dev | feat/T-017-report | todo |
| T-018 | Failure tests | test-dev | feat/T-018-harden | todo |
| T-020 | Data-status table | db-dev | feat/T-020-status | blocked |

## Decisions

| ID | Question | Decision | Date | Source |
| --- | --- | --- | --- | --- |
| D-15D | 17 weeks or 15 days? | Production 30 Dec 2026. Gate 5 after paper trading. | 2026-12-15 | Product owner |
| D-Q4 | Scheduler? | Celery Beat for this cut. | 2026-12-15 | Project plan |
| D-ENUM | Enum storage? | Open. T-020 stays blocked. | 2026-12-15 | Database sections 2 and 11 |
