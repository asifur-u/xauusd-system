# T-104 — Twelve-asset desk and system completion plan

## Goal
One watchlist for twelve instruments. Use one immutable snapshot for Home, reports and history.
Planning only: no permission to activate feeds, issue signals or deploy.

## FR/AC ids
AC-01–24; ADR-0012, ADR-0013; requirements §§3, 17–35. Review after each integration batch.

## Doc anchors
[Universe](../docs/adr/0012-universe.md) · [Requirements](../docs/requirements.md) ·
[Gate order](PLAN-FULL.md) · [Strategy §5](../docs/strategy-v1.md) ·
[Checklist](CHECKLIST.md) · [Board](BOARD.md).

## Owner | Model tier | Risk tier
pm | T1 | Medium (planning). Risk, strategy, validation, security and database changes require High review.

## Depends on | Branch
ADR-0012, T-062, T-085 | `feat/T-104-multi-asset-plan`

## Files allowed to touch
This plan, [T-105 acceptance contract](T-105-private-control-room.md), the Board, Index, planning handoff, PM instructions and status projections
in PLAN-FULL and the desk Plan tab. No trading logic changes.

## Progress ledger
Count these **40 remaining packages** once. Each row: key, state, evidence, next action.
`local` = draft, `partial` = component only, `input` = owner decision, `queued` = waiting.
`review` awaits acceptance; `accepted` requires confirmed evidence. See package tests below.

```text
T104 | 2026-12-19 | c21a460
PM | local | wt-pm-panel + T-104 | Reconcile nine files and ticket IDs
089 | review | wt-T-089-run 14 tests, ruff clean | Human merge + green CI; then T-096
096 | review | wt-T-096-run 10 tests, ruff clean | High human line-by-line; then T-066
066 | review | wt-T-066-run 21 tests, ruff clean | High human line-by-line; then T-067
067 | review | wt-T-067-run 23 tests, ruff clean | High human line-by-line; then T-103
103 | review | wt-T-103-run 40 tests, ruff clean | Human merge + CI; then DB
DB | review | wt-T-107-run 17 tests, ruff clean | High human review; no VPS; then FEED
FEED | review | wt-T-108-run 10 tests | Human merge; live open-session samples still unproven; then SNAP
SNAP | review | wt-T-109-run 8 tests | High human review; persist to 0002 still later; then MAC
MAC | review | wt-T-110-run 13 tests | Human merge; no calendar vendor; then HOME
HOME | review | wt-T-111-run 11 tests | High human review; MFA unnamed; then DATA
DATA | queued | FEED + MAC + HOME | Record seven days of data quality
NEWS | input | Licence-dependent collector | Approve source and labels
AN | partial | Analysis modules | Bind verified snapshot and test conflicts
RULE | partial | Rule C and checks | Replay invalidation and score boundaries
AI | partial | Legacy panel only | T-105 five sealed reports and independent Chief
REPORT | partial | Beat passes DXY; compose ignores it | Bind A-J to the verified run or safe fallback
SEND | partial | Telegram acknowledgement | Test private hourly delivery independent of login
DESK | local | T-106 disclosure in wt-T-106 | Bind authenticated reports, news and outcomes; verify 11 checks
DRY | queued | SEND + DESK | Reconcile 48 slots and test cross-model isolation
RISK | partial | Decimal limits | Verify 20 manual cases after DRY
OPS | partial | Compose and failure tests | Prove isolated restore and recovery
SEC | queued | OPS | Recheck T-105 access, isolation and revocation before sign-off
HIST | partial | Parquet loader | Produce separate licensed three-year manifests
REPLAY | partial | Engine consumes trades | Replay candles through costs and exits
PASS | partial | Threshold code | Supply independent per-asset results
SMOKE | partial | Smoke helper | Collect seven days after asset passes
LOG | partial | Journal and metrics helpers | Verify durable outcomes and separate books
PAPER | queued | PASS + SMOKE + LOG | Record at least 12 weeks per eligible asset
EXIT | queued | PAPER | Obtain explicit manual decision
W01 | queued | PM | Register 12 distinct market identities
W02 | queued | W01 + HOME | Test all watchlist rows and switching
W03 | input | BTC/ETH adapter requires venue | Approve public spot venue and pairs
W04 | queued | W03 + SNAP | Verify UTC gaps and history parity
W05 | queued | W04 | Prove SOL BNB XRP independently
W06 | queued | W05 | Prove BCH LTC UNI independently
W07 | input | HYPE not confirmed | Confirm identity and spot listing
W08 | input | T-070 pin required | Owner supplies TON contract and pool
W09 | queued | W04 + SNAP | Test comparable windows and units
W10 | queued | W02-W09 + REPORT | Prove isolation and digest delivery
```

