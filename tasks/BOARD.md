# Board

Updated 19 Dec 2026. Gate plan: `tasks/PLAN-FULL.md`. 25 Dec is a stretch target, not live trading. `done` only after you confirm a merged PR and green CI. Coded-on-main stays `review`.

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
| T-025 | Local hourly report | FR-M21-02 | delivery-dev | T3 | Medium | T-023 | main | review | — |
| T-026 | CI green | FR-M28-08 | devops-dev | T2 | Medium | none | main | review | — |
| T-027 | Ignore hourly seen file | FR-M28-08 | devops-dev | T2 | Medium | T-025 | main | review | — |
| T-028 | One real report attempt | FR-M21-02 | delivery-dev | T3 | Medium | T-025 | main | review | — |
| T-029 | Review four gates | AC-02 | reviewer | T1 | Medium | T-018, T-021, T-025 | main | review | — |
| T-030 | Core schema slice | DB-0002 | db-dev | T1 | High | T-020 | feat/T-030-core-schema | assigned | A |
| T-031 | Report price status | AC-02 | data-dev | T2 | Medium | T-021 | feat/T-031-price-status | assigned | A |
| T-032 | Category CHECK | AC-07 | db-dev | T1 | High | T-030 | main | review | — |
| T-033 | Schema review | DB-0002 | reviewer | T1 | High | T-030 | main | review | — |
| T-034 | Ops tables 0003 | DB-0002 | db-dev | T1 | High | T-030 | main | review | — |
| T-035 | Market tables 0004 | DB-0002 | db-dev | T1 | High | T-034 | main | review | — |
| T-036 | Signal children 0005 | DB-0002 | db-dev | T1 | High | T-035 | main | review | — |
| T-037 | Analysis outputs 0006 | DB-0002 | db-dev | T1 | High | T-036 | main | review | — |
| T-038 | News/macro extra 0007 | DB-0002 | db-dev | T1 | High | T-037 | main | review | — |
| T-039 | Eval/perf 0008 | DB-0002 | db-dev | T1 | High | T-038 | main | review | — |
| T-040 | Model key gate | ADR-0007 | ai-dev | T1 | High | none | main | review | — |
| T-041 | Feed gate | AC-22 | data-dev | T2 | Medium | T-040 | main | review | — |
| T-044 | Yield sync | 4A | data-dev | T2 | Medium | T-043 | main | review | — |
| T-045 | FRED macro | 4A | data-dev | T2 | Medium | T-044 | main | review | — |
| T-046 | Fed documents | 4A | data-dev | T2 | Medium | none | main | review | — |
| T-047 | BLS releases | 4B | data-dev | T2 | Medium | T-045, T-046 | main | review | — |
| T-048 | BEA releases | 4C | data-dev | T2 | Medium | T-047 | main | review | — |
| T-049 | CFTC gold COT | 4E | data-dev | T2 | Medium | T-048 | main | review | — |
| T-050 | CME futures | 4D | data-dev | T2 | High | none | none | skipped | — |
| T-051 | Claim tables | ADR-0009 | db-dev | T1 | High | none | main | review | — |
| T-052 | Claim verifier tests | ADR-0009 | test-dev | T2 | High | T-051 | main | review | — |
| T-053 | Claim verifier | ADR-0009 | ai-dev | T1 | High | T-052 | main | review | — |
| T-055 | Hash and reveal tests | ADR-0009 | test-dev | T2 | High | T-053 | main | review | — |
| T-056 | HTF bias vote | strategy-v1 | signal-dev | T2 | High | none | main | review | — |
| T-057 | Hourly Celery Beat | FR-M21-02 | devops-dev | T2 | Medium | T-025 | main | review | — |
| T-058 | DXY from MT5 | ADR-0011 | data-dev | T2 | Medium | T-021 | main | review | — |
| T-059 | DXY on hourly report | ADR-0011 | delivery-dev | T3 | Medium | T-058 | main | review | — |
| T-060 | DXY feed status | ADR-0011 | data-dev | T2 | Medium | T-058 | main | review | — |
| T-062 | Export requirements.md + plan.md | START_HERE | docs-dev | T3 | Medium | none | feat/T-062-export-specs | assigned | I |
| T-063 | Backtest engine tests | AC-20 | test-dev | T2 | High | none | main | review | A |
| T-064 | Backtest engine | AC-20 | signal-dev | T2 | High | T-063 | main | review | B |
| T-065 | History Parquet MT5+BTC/ETH | ADR-0012 | data-dev | T2 | Medium | T-021 | main | review | A |
| T-066 | CHOSEN rule C | AC-12 | signal-dev | T1 | High | T-064, #55 | main | review | E |
| T-067 | Asset config / lot | FR-M16-01 | risk-dev | T1 | High | T-015 | feat/T-067-asset-config | blocked | OWNER |
| T-068 | Silver MT5 XAGUSD | ADR-0012 | data-dev | T2 | Medium | T-021 | main | review | B |
| T-069 | Crypto candles BTC/ETH | ADR-0012 | data-dev | T2 | Medium | T-065 | feat/T-069-crypto-candles | blocked | OWNER |
| T-070 | GRAM DEX collector | ADR-0012 | data-dev | T2 | High | T-069 | feat/T-070-gram-dex | blocked | OWNER |
| T-071 | BOS CHoCH FVG PDH/PDL/PWH/PWL | FR-M12 | signal-dev | T2 | High | T-013, T-062 | feat/T-071-structure-bos | blocked | SPEC |
| T-072 | Economic calendar | AC-03 | data-dev | T2 | Medium | T-062 | feat/T-072-calendar | blocked | SPEC |
| T-073 | News headlines, licence first | AC-03 | data-dev | T2 | High | T-062 | feat/T-073-news-licence | blocked | SPEC |
| T-074 | Instant alert | AC-16 | delivery-dev | T3 | Medium | T-012, T-062 | feat/T-074-instant-alert | blocked | SPEC |
| T-075 | Cancellation alert | AC-17 | delivery-dev | T3 | Medium | T-074, T-066 | feat/T-075-cancel-alert | blocked | SPEC |
| T-076 | Live desk | AC-18 | delivery-dev | T3 | Medium | T-019, T-062 | main | review | SPEC |
| T-077 | DST, API-down, restore tests | AC-22 | test-dev | T2 | Medium | T-018 | main | review | D |
| T-078 | SMOKE TEST 7 days | AC-21 | test-dev | T2 | High | T-064 | main | review | D |
| T-079 | 12-week paper plan | AC-21 | planner | T1 | High | T-066, T-064 | feat/T-079-paper-12w | blocked | Stage2 |
| T-080 | Analyst runner (4 models) | ADR-0013 | ai-dev | T1 | High | T-040, T-053, T-055 | main | review | F |
| T-081 | Chief Analyst | ADR-0013 | ai-dev | T1 | High | T-080 | main | review | G |
| T-082 | Model vs Rule C | ADR-0007 | signal-dev | T2 | High | T-066, T-080 | main | review | G |
| T-083 | Scorecard tables | ADR-0013 | db-dev | T1 | High | T-051 | main | review | F |
| T-084 | Control Room page | AC-18 | delivery-dev | T3 | Medium | T-076, T-081 | main | review | H |
| T-085 | Desk Plan tab | AC-18 | delivery-dev | T3 | Medium | T-084 | feat/T-085-plan-tab | assigned | I |

