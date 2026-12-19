# Board

[T-104 · Progress ledger](T-104-multi-asset-plan.md#progress-ledger) — one record for the 40 delivery packages and 12 assets. This board assigns tickets; it is not a second progress estimate.

Updated 19 Dec 2026. Gate plan: `tasks/PLAN-FULL.md`. Owner skipped calendar dates. Sprint labels are work cuts, not live dates. `done` only after you confirm a merged PR and green CI. Coded-on-main stays `review`. Plan tab: `dashboard/plan.json`.

## Today (PM)

Stage 1 `NO TRADE`. Sequential (D-SEQ). T-111 HOME gate in review (High). MFA vendor unnamed. Next: DATA. T-106 paused. `done` only after merge + green CI + owner confirm. No trading permission.

## Active and leftover rows

| ID | Title | FR/AC | Agent | Model tier | Risk tier | Depends on | Branch | Status | Parallel group |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T-030 | Core schema slice | DB-0002 | db-dev | T1 | High | T-020 | feat/T-030-core-schema | assigned | — |
| T-031 | Report price status | AC-02 | data-dev | T2 | Medium | T-021 | feat/T-031-price-status | assigned | — |
| T-050 | CME futures | 4D | data-dev | T2 | High | none | none | skipped | — |
| T-104 | Twelve-asset completion plan | AC-01–24 | pm | T1 | Medium | ADR-0012, T-062, T-085 | feat/T-104-multi-asset-plan | assigned | PM |
| T-105 | Private login, five independent reports, Control Room and Telegram | AC-08–18, AC-22–24 | pm | T1 | High | T-104, ADR-0007, ADR-0009 | feat/T-105-private-control-room | todo | Contract |
| T-106 | One-click decision explanation and outcome comparison | AC-18–19 | delivery-dev | T3 | Medium | T-084, T-105 | feat/T-106-decision-details | assigned | DESK |
| T-062 | Export requirements.md + plan.md | START_HERE | docs-dev | T3 | Medium | none | main | review | I |
| T-066 | CHOSEN rule C | AC-12 | signal-dev | T1 | High | T-064 | feat/T-066-r1-verify | review | E |
| T-067 | Asset config blank ticks | FR-M16-01 | risk-dev | T1 | High | T-015 | feat/T-067-metal-specs | review | C |
| T-068 | Silver MT5 XAGUSD | ADR-0012 | data-dev | T2 | Medium | T-021 | main | review | B |
| T-069 | Crypto candles unnamed exchange | ADR-0012 | data-dev | T2 | Medium | T-065 | main | review | C |
| T-070 | GRAM fail-closed | ADR-0012 | data-dev | T2 | High | T-069 | main | review | Wait |
| T-071 | PDH/PDL/PWH/PWL; BOS/CHoCH/FVG unnamed | FR-M12 | signal-dev | T2 | High | T-013 | main | review | J |
| T-072 | Calendar 24h/48h/7d injected | AC-03 | data-dev | T2 | Medium | T-062 | main | review | J |
| T-073 | News fail-closed until licence | AC-03 | data-dev | T2 | High | T-062 | main | review | Wait |
| T-074 | Instant alert | AC-16 | delivery-dev | T3 | Medium | T-012 | main | review | K |
| T-075 | Cancellation alert | AC-17 | delivery-dev | T3 | Medium | T-074 | main | review | K |
| T-076 | Live desk shell | AC-18 | delivery-dev | T3 | Medium | T-019 | main | review | — |
| T-077 | DST / API-down / restore | AC-22 | test-dev | T2 | Medium | T-018 | main | review | D |
| T-078 | SMOKE TEST 7 days | AC-21 | test-dev | T2 | High | T-064 | main | review | D |
| T-079 | 12-week paper plan | AC-21 | planner | T1 | High | T-066 | feat/T-079-paper-12w | blocked | Stage2 |
| T-080 | Analyst runner (first four) | ADR-0013 | ai-dev | T1 | High | T-040, T-051, T-052, T-053, T-055 | main | review | F |
| T-081 | Chief Analyst | ADR-0013 | ai-dev | T1 | High | T-080 | main | review | G |
| T-082 | Model vs Rule C | ADR-0007 | signal-dev | T2 | High | T-066, T-080 | main | review | G |
| T-083 | Scorecard tables | ADR-0013 | db-dev | T1 | High | T-051 | main | review | F |
| T-084 | Control Room page | AC-18 | delivery-dev | T3 | Medium | T-076, T-081 | main | review | H |
| T-085 | Desk Plan tab | AC-18 | delivery-dev | T3 | Medium | T-084 | main | review | I |
| T-086 | Dollar/yield last-vs-prior | §10 | signal-dev | T2 | Medium | T-058 | main | review | L |
| T-087 | AI daily cost cap | Sprint3 | ai-dev | T1 | High | T-040 | main | review | L |
| T-088 | COT net + 3y/5y percentile | §11 | data-dev | T2 | Medium | T-049 | main | review | M |
| T-089 | Session Asia/London/NY | §16 | signal-dev | T2 | Medium | T-062 | feat/T-089-session-clocks | review | NOW |
| T-090 | Actual vs forecast + revision | §8 | data-dev | T2 | Medium | T-047 | main | review | M |
| T-091 | Fundamental bias + macro regime | §7 §9 | ai-dev | T1 | High | T-080 | main | review | N |
| T-092 | Quant HV / return dist | §15 | signal-dev | T2 | Medium | T-064 | main | review | N |
| T-094 | FX pairs EURUSD… from MT5 | §4G | data-dev | T2 | Medium | T-058 | feat/T-094-fx-pairs | assigned | FEED |
| T-095 | MT5 volume approximate | Sprint4 | data-dev | T2 | Medium | T-021 | main | review | O |
| T-096 | Losing-streak risk cut | Sprint4 | risk-dev | T1 | High | T-015 | feat/T-096-risk-cut | review | NOW |
| T-097 | 10 trader lenses checklist | §2 | ai-dev | T1 | High | T-080 | main | review | P |
| T-098 | Consensus 3 of 4 logged | Sprint5 | ai-dev | T1 | High | T-080 | feat/T-098-consensus | assigned | AI |
| T-099 | Journal /took /skipped | Sprint6 | delivery-dev | T3 | Medium | T-012 | feat/T-099-journal | assigned | NEXT |
| T-100 | Hourly report English | Sprint6 | delivery-dev | T3 | Medium | T-017 | feat/T-100-bn-en | assigned | NEXT |
| T-101 | Performance engine INSUFFICIENT | §28 | signal-dev | T2 | High | T-064 | feat/T-101-performance | assigned | NEXT |
| T-102 | Lean Home desk | AC-18 | delivery-dev | T3 | Medium | T-076, T-084 | feat/T-102-desk-home | assigned | S1 |
| T-103 | MT5 server time and MARKET CLOSED | AC-02, AC-22 | data-dev | T2 | Medium | T-067, T-021 | feat/T-103-mt5-server-time | review | NOW |
| T-107 | Schema chain and isolated restore rehearsal | DB-0002 | db-dev | T1 | High | T-030, T-104 | feat/T-107-db-rehearsal | review | DB |
| T-108 | Read-only metal feed batch | AC-02 | data-dev | T2 | Medium | T-103, T-107 | feat/T-108-feed-batch | review | FEED |
| T-109 | Append-only market snapshot | AC-01 | db-dev | T1 | High | T-108 | feat/T-109-snapshot | review | SNAP |
| T-110 | Macro batch releases and calendar windows | AC-03 | data-dev | T2 | Medium | T-109, T-072 | feat/T-110-macro-batch | review | MAC |
| T-111 | Private Home gate before T-102 preview | AC-18 | devops-dev | T2 | High | T-105, T-102, T-109 | feat/T-111-home-gate | review | HOME |

Older rows T-000–T-061, T-063–T-065 on `main` stay `review` (CI unconfirmed). Not repeated here.

## Unused numbers

| ID | Why |
| --- | --- |
| T-042 | Unused. Work merged PR #31. |
| T-043 | Unused. Work merged PR #32. |
| T-054 | Unused. Hash/reveal continued as T-055. |
| T-061 | Unused. Not on `origin/main`. |
| T-093 | Unused. FVG/S/D stays on T-071 fail-closed. |

## Decisions

| ID | Question | Decision | Date | Source |
| --- | --- | --- | --- | --- |
| D-GATES | What replaced the dates? | Gates in `tasks/PLAN-FULL.md`. Stage 1 analysis only. 7-day = SMOKE TEST. | 2026-12-18 | Product owner |
| D-UNIV | Live v1? | XAUUSD+XAGUSD. Watchlist research-only. ADR-0012. | 2026-12-18 | Product owner |
| D-CHOSEN | Entry rule? | Candidate C. ADX(14) H1 `P: 20`. | 2026-12-19 | asifur-u, strategy-v1 §6 |
| D-PANEL | Analyst panel? | Historical four-model design, ADR-0013. See D-PANEL5 for new target. | 2026-12-19 | Product owner |
| D-DEC25 | Full spec by 25 Dec? | No. Stretch only. Not live BUY/SELL. | 2026-12-19 | Product owner |
| D-S6CUT | Finish Sprint 0–6 by next day? | Fail-closed code only. Dates skipped. Session clocks and streak defaults supplied; see T-104 packages 089 and 096. D-VOTE applies. No BUY/SELL. | 2026-12-19 | Product owner |
| D-VOTE | Four-model vote? | 3 of 4 applies only to the legacy panel. No new vote rule for five. | 2026-12-19 | Owner plan paste Sprint 5 |
| D-S1AI | Stage 1 analyst panel? | T-080–T-084 + T-102 Home. Provider list superseded by D-PANEL5. EXTERNAL UNVERIFIED cannot gate. DISAGREES WITH RULE. Human line-by-line. Do not merge. | 2026-12-19 | Product owner paste |
| D-PANEL5 | New target? | [T-105](T-105-private-control-room.md): owner login, five independent analysts, no peer access, separate aggregate-only Chief after all valid, Control Room code verdict and private hourly Telegram. AI veto/comment only. No trading authorization. | 2026-12-19 | Owner request; implementation pending |
| D-DXY | Dollar index symbol? | `DXY`. Feed only. | 2026-12-18 | ADR-0011 |
| D-LANG | Report language? | English only: A–J, Telegram digest, Control Room, AI reports. No Bengali product copy. | 2026-12-19 | Product owner |
| D-SEQ | Dispatch style? | One implementation at a time. Next starts after review/blocked. done = merged PR + green CI + owner confirm. | 2026-12-19 | Product owner |

## Human gate

High-tier: you review line by line. Reviewer is a different model. Do not mark `done` until CI green. T-080, T-081, T-082, T-083 are High. T-084 and T-102 are T3. Do not merge any of them. T-050 skipped. T-030 and T-031 stay assigned. No VPS migrate until you ask.

## Batches (max 2)

| Batch | Tasks | Notes |
| --- | --- | --- |
| L–P | T-086–088, T-090–092, T-095, T-097 | Components on main; verify integration. |
| NOW | T-089 then T-096 | Sequential. T-089 doing in `wt-T-089-run`. |
| NEXT | T-066, T-067 | Compare R1 tests and verify metal specs. Broker time follows T-067. |
| Later | T-094, T-098, T-099–101 | Follow FEED, AI, REPORT and LOG dependencies. Serialize delivery changes. |
| Wait | T-079 | Per-asset Stage 2 and smoke proof. |
| Stay | T-030, T-031, T-050 | assigned / skipped as written. |
| S1 | T-102 | Lean Home. After T-084. Delivery only. |
| F/G/H | T-080–T-084 | On main. Human review. Do not merge. |

## Dispatch

Follow [T-104 dispatch](T-104-multi-asset-plan.md#dispatch-and-stop-conditions).
Active worktree: `C:/projects/wt-T-089-run`. Keep `wt-T-089` as draft only. No duplicate dispatch.
