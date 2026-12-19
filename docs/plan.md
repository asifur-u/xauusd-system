# XAUUSD Intelligence System — project plan

Owner export 19 Dec 2026. Source: owner paste. Calendar dates in this file are historical intent. Live work follows gates in `tasks/PLAN-FULL.md` (D-GATES, D-DEC25). 25 Dec 2026 is a stretch, not live BUY/SELL. Paper is 12 weeks after Stage 2. Manual trading only.

## Overview

v1 is a personal XAUUSD research system: hourly report and Telegram alerts. It does not execute trades.

Original calendar (superseded): 17-week build then 12-week paper then a real-trade decision. Team sketch: 3 developers, tech lead, PM. Start was 14 Dec 2026.

### v1 vs later

| Topic | v1 | Later |
| --- | --- | --- |
| Price data | MT5 candles M5–W1, spread; DXY | CME live futures if licensed |
| Economic data | FRED, BLS, BEA, CFTC COT + calendar API | Licensed Reuters/Bloomberg |
| AI | Config-driven models; first four then Chief | Fine-tuning later |
| 10 trader philosophies | 10 checklists; no invented entry rule | Deeper research modules |
| Dashboard | Static Intel desk, then Streamlit/React | React / Next.js |
| Trade execution | None. Manual MT5 | None |

## Roles (original)

PM: scope, backlog, demo, risk register, provider accounts.
Tech lead: architecture, risk, green validation, state machine, review.
Dev 1 data/platform: collectors, DB, scheduler, MT5, server, monitoring.
Dev 2 market/signal: technical, structure, quant, session, decision, scoring, position, backtest, performance.
Dev 3 AI/delivery: news, fundamental, regime, sentiment, orchestrator, alert, Telegram, dashboard.

Risk, scoring, and validation need High human review before merge. Parameter changes need a backtest. Parameters live in config, not hardcoded.

## Gates (current)

Pass in order. No next phase until the gate passes.

1. Data — feeds LIVE/VERIFIED or DATA UNAVAILABLE. Schema in repo. VPS migrate when the owner asks.
2. Report — hourly A–J. Empty = DATA UNAVAILABLE. 48h dry run. Stage 1 decision NO TRADE.
3. Risk — lot, 0.5% trade, 1% day, Decimal. Per-asset contract size when T-067 is filled.
4. Server — VPS compose, localhost bind, backups, heartbeat. MT5 on the Windows PC. Do not overwrite `.env`.
5. Security — private repo, keys in env, tokens revoked.
6. Strategy — CHOSEN C frozen. Backtest engine with costs, 60/20/20, walk-forward. That asset PASSED before BUY/SELL.
7. Paper — 12 weeks after Stage 2. SMOKE TEST 7 days does not count as paper.
8. Real money — owner-only after paper.

## Stretch 19–25 Dec 2026

Not the full 28 modules. Sequence: T-062 export this file + requirements.md; T-085 Plan tab; then T-071/T-072; then T-074/T-075. Owner still names ticks (T-067), public exchange (T-069), GRAM (T-070), news licence (T-073), vote formula. T-030 and T-031 stay assigned. T-050 CME skipped. Max 2 agents.

## Architecture rules

Code decides score, lot, stop, targets. AI veto or comment only (ADR-0007).
Python, PostgreSQL, Redis, Celery Beat, Telegram, static desk.
One repo, packages under `src/xauusd/`.
MT5 investor read-only on Windows. Rest on Linux.
UTC only. Point-in-time `known_at`. Missing data is DATA UNAVAILABLE.
Signal states include NEW, WAITING, ACTIVE, EXPIRED, CANCELLED, BLOCKED. One Telegram send per signal key.
Every signal stores snapshot, model run, config/strategy/prompt versions.

## Spec gaps still owner-owned

Broker symbol, contract size, tick value (T-067).
Public BTC/ETH exchange named in an ADR (T-069).
GRAM contract (T-070).
News API licence (T-073).
Four-model vote formula — do not invent.
Legal/payment advice for the owner’s jurisdiction.

## Acceptance Gate 5 (real size, later)

At least 12 weeks paper and the owner’s minimum closed-signal count.
Better than a simple baseline.
Drawdown inside the owner’s limit.
No bad green signal from a data fault.
Then smallest real size, 0.5% / 1%, manual execution.
Out-of-sample: do not retune on test data.
