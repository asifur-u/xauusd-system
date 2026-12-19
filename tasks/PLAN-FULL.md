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

Universe: ADR-0012. Live v1 = XAUUSD and XAGUSD. Watchlist is research-only. Spec-dependent tasks wait for `docs/requirements.md` and `docs/plan.md` (T-062).

Analyst panel (ADR-0013): T-080 runner, T-081 Chief, T-082 model vs Rule C, T-083 scorecard, T-084 Control Room. Stance is opinion. Code keeps lot and levels. Vote formula still unnamed.

## Stage 2 work (per asset)

CHOSEN rule, entry/SL/TP/invalidation/expiry, then backtest PASSED for that asset. Then BUY/SELL may appear. Then paper.

## Stretch to 25 Dec 2026

Not a live date. Spec remains ~35% coded. Sequence: T-062 + T-085 (max 2), then T-071/T-072, then T-074/T-075. T-067/T-069/T-070/T-073 wait on owner numbers, exchange, GRAM, news licence. T-030 and T-031 stay assigned. Desk Plan tab (T-085) ticks from `dashboard/plan.json` when a PR is on main. Stage 1 stays NO TRADE.

## Blocked until the owner acts

CHOSEN (strategy-v1 section 6), GRAM contract, news licence, 4-model vote rule, CME (T-050 skipped), export of requirements.md and plan.md, VPS migrate `0009`–`0011`, confirm CI green.