## Scope and current evidence
- Stage 1 NO TRADE: two metal candidates, ten research assets, DXY supporting only. Win probability NOT VALIDATED.
- Baseline `c21a460`: CI `50455900372`, 447 tests passed, 88% coverage. No production gate certified.
- Preserve six local diffs: PM 9, R1 2, specs 6, sessions 2, streak 2, MT5 time 8. Compare to main first.
- BTCUSDT/ETHUSDT require an exchange. Asset config covers four symbols. GRAM requires a pinned contract.
- Beat passes DXY but compose ignores it; AI gate returns unavailable; backtest consumes trades, not bars.

## Product decisions to review
1. **Watchlist:** group by wave, filter by health/use. Show venue, product, unit, UTC source time and reason.
   Sort by quality, not returns. Compare closed windows only. Unavailable is not 0.
2. **Home:** verdict, score, price, next report, risk today, analyst count. Drill into proof and history.
   No trade buttons. Research pages hide size, entry and directional alerts.
3. **Independent states:** quote health, permitted use and validation. LIVE is not strategy PASSED.
4. **One hourly digest:** separate incidents and recoveries. No silent exchange switching. Cap AI cost.
5. **No pooled proof:** each asset qualifies separately. A failure blocks exactly the results depending on it.

## Instrument register
Each line is a target and next verification, not a claim of live coverage.
Symbols alone are not identities. Record venue, market type, base, quote and, where
applicable, chain + contract + pool. Version identity and costs; never splice series.

### Wave 1 — first working slice
- **XAUUSD / Gold** — T-067 + T-103. MetaQuotes-Demo: contract 100, tick 0.01,
  digits 2. Validate live spread, open hours and a reproducible Rule C replay.
- **XAGUSD / Silver** — T-068 + T-067. Contract 5000, tick 0.001, digits 3.
  Verify its own margin, price scale, costs and history; do not copy gold levels.
- **BTC / Bitcoin** — T-069. First approved public spot pair; test UTC daily
  boundaries, weekend gaps, pagination and a missing closed candle.
- **ETH / Ether** — T-069. Verify listing and units separately. Test simultaneous
  BTC/ETH bars without cache or history collisions.

### Wave 2 — extend the proven adapter
- **SOL / Solana** — test exchange outages and backfill without inventing bars.
- **BNB** — bind the approved venue and quote; a missing listing stays unavailable.
- **XRP** — check decimal precision and listing gaps; do not rescale prices.
- **BCH / Bitcoin Cash** — prove BCH is not mapped to BTC, including aliases.
- **LTC / Litecoin** — test sparse candles, duplicates and restart reconciliation.
- **UNI / Uniswap** — match the token market, not a protocol index or LP share.

### Wave 3 — identity and liquidity first
- **HYPE / Hyperliquid** — confirm the intended asset and exact spot instrument.
  Do not substitute a perpetual, mark/index price, funding series or LINK/Chainlink.
- **GRAM / TON jetton** — T-070. Owner pins the exact contract, then approves
  pool and quote. No lookup or HTTP before the pin. Validate chain, address,
  decimals, token side, swap freshness and liquidity. Ambiguity means unavailable.

## Work packages and dependencies
Keys below are planning references, not newly assigned ticket numbers. Each line
gives owner, predecessor, estimated person-hours and the minimum proof. Turn each
implementation slice into a task with allowed files and failing tests before coding.
Run at most two people/agents including review, on separate worktrees and files.

### A. Reconcile work already written — 23–47 h
- [ ] **PM** · pm · first · 2–4 h. Compare six diffs to current main; align Board,
  Index, Checklist, Plan JSON/HTML and task IDs. Keep T-102 Home separate from
  `wt-T-102` broker-time work (proposed T-103). Verify plan-tab parity.
- [ ] **089** · signal-dev · PM · 3–6 h. `wt-T-089`, `feat/T-089-sessions`.
  Asia 00–08 UTC, London and New York 08–17 local via zoneinfo. Test winter,
  summer, differing DST weeks (4 vs 5 hours overlap), boundaries and no cross-day leakage.