## Unused numbers

| ID | Why |
| --- | --- |
| T-042 | Unused. No task file. Work merged PR #31 `feat/T-042-fred-yields`. |
| T-043 | Unused. No task file. Work merged PR #32 `feat/T-043-yield-store`. |
| T-054 | Unused. No task file. Hash/reveal continued as T-055. |
| T-061 | Unused. No task file. `feat/T-061-yields-feed-status` is not on `origin/main`. |

## Decisions

| ID | Question | Decision | Date | Source |
| --- | --- | --- | --- | --- |
| D-15D | 17 weeks or 15 days? | **Superseded 18 Dec 2026.** Reason: owner dropped calendar dates; go live when each gate passes. See D-GATES. | 2026-12-16 | Product owner |
| D-FULL | When is the whole requirement set finished? | **Superseded 18 Dec 2026.** Reason: no fixed dates; gates in `tasks/PLAN-FULL.md`. Paper is 12 weeks after Stage 2, not a calendar. | 2026-12-16 | Product owner |
| D-GATES | What replaced the dates? | Gates: Data, Report (48h dry run), Risk, Server, Security, Strategy (CHOSEN + backtest PASSED), Paper (12 weeks). Real money is a separate owner decision. Stage 1 analysis only. Stage 2 BUY/SELL per asset after PASSED. 7-day run = SMOKE TEST only. | 2026-12-18 | Product owner |
| D-UNIV | What is live v1? | XAUUSD and XAGUSD. Watchlist BTC ETH SOL BNB HYPE BCH LTC XRP UNI GRAM research-only. No BUY/SELL until own strategy, config, costs, backtest PASSED. Phases: 1 gold/silver/BTC/ETH; 2 SOL/BNB/XRP/LTC/BCH/UNI; 3 HYPE/GRAM. ADR-0012. | 2026-12-18 | Product owner, ADR-0012 |
| D-CODE | Write schema, macro, news, COT, four-model, and backtest by 25 Dec? | No. Dates were in PLAN-FULL; those dates are superseded. Work follows gates. | 2026-12-16 | Hour count |
| D-Q4 | Scheduler? | Celery Beat for this cut. | 2026-12-15 | Project plan |
| D-ENUM | Enum storage? | text plus CHECK. No PostgreSQL ENUM type. | 2026-12-16 | Product owner, ADR-0004 |
| D-SWING | Fractal or ATR swings? | 5-bar fractal, 2 bars each side. Wilder ATR(14) is separate. | 2026-12-16 | Product owner, ADR-0003 |
| D-MT5 | Which login for the read? | Demo or investor, read-only. No trading password. Do not paste it in chat or the repo. | 2026-12-16 | Product owner |
| D-40 | Can 40% of the full project be finished on 16 Dec? | No. Board rows are review, not done. Paper is 12 weeks after Stage 2. | 2026-12-16 | Hour count |
| D-29 | What does 23–24 Dec fix? | The ruff format break. Merged as PR #19. No new module. | 2026-12-16 | Product owner, PR #19 |
| D-REVIEW | Is the review part complete? | Yes. Owner confirmed. Rows stay review until CI on main is confirmed green. | 2026-12-16 | Product owner |
| D-SCHEMA | Start the pasted database design? | Yes, tables only. Migration 0002 is the first slice. Text plus CHECK. No collectors, vote procedure, or backtest engine. | 2026-12-17 | Product owner paste |
| D-DXY | What is the MT5 dollar-index symbol? | `DXY`. Feed only. Not a trade. Missing tick is DATA UNAVAILABLE. | 2026-12-18 | Product owner, ADR-0011 |
| D-CHOSEN | Which entry rule? | Candidate C (trend pullback). `P:` frozen as in sections 4 and 1. ADX(14) H1 `P: 20`. Date 2026-12-19. Owner asifur-u. PR #55. | 2026-12-19 | Product owner, docs/strategy-v1.md §6 |
| D-PANEL | Analyst panel? | First four: ChatGPT, Gemini, Claude, DeepSeek. Grok/Mistral/Qwen later. Isolated, hash+reveal, EXTERNAL UNVERIFIED research cannot gate. Chief veto/downgrade only. Model levels are opinion (DISAGREES WITH RULE). Vote weight only by a logged rule. ADR-0013. | 2026-12-19 | Product owner, ADR-0013 |
| D-DEC25 | Finish the full spec by 25 Dec 2026? | No. Stretch only: T-062, T-085, then T-071/072/074/075 if specs exist. Owner still names ticks, exchange, GRAM, news licence, vote formula. No BUY/SELL. Paper stays 12 weeks after Stage 2. | 2026-12-19 | Product owner |

