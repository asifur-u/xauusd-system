# Board

Updated 16 Dec 2026, 01:50 UTC+6. Target 30 Dec 2026.
`done` only after you confirm a merged PR and green CI.

| ID | Title | FR/AC | Agent | Model tier | Risk tier | Depends on | Branch | Status | Parallel group |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T-010 | Docker, env, pause | FR-M28-08 | devops-dev | T2 | High | none | main | review | — |
| T-000 | MT5 candle spike | AC-02 | data-dev | T2 | Medium | none | main | review | — |
| T-015 | Lot size | FR-M16-01 | risk-dev | T1 | High | none | main | review | — |
| T-019 | Desk link | US-10 | delivery-dev | T3 | Medium | none | main | review | — |
| T-011 | Price age | AC-02 | data-dev | T2 | Medium | T-000 | feat/T-011-stale | doing | A |
| T-012 | Telegram gate | FR-M23-01 | delivery-dev | T3 | Medium | none | feat/T-012-telegram | doing | A |
| T-014 | Score and caps | AC-07 | signal-dev | T2 | High | none | feat/T-014-score | todo | B |
| T-013 | Closed-candle structure | FR-M12-03 | signal-dev | T2 | High | ADR-0003 | feat/T-013-structure | todo | B |
| T-016 | 11 checks and state | AC-09 | signal-dev | T2 | High | T-013, T-014 | feat/T-016-state | blocked | C |
| T-017 | Hourly report | FR-M21-02 | delivery-dev | T3 | Medium | T-012, T-014, T-016 | feat/T-017-report | todo | D |
| T-018 | Failure tests | AC-02 | test-dev | T2 | Medium | T-010, T-011, T-012 | feat/T-018-harden | todo | E |
| T-020 | Data-status table | FR-M27-02 | db-dev | T1 | High | ADR-0004 | feat/T-020-status | todo | B |

## Decisions

| ID | Question | Decision | Date | Source |
| --- | --- | --- | --- | --- |
| D-15D | 17 weeks or 15 days? | Production 30 Dec 2026. Gate 5 after paper trading. | 2026-12-15 | Product owner |
| D-Q4 | Scheduler? | Celery Beat for this cut. | 2026-12-15 | Project plan |
| D-ENUM | Enum storage? | text plus CHECK. No PostgreSQL ENUM type. | 2026-12-16 | Product owner, ADR-0004 |
| D-SWING | Fractal or ATR swings? | 5-bar fractal, 2 bars each side. Wilder ATR(14) is separate. | 2026-12-16 | Product owner, ADR-0003 |

## Dispatch

Group B is the next pair. Different packages. T-014 waits, because signal-dev is on T-013.