- [ ] **096** · risk-dev · PM · 5–10 h. `wt-T-096`, `feat/T-096-streak-cut`.
  RN-STREAK: main rounds down but still cuts the sized lot. Halve risk_percent
  before sizing after 3 closed TOOK losses. WIN resets; breakeven/skipped ignored.
  Test two vs three, invalid configuration, min lot, never raise risk and daily lock.
- [ ] **066** · signal-dev · 089 · 2–5 h. RN-R1: main already checks three highs
  and three lows separately. Compare `wt-T-066-r1` tests. Confirm 5-bar fractals
  only after two closed confirming bars, strict rising/falling series and broken
  low 4160. No duplicate rewrite; no unknown timestamp in historical replay.
- [ ] **067** · risk-dev · 096 · 5–10 h. RN-TICK: main raises on nonpositive ticks.
  Prefer verified positive live value. Only for matching profit/account currency,
  derive tick_size × contract_size (USD 1.00 / 5.00 respectively); unresolved
  invalid tick at sizing must return NO_TRADE with reason. Both demo min/step 0.01,
  max 100, floating spread, USD profit/margin, stops 0; commission 0 demo only.
  Preserve finite/cost guards and one read-only specs tool. No crypto lot fallback.
- [ ] **103** · data-dev · 067, shared config · 6–12 h. Verify epoch semantics
  before conversion, no fixed UTC offset or inference from stale ticks/bar opens.
  Mon–Fri 00–23 broker time; daily break and weekends MARKET CLOSED. Test DST,
  missing offset, open-session 16/60-minute stale quotes and UTC candle metadata.

### B. Data and the first private demo — 47–94 h
- [ ] **DB** · db-dev · PM · 4–8 h. Verify target revision, T-030, CI and approval;
  rehearse backup and isolated restore. For approved `xauusd`-only migration, pg_dump
  first, then only unapplied 0009–0012 in order, stop on first error. Never change `.env`.
- [ ] **FEED** · data-dev · 103 + DB · 8–16 h. Read-only MT5 candles, spreads,
  DXY, FX and volume proxy; prove open-market samples, retries, stale and missing paths.
- [ ] **SNAP** · db-dev · FEED · 6–12 h. Append-only snapshot per instrument/as-of,
  source/known_at, versions, model run, reason codes and reproducible read projection.
- [ ] **MAC** · data-dev · SNAP · 8–16 h. Fed/BLS/BEA/FRED, COT, dollar, yields
  and 24h/48h/7d calendar; test publication time, revisions, outages, dedupe and gaps.
- [ ] **HOME** · devops-dev then delivery-dev · SNAP · 18–36 h. T-105 owner login,
  MFA and server authorization before T-102 preview. Test direct access, logout,
  both metals, switching, disconnect, refresh and UTC snapshot identity.
- [ ] **DATA** · test-dev · MAC + HOME · 3–6 h. Seven-day observation log,
  gap and recovery report. No false green. An always-empty collector is not live proof.

### C. Analysis, notifications and reporting — 88–177 h
Follow [T-105](T-105-private-control-room.md) for these existing packages. The five-report
design supersedes the original four-provider target, not the manual-only policy.
- [ ] **NEWS** · data-dev · DATA + approved sources · 8–16 h. Licensed RSS/API,
  URL/hash, dedupe, event links, 12 questions, sentiment and 50 labelled headlines.
- [ ] **AN** · signal-dev · DATA + 066 · 10–20 h. Bind actual snapshots to
  macro, expectations, COT, HTF/ATR/ADX, structure, sessions, quant and ten lenses;
  preserve missing status for unnamed rules. Replay conflicting and future evidence.
- [ ] **RULE** · signal-dev · AN + NEWS or tested unavailable path · 8–16 h.
  Verify seven score components, category edges, eleven checks, invalidation,
  expiry, levels, net R:R and history. Stage 1 always NO TRADE, including score 100.
- [ ] **AI** · ai-dev · SNAP + opt-in · 26–52 h. ChatGPT, Claude, Grok, Gemini and
  DeepSeek independently seal five reports. No cross-reading. Test claims, budget,
  dissent, isolation and timeout. Separate Chief gets verified aggregates only;
  veto/comment only. No inferred voting threshold. Keep scorecard per version.
- [ ] **REPORT** · delivery-dev · RULE + SNAP + AI or tested fallback · 10–20 h. Bind typed current/prior
  evidence to Beat → compose → English A–J. One quote is not two prints. Verify
  code-only fallback and desk/report parity by instrument and snapshot ID.
