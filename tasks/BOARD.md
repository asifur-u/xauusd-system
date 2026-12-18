# Board

Updated 19 Dec 2026. Gate plan: `tasks/PLAN-FULL.md`. Owner skipped calendar dates. Sprint labels are work cuts, not live dates. `done` only after you confirm a merged PR and green CI. Coded-on-main stays `review`. Plan tab: `dashboard/plan.json`.

## Today (PM)

Cut: **Sprint 0–6 fail-closed code**. Stage 1 `NO TRADE`. Max 2 agents, own worktree, different packages. Open PRs: [#74](https://github.com/asifur-u/xauusd-system/pull/74) T-086, [#75](https://github.com/asifur-u/xauusd-system/pull/75) T-087. Merge those, then batch M. T-030 and T-031 stay assigned. T-050 skipped. T-079 Stage 2.

## Sprint coverage (dates skipped)

| Sprint | ~coded | Status | Remaining on this cut |
| --- | --- | --- | --- |
| 0 kickoff | 90% | review | ticks, legal, 50-headline labels (owner) |
| 1 data foundation | 85% | review | Windows VPS collector; live news RSS |
| 2 data + Gate 1 | 65% | review | FX pairs T-094; news class needs licence; Gate 1 7-day live is yours |
| 3 analysis | 25% | in flight | T-086 open; T-088 COT%; T-089 session; T-090 actual vs forecast; T-091 bias/regime; T-092 quant; FVG/S/D still unnamed (T-071 fail-closed) |
| 4 signal core | 70% | review | T-087 cap open; T-095 volume approx; T-096 losing-streak % |
| 5 validation | 55% | review | T-097 10 lenses; T-098 3-of-4 consensus; 50–100 eval (you label) |
| 6 Telegram Gate 3 | 50% | review | T-099 /took /skipped; T-100 BN+EN; T-101 performance engine; 48h dry run is yours |
| 7 dashboard | 25% | after S6 | Streamlit / live DB desk |
| 8 harden + paper | 40% / 0% | after S6 | Gate 4; T-079 |

v1 code on main ~40%. No gate passed.

## Active and leftover rows

| ID | Title | FR/AC | Agent | Model tier | Risk tier | Depends on | Branch | Status | Parallel group |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T-030 | Core schema slice | DB-0002 | db-dev | T1 | High | T-020 | feat/T-030-core-schema | assigned | — |
| T-031 | Report price status | AC-02 | data-dev | T2 | Medium | T-021 | feat/T-031-price-status | assigned | — |
| T-050 | CME futures | 4D | data-dev | T2 | High | none | none | skipped | — |
| T-062 | Export requirements.md + plan.md | START_HERE | docs-dev | T3 | Medium | none | main | review | I |
| T-066 | CHOSEN rule C | AC-12 | signal-dev | T1 | High | T-064 | main | review | E |
| T-067 | Asset config blank ticks | FR-M16-01 | risk-dev | T1 | High | T-015 | main | review | C |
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
| T-080 | Analyst runner | ADR-0013 | ai-dev | T1 | High | T-040 | main | review | F |
| T-081 | Chief Analyst | ADR-0013 | ai-dev | T1 | High | T-080 | main | review | G |
| T-082 | Model vs Rule C | ADR-0007 | signal-dev | T2 | High | T-066 | main | review | G |
| T-083 | Scorecard tables | ADR-0013 | db-dev | T1 | High | T-051 | main | review | F |
| T-084 | Control Room page | AC-18 | delivery-dev | T3 | Medium | T-076 | main | review | H |
| T-085 | Desk Plan tab | AC-18 | delivery-dev | T3 | Medium | T-084 | main | review | I |
| T-086 | Dollar/yield last-vs-prior | §10 | signal-dev | T2 | Medium | T-058 | feat/T-086-dollar-yield | assigned | L |
| T-087 | AI daily cost cap | Sprint3 | ai-dev | T1 | High | T-040 | feat/T-087-cost-guard | assigned | L |
| T-088 | COT net + 3y/5y percentile | §11 | data-dev | T2 | Medium | T-049 | feat/T-088-cot-percentile | assigned | M |
| T-089 | Session Asia/London/NY | §16 | signal-dev | T2 | Medium | T-062 | feat/T-089-sessions | blocked | OWNER |
| T-090 | Actual vs forecast + revision | §8 | data-dev | T2 | Medium | T-047 | feat/T-090-surprise | assigned | M |
| T-091 | Fundamental bias + macro regime | §7 §9 | ai-dev | T1 | High | T-080 | feat/T-091-bias-regime | assigned | N |
| T-092 | Quant HV / return dist | §15 | signal-dev | T2 | Medium | T-064 | feat/T-092-quant | assigned | N |
| T-094 | FX pairs EURUSD… from MT5 | §4G | data-dev | T2 | Medium | T-058 | feat/T-094-fx-pairs | assigned | O |
| T-095 | MT5 volume approximate | Sprint4 | data-dev | T2 | Medium | T-021 | feat/T-095-volume-approx | assigned | O |
| T-096 | Losing-streak risk cut | Sprint4 | risk-dev | T1 | High | T-015 | feat/T-096-streak | blocked | OWNER |
| T-097 | 10 trader lenses checklist | §2 | ai-dev | T1 | High | T-080 | feat/T-097-lenses | assigned | P |
| T-098 | Consensus 3 of 4 logged | Sprint5 | ai-dev | T1 | High | T-080 | feat/T-098-consensus | assigned | P |
| T-099 | Journal /took /skipped | Sprint6 | delivery-dev | T3 | Medium | T-012 | feat/T-099-journal | assigned | Q |
| T-100 | Hourly report BN + EN | Sprint6 | delivery-dev | T3 | Medium | T-017 | feat/T-100-bn-en | assigned | Q |
| T-101 | Performance engine INSUFFICIENT | §28 | signal-dev | T2 | High | T-064 | feat/T-101-performance | assigned | R |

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
| D-PANEL | Analyst panel? | First four + Chief veto. Stance opinion. ADR-0013. | 2026-12-19 | Product owner |
| D-DEC25 | Full spec by 25 Dec? | No. Stretch only. Not live BUY/SELL. | 2026-12-19 | Product owner |
| D-S6CUT | Finish Sprint 0–6 by next day? | Fail-closed code only. Skip sprint calendar dates. Unnamed session hours and streak % stay blocked. 3-of-4 consensus is the logged vote rule (D-VOTE). No BUY/SELL. | 2026-12-19 | Product owner |
| D-VOTE | Four-model vote? | 3 of 4 same stance; opposing evidence in the report. Code still does not emit BUY/SELL. High human gate. | 2026-12-19 | Owner plan paste Sprint 5 |
| D-DXY | Dollar index symbol? | `DXY`. Feed only. | 2026-12-18 | ADR-0011 |

## Human gate

High-tier: you review line by line. Reviewer is a different model. Do not mark `done` until CI green. T-050 skipped. T-030 and T-031 stay assigned. No VPS migrate until you ask.

## Batches (max 2)

| Batch | Tasks | Notes |
| --- | --- | --- |
| L | T-086, T-087 | Open #74 #75. Merge first. |
| M | T-088, T-090 | COT percentile + actual vs forecast. data-dev vs analysis files. |
| N | T-091, T-092 | bias/regime (ai) + quant (signals). Both High-ish; T-091 High. |
| O | T-094, T-095 | FX pairs + volume approx. Both data: **not parallel**. After M. |
| P | T-097, T-098 | lenses + consensus. Both ai: **not parallel**. |
| Q | T-099, T-100 | journal + BN/EN. Both delivery: **not parallel**. |
| R | T-101 | performance engine. High. |
| Wait | T-089, T-096, T-079 | session clocks, streak %, Stage 2. |
| Stay | T-030, T-031, T-050 | assigned / skipped as written. |

## Dispatch

After #74 and #75 merge:

`@data-dev Do T-088 COT net and 3y/5y percentile from stored weekly rows. Branch feat/T-088-cot-percentile. Worktree ../wt-T-088. Missing history = DATA UNAVAILABLE. Not live order flow. No order. Do not merge.`

`@data-dev Do T-090 actual vs forecast + revision known_at from BLS/BEA injected fields. Branch feat/T-090-surprise. Worktree ../wt-T-090. Missing print = DATA UNAVAILABLE. No order. Do not merge.`

If those share `src/xauusd/data`, run **one after the other**, not two agents. Swap T-090 to `src/xauusd/analysis` if you split files. Max 2. No two on `main`.
