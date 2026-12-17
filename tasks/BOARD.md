# Board

Updated 17 Dec 2026, 01:14 UTC+6. Live assistant 25 Dec 2026. Full plan: `tasks/PLAN-FULL.md`.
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
| T-030 | Core schema slice | DB-0002 | db-dev | T1 | High | T-020 | feat/T-030-core-schema | assigned | A |
| T-031 | Report price status | AC-02 | data-dev | T2 | Medium | T-021 | feat/T-031-price-status | assigned | A |
| T-046 | Fed documents | 4A | data-dev | T2 | Medium | none | main | review | — |
| T-047 | BLS releases | 4B | data-dev | T2 | Medium | T-045, T-046 | feat/T-047-bls-releases | review | A |
| T-048 | BEA releases | 4C | data-dev | T2 | Medium | T-047 | main | review | — |
| T-049 | CFTC gold COT | 4E | data-dev | T2 | Medium | T-048 | feat/T-049-cftc-cot | review | B |
| T-050 | CME futures | 4D | data-dev | T2 | High | none | none | skipped | — |
| T-051 | Claim tables | ADR-0009 | db-dev | T1 | High | none | feat/T-051-ai-claims | review | — |
| T-052 | Claim verifier tests | ADR-0009 | test-dev | T2 | High | T-051 | feat/T-052-claim-tests | review | — |
| T-053 | Claim verifier | ADR-0009 | ai-dev | T1 | High | T-052 | feat/T-053-claim-verifier | review | — |
| T-055 | Hash and reveal tests | ADR-0009 | test-dev | T2 | High | T-053 | feat/T-055-hash-reveal-tests | review | A |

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
| D-SCHEMA | Start the pasted database design? | Yes, tables only. Migration 0002 is the first slice. Text plus CHECK. No collectors, vote procedure, or backtest engine. | 2026-12-17 | Product owner paste |

## Human gate

PR #18 and [PR #19](https://github.com/asifur-u/xauusd-system/pull/19) are merged. The owner says the review part is complete. T-025 through T-029 stay review, not done, until CI on main is confirmed green.

The terminal is running and the attached account is demo. `MT5_LOGIN`, `MT5_INVESTOR_PASSWORD`, `MT5_SERVER`, and the Telegram keys are in `.env`. Do not paste a password or token in chat. VPS host is `13.140.207.69`. Do not touch the other projects on that box. Do not apply a migration there until T-030 is merged and you ask. One admin report already returned `sent=True`.

## Dispatch

`@data-dev Do tasks/T-047-bls-releases.md. Branch feat/T-047-bls-releases from origin/main. Model: T2.` Rebase onto current main. No key stores no number. Do not merge.

`@test-dev Do tasks/T-055-hash-reveal-tests.md. Branch feat/T-055-hash-reveal-tests from feat/T-053-claim-verifier. Model: T2.` Tests only. Do not edit the verifier. Do not merge.

Third slot not opened. DXY needs the MT5 symbol. No CHOSEN entry rule. T-050 stays skipped.