- [ ] **SEND** · delivery-dev · REPORT · 10–20 h. Automatic private Telegram each UTC hour, independent of desk login. Whitelist, pause, durable dedupe,
  ack, uncertain timeout reconciliation, worker races and restart. Test instant,
  cancellation and expiry in replay only; no actionable Stage 1 delivery.
- [ ] **DESK** · delivery-dev · SEND + HOME · 12–24 h. Private Control Room: T-106 one-click rationale, five independent opinions, cited news, Chief veto/comment, code verdict, net scenarios vs TOOK/SKIPPED. Report, Plan,
  Signals, Journal, Proof and health trace back to one snapshot; test mobile and stale UI.
- [ ] **DRY** · test-dev · SEND + DESK · 4–9 h. Verify T-105 isolation and account for 48 consecutive hourly
  slots in the approved destination. Resolve duplicates, missed slots and gaps.

### D. Operational release gates — 14–28 h
- [ ] **RISK** · risk-dev · DRY + 067 + 096 · 4–8 h. Twenty hand-checked examples;
  Decimal, 0.5% per trade / 1% per day, no cap multiplication per symbol, floor
  to step, below minimum NO_TRADE. No account data in AI or public output.
- [ ] **OPS** · devops-dev · RISK · 6–12 h. Heartbeat, pause, restore, Redis,
  worker restart, outage and rollback drill. Record recovery and last safe snapshot.
- [ ] **SEC** · security-reviewer · OPS · 4–8 h. Verify private access, transport,
  roles, secret redaction, revocation, append-only storage and no order path.
  Enforce access control before any private preview, not just at final review.

### E. Independent strategy evidence — 27–54 h
- [ ] **HIST** · data-dev · SEC + FEED · 6–12 h. Each metal: licensed ≥3 years
  M1/M5, spread, cost and gap manifest, historical spec versions, Parquet checksums.
- [ ] **REPLAY** · signal-dev · HIST + RULE + RISK · 12–24 h. Closed bars to
  trades, point-in-time evidence, charges once, chronological 60/20/20, rolling
  windows, untouched holdout. Streak on/off event-by-event; OWNER DEFAULT, NOT VALIDATED.
- [ ] **PASS** · risk-dev · REPLAY · 6–12 h. Apply strategy §5 independently:
  validation ≥100 trades, net expectancy >0.15R, DD <10R, PF >1.3, monthly profit
  share ≤30%, positive windows ≥60%. Record FAILED/INSUFFICIENT/PASSED. Missing
  costs = DATA UNAVAILABLE. No parameter tuning on holdout.
- [ ] **SMOKE** · test-dev · PASS for that asset · 3–6 h. Seven days of incident,
  delivery and replay records without execution. Not part of paper.

### F. Journal and final decision — 14–28 h
- [ ] **LOG** · delivery-dev then risk-dev · DESK · 8–16 h. Separate owner and
  signal books, took/skipped/outcome, restart test, daily/weekly performance and
  regime/session/category breakdown. Fewer than 100 category samples = INSUFFICIENT.
- [ ] **PAPER** · owner + planner · PASSED asset + SMOKE + LOG · 4–8 h setup/review.
  At least 12 weeks per eligible asset. Predeclare baseline, minimum closed sample
  and drawdown limit; no data-fault green. Strategy change resets the sample.
- [ ] **EXIT** · owner · PAPER + evidence · 2–4 h. Separate go/no-go per asset,
  operating checklist, exceptions and rollback. Real money is a separate manual decision.

### W. Additional twelve-asset research track — 66–132 h
Start W01 after PM and a free lane. W work never displaces the two active tasks.
Proof on one instrument never covers the others. Do not expand T-069 in place.

- [ ] **W01** · db-dev · PM · 4–8 h. Versioned instrument registry with 12 unique
  IDs, role, market calendar, source, units, precision and validation state.
  Test ticker collisions, unknown listings, duplicate IDs and research-only enforcement.
- [ ] **W02** · delivery-dev · W01 + HOME · 6–12 h. Watchlist, filter and detail
  view. Show all 12 identities even if blocked. Test rapid switching and stale responses.
- [ ] **W03** · data-dev · W01 + venue decision · 8–16 h. T-069 BTC/ETH public
  spot adapter, approved pair map, pagination and rate limits. No key or implicit venue.
- [ ] **W04** · data-dev · W03 + SNAP · 6–12 h. T-065 history parity, UTC
  boundaries, outages, resumption, dedupe, no synthetic candles or MT5 weekend closures.
