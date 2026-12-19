# Full process (gate-based)

No calendar dates. Go live when each gate below passes. Manual trading only. You place every trade in MT5. No order is sent by code. A missing feed is `DATA UNAVAILABLE`. Historical win probability stays `NOT VALIDATED` until the 12-week paper sample is in.

D-15D and D-FULL (live 25 Dec 2026 / remaining code by 28 Feb 2027) are superseded. See `tasks/BOARD.md`.

## Stages

| Stage | Meaning |
| --- | --- |
| 1 | Analysis live. Reports and desk show data. No BUY or SELL. |
| 2 | BUY or SELL for an asset only after that asset’s backtest is PASSED. |
| Paper | Starts after Stage 2. Twelve weeks. Took or skipped recorded by the owner. |
| Real money | Separate owner decision after paper. Not switched on by any gate. |

A 7-day forward run is a **SMOKE TEST** only. It never replaces the 12-week paper.

## Gates (in order)

| Gate | Passes when |
| --- | --- |
| Data | Feeds that exist on `main` return LIVE/VERIFIED or `DATA UNAVAILABLE`. No invented number. Schema files through `20261218_0011` are in the repo. VPS migrate only when the owner asks. |
| Report | Hourly A–J on the clock. Empty sections `DATA UNAVAILABLE`. **48h dry run** with whitelist delivery. Decision stays `NO TRADE` in Stage 1. |
| Risk | Lot, 0.5% trade, 1% day, Decimal. Per-asset contract size, tick value, crypto quantity in config. No equity in an AI prompt. |
| Server | VPS compose up, localhost bind, backups, heartbeat. MT5 stays on the Windows PC. Do not overwrite server `.env`. |
| Security | Repo private. Keys only in `.env`. Old tokens revoked. No secrets in git, Telegram, or logs. |
| Strategy | `docs/strategy-v1.md` section 6 CHOSEN. Engine: `known_at`, no look-ahead, costs, 60/20/20, walk-forward. Under 100 trades = INSUFFICIENT. That asset’s backtest **PASSED**. |
| Paper | Twelve weeks after Stage 2. Took/skipped recorded. SMOKE TEST (7 days) may run first and does not count as paper. |
| Real money | Owner-only after paper. Gate 5 size is not automatic. |

## Stage 1 work (no BUY/SELL)

Universe: ADR-0012. Live v1 = XAUUSD and XAGUSD. Watchlist is research-only. Spec-dependent tasks wait for `docs/requirements.md` and `docs/plan.md` (T-062). Analyst panel (ADR-0013): T-080 runner, T-081 Chief, T-082 model vs Rule C, T-083 scorecard, T-084 Control Room, T-102 lean Home. Desk Plan tab (T-085) ticks from `dashboard/plan.json`. Stance is opinion. Code keeps lot and levels. Vote formula still unnamed. Grok/Mistral/Qwen later.

## Stage 2 work (per asset)

CHOSEN rule, entry/SL/TP/invalidation/expiry, then backtest PASSED for that asset. Then BUY/SELL may appear. Then paper.

## Sprint 0–6 cut (dates skipped)

Owner 19 Dec 2026: finish Sprint 0–6 **code** fail-closed. Not live BUY/SELL. Not Gate 1–3 pass (7-day live, 48h dry run, 20 lot checks stay yours).

Already on `main` (review): Sprint 0–2 collectors, score, 11 checks, lot, Beat, CHOSEN C, four-model JSON, hourly A–J, instant/cancel, calendar/news/GRAM stubs, blank ticks.

In flight: T-086 dollar/yield, T-087 cost cap (PRs). Next: T-088 COT%, T-090 surprise, then T-091–T-101 as `tasks/BOARD.md` batches M–R.

Still owner: session UTC clocks (T-089), losing-streak percent (T-096), news licence fetch, GRAM address, ticks, 50–100 eval labels. T-030/T-031 stay assigned. T-050 skipped. T-079 Stage 2. Sprint 7–8 after this cut.

## Blocked until the owner acts

Session clocks, streak %, ticks, GRAM address, news licence fetch, 50-headline labels, VPS migrate `0009`–`0012`, confirm CI green. Vote rule is D-VOTE (3 of 4) — High review, not invented. CME (T-050 skipped).
