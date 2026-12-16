# Board

Updated 17 Dec 2026, 02:23 UTC+6. Live assistant 25 Dec 2026. Full plan: `tasks/PLAN-FULL.md`.
`done` only after you confirm a merged PR and green CI.

| ID | Title | FR/AC | Agent | Model tier | Risk tier | Depends on | Branch | Status | Parallel group |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T-010 | Docker, env, pause | FR-M28-08 | devops-dev | T2 | High | none | main | review | — |
| T-000 | MT5 candle spike | AC-02 | data-dev | T2 | Medium | none | main | review | — |
| T-015 | Lot size | FR-M16-01 | risk-dev | T1 | High | none | main | review | — |
| T-019 | Desk link | US-10 | delivery-dev | T3 | Medium | none | main | review | — |
| T-011 | Price age | AC-02 | data-dev | T2 | Medium | T-000 | main | review | — |
| T-012 | Telegram gate | FR-M23-01 | delivery-dev | T3 | Medium | none | main | review | — |
| T-013 | Closed-candle structure | FR-M12-03 | signal-dev | T2 | High | ADR-0003 | main | review | — |
| T-014 | Score and caps | AC-07 | signal-dev | T2 | High | none | main | review | — |
| T-016 | 11 checks and state | AC-09 | signal-dev | T2 | High | T-013, T-014 | main | review | — |
| T-017 | Hourly report | FR-M21-02 | delivery-dev | T3 | Medium | T-012, T-014, T-016 | main | review | — |
| T-021 | MT5 read and stale block | AC-02 | data-dev | T2 | Medium | T-011 | main | review | — |
| T-022 | VPS compose | FR-M28-08 | devops-dev | T2 | High | T-010 | main | review | — |
| T-023 | One live report | FR-M21-02 | delivery-dev | T3 | Medium | T-017 | main | review | — |
| T-018 | Failure tests | AC-02 | test-dev | T2 | Medium | T-010, T-011, T-012 | main | review | — |
| T-020 | Data-status table | FR-M27-02 | db-dev | T1 | High | ADR-0004 | main | review | — |
| T-025 | Local hourly report | FR-M21-02 | delivery-dev | T3 | Medium | T-023 | feat/T-026-ci | review | — |
| T-026 | CI green | FR-M28-08 | devops-dev | T2 | Medium | none | feat/T-026-ci | review | — |
| T-027 | Ignore hourly seen file | FR-M28-08 | devops-dev | T2 | Medium | T-025 | feat/T-027-seen-file | review | — |
| T-028 | One real report attempt | FR-M21-02 | delivery-dev | T3 | Medium | T-025 | feat/T-027-seen-file | review | — |
| T-029 | Review four gates | AC-02 | reviewer | T1 | Medium | T-018, T-021, T-025 | feat/T-027-seen-file | review | — |
| T-030 | Core schema slice | DB-0002 | db-dev | T1 | High | T-020 | feat/T-030-core-schema | review | — |
| T-032 | Signal category check | DB-0002 | db-dev | T1 | High | T-030 | feat/T-030-core-schema | review | — |
| T-033 | Review schema PR | DB-0002 | reviewer | T1 | High | T-032 | feat/T-030-core-schema | review | — |
| T-034 | Ops remainder | DB-0003 | db-dev | T1 | High | T-032 | feat/T-034-ops-tables | review | 1 |
| T-035 | Market remainder | DB-0004 | db-dev | T1 | High | T-034 | feat/T-035-market | review | 2 |
| T-036 | Signal children | DB-0005 | db-dev | T1 | High | T-035 | feat/T-036-signal-children | review | 3 |
| T-037 | Analysis outputs | DB-0006 | db-dev | T1 | High | T-036 | feat/T-037-analysis | assigned | 4 |
| T-038 | News and macro extra | DB-0007 | db-dev | T1 | High | T-037 | feat/T-038-news-macro | queued | 5 |
| T-039 | Eval, perf, screenshots | DB-0008 | db-dev | T1 | High | T-038 | feat/T-039-eval-perf | queued | 6 |

## Decisions

| ID | Question | Decision | Date | Source |
| --- | --- | --- | --- | --- |
| D-15D | 17 weeks or 15 days? | Live assistant 25 Dec 2026. Paper 12 weeks after that. | 2026-12-16 | Product owner |
| D-FULL | When is the whole requirement set finished? | Live 25 Dec 2026. Remaining code by 28 Feb 2027. Paper 1 Mar–23 May 2027. Gate 5 review 1 Jun 2027. | 2026-12-16 | Product owner, tasks/PLAN-FULL.md |
| D-CODE | Write schema, macro, news, COT, four-model, and backtest by 25 Dec? | No. About 250–350 hours. Nine days hold about 110. Dates stay in PLAN-FULL. | 2026-12-16 | Hour count |
| D-Q4 | Scheduler? | Celery Beat for this cut. | 2026-12-15 | Project plan |
| D-ENUM | Enum storage? | text plus CHECK. No PostgreSQL ENUM type. | 2026-12-16 | Product owner, ADR-0004 |
| D-SWING | Fractal or ATR swings? | 5-bar fractal, 2 bars each side. Wilder ATR(14) is separate. | 2026-12-16 | Product owner, ADR-0003 |
| D-MT5 | Which login for the 18 Dec read? | Demo or investor, read-only. Terminal login is ready before T-021. No trading password. Do not paste it in chat or the repo. | 2026-12-16 | Product owner |
| D-40 | Can 40% of the full project be finished on 16 Dec? | No. Board rows are review, not done. Paper is 12 weeks. Schema through backtest stay on the PLAN-FULL dates. Today closes the 16 Dec row only. | 2026-12-16 | Hour count, tasks/PLAN-FULL.md |
| D-29 | What does 23–24 Dec fix? | The ruff format break. Merged as PR #19. No new module. | 2026-12-16 | Product owner, PR #19 |
| D-REVIEW | Is the review part complete? | Yes. Owner confirmed. T-025 through T-029 stay review until CI on main is confirmed green. | 2026-12-16 | Product owner |
| D-QUEUE | Can six schema slices run at once? | No. One Alembic chain. T-034 starts. T-035 through T-039 wait, each on the previous branch. | 2026-12-17 | AGENTS.md |

## Human gate

PR #18 and [PR #19](https://github.com/asifur-u/xauusd-system/pull/19) are merged. The owner says the review part is complete. T-025 through T-029 stay review, not done, until CI on main is confirmed green.

The terminal is running and the attached account is demo. `MT5_LOGIN`, `MT5_INVESTOR_PASSWORD`, `MT5_SERVER`, and the Telegram keys are in `.env`. Do not paste a password or token in chat. No VPS host name was given. One admin report already returned `sent=True`.

## Dispatch

T-036 is on `feat/T-036-signal-children` and stays review until its PR is merged and CI on main is green. Do not migrate the VPS. T-037 starts. T-038 and T-039 wait.

`@db-dev Do tasks/T-037-analysis-outputs.md. Branch feat/T-037-analysis from feat/T-036-signal-children. Model: T1.`