- [ ] **W05** · data-dev · W04 · 6–12 h. SOL/BNB/XRP; confirm each listing,
  units, precision, delisting and recovery independently.
- [ ] **W06** · data-dev · W05 · 6–12 h. BCH/LTC/UNI; prove aliases, sparse bars
  and market identity. Serialize edits to the same adapter.
- [ ] **W07** · data-dev · W06 + HYPE confirmation · 8–16 h. Prove exact public
  market, available history and liquidity; reject mismatched product/venue.
- [ ] **W08** · data-dev · W06 + T-070 pin · 10–20 h. Separate TON adapter.
  Reject wrong contract/pool, wrong quote, missing depth and stale swaps; no wallet.
  W07 and W08 are independent if files differ.
- [ ] **W09** · signal-dev · W04 + SNAP · 6–12 h. Research comparison for verified
  instruments only. Align return windows, show sample count and missing intervals.
  Compare USD and USDT explicitly; never assume parity. Correlation is not a trade rule.
- [ ] **W10** · test-dev with delivery-dev in sequence · W02–W09 + REPORT · 6–12 h.
  One digest, 12 isolation cases, replay, outage, incident dedupe and cost checks.
  A partial release lists every blocked symbol; full live research requires 12 source proofs.

## Effort and scheduling
- First PM + sessions/streak: **10–20 h**. First private two-metal Home: **59–119 h**
  (A + DB + FEED + SNAP + HOME). Both are subsets, not additional work.
- A–F: **30 packages, 213–428 person-hours**. W: **10 more, 66–132 h**.
  Combined planning range: **40 packages, 279–560 h** including T-105 (+44–88 h for managed login, isolated analysis and delivery checks). Re-estimate from actuals
  after the first pair and the first approved venue. Hours include implementation
  and tests, not approval queues, missing licences, large rework or calendar observation.
- With sequential observation, 7 data days + 48 hours report + 7 smoke days +
  at least 12 paper weeks = **100 days of observation**. This is not a launch date.
  Gate order: Data → Report → Risk → Server → Security → Strategy → Paper → Owner.
- **Beyond this estimate:** promoting any crypto asset to signal scope requires a
  new approved ADR and separate instrument strategy, fees, size model, history,
  OOS evidence, validation criteria and paper period. No defensible time estimate
  for ten unchosen strategies. An asset may never pass. No shared PASSED flag.

## Acceptance criteria
- [ ] Planning: all 12 assets, all 40 packages, owners, dependencies, estimates,
  tests and outstanding decisions are traceable. No active rules changed.
- [ ] Execution: record asset ID, revision, dataset, UTC window, test report,
  exceptions and owner approval for each gate. Never turn a plan checkbox into a signal.
- [ ] Reconcile the old 24-item checklist: 2 checked (23–24), 12 partial and
  10 open. **22 need evidence reconciliation**, not necessarily new code.
  AC 1–2 FEED/SNAP; 3–7 MAC/NEWS/AN; 8–11 RULE/REPORT/PASS; 12–14 RULE/RISK;
  15 DRY; 16–17 SEND/SMOKE; 18 HOME/DESK/W02; 19 LOG; 20–21 REPLAY/PAPER;
  22 DATA/OPS/W10; 23–24 every release. This is not a percentage complete.
- [ ] Requirements §3 coverage: modules 1–8 and 10–15 FEED/MAC/NEWS/AN/089/W;
  16–20 RISK/RULE/AI/066; 21–23 REPORT/SEND; 24–25 HIST/REPLAY/PASS/LOG;
  26 HOME/DESK; 27–28 DB/SNAP/OPS/SEC. Module 9 CME explicitly skipped (T-050).

## Dispatch and stop conditions
First PM, then 089 + 096, then 066 + 067, then 103 + DB rehearsal. W01 follows
in a free lane. Never parallelize writers of `config/config.yaml`. For each slice:
one branch/worktree/PR under 400 lines, independent failing tests, `just lint`,
`just test`, strict mypy, policy check, handoff, independent review, green CI and
human merge. High requires line-by-line human review. Do not auto-merge.

Owner inputs by dependency: public exchange, spot and quote pairs, HYPE identity,
GRAM contract and pool; licensed news/forecast and history rights; private delivery
audience and optional AI budget; real commission/slippage, undefined structural,
expiry and fill rules; paper minimum, baseline and drawdown. No secrets in tasks.
Unresolved inputs affect only dependent work. No guessing. Stop on unclear rules
or two failed attempts. No broker orders, trade endpoints, auto-execution or VPS changes.