## Human gate

Every **High**-tier task: you review line by line before merge. A reviewer on a **different model** reviews every PR. Do not mark `done` until you confirm CI green. T-050 stays skipped. T-030 and T-031 stay assigned as written. Do not apply VPS migrations until you ask after T-030.

## Batches (max 2 agents, own branch/worktree, different files)

| Batch | Tasks | Notes |
| --- | --- | --- |
| A | T-063, T-065 | First dispatch. test-dev + data-dev. |
| B | T-064, T-068 | After T-063. Engine High = human gate. Silver vs engine files differ. |
| C | T-067, T-069 | After T-065. T-067 High = human gate. |
| D | T-077, T-078 | Landed on main (#52, #53). Review until CI confirmed. |
| E | T-066 | CHOSEN C. High human gate. |
| F | T-080, T-083 | Analyst runner + scorecard. Different packages. Both High. |
| G | T-081, T-082 | After T-080 and T-066. |
| H | T-084 | Landed on main (#63). |
| I | T-062, T-085 | 19 Dec. Owner paste is the spec source. Plan tab. |
| J | T-071, T-072 | After T-062. |
| K | T-074, T-075 | After T-062. |
| Wait | T-067, T-069, T-070, T-073, T-079 | OWNER, licence, or Stage 2. |

## Dispatch

`@docs-dev Do tasks/T-062-export-specs.md. Branch feat/T-062-export-specs from origin/main. Worktree ../wt-T-062. Copy the owner mission+plan paste into docs/requirements.md and docs/plan.md. Do not invent FR text. No secrets. Do not merge.`

`@delivery-dev Do tasks/T-085-plan-tab.md. Branch feat/T-085-plan-tab from origin/main. Worktree ../wt-T-085. Plan tab + dashboard/plan.json from BOARD. No GitHub token. No order. Short report. Do not merge.`

Max 2. T-030 and T-031 stay assigned, not in this pair. Reviewer is a different model. You review every High PR line by line. Do not merge.
