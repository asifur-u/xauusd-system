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

Universe: ADR-0012. Live v1 = XAUUSD and XAGUSD. Watchlist is research-only. [T-105](T-105-private-control-room.md) extends T-080–084 and T-102: private login, five isolated reports including Grok, aggregate-only Chief after verification, code verdict and one private hourly Telegram digest. The earlier ADR-0013 roster and D-VOTE threshold do not apply to the new panel. No new threshold, trade permission or deployment. Desk Plan tab (T-085) projects `dashboard/plan.json`.

## Stage 2 work (per asset)

CHOSEN rule, entry/SL/TP/invalidation/expiry, then backtest PASSED for that asset. Then BUY/SELL may appear. Then paper.

## Sprint 0–6 cut (dates skipped)

Owner 19 Dec 2026: finish Sprint 0–6 **code** fail-closed. Not live BUY/SELL. Not Gate 1–3 pass (7-day live, 48h dry run, 20 lot checks stay yours).

Already on `main` (review): Sprint 0–2 collectors, score, 11 checks, lot, Beat, CHOSEN C, four-model JSON, hourly A–J, instant/cancel, calendar/news/GRAM stubs, blank ticks.

Use the [T-104 progress ledger](T-104-multi-asset-plan.md#progress-ledger) for delivery evidence and BOARD for dispatch. T-089 clocks, T-096 defaults and demo metal specifications are supplied. T-030/T-031 stay assigned. T-050 skipped. T-079 follows Stage 2.

## Blocked until the owner acts

Only dependent work waits for the exchange and pairs, HYPE identity, GRAM contract and pool, licensed sources, labels and real-broker costs. Database operations require a separate approved step. T-105 live activation requires owner approval of provider and delivery configuration; no unapproved weighting.
