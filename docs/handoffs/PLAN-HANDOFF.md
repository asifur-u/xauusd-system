# Plan handoff — 17 Dec 2026 night

Read this file only. Do not scan the repo. Do not print a key, password, token, bid, ask, balance, or equity. Do not drop any git stash.

## Where the code is

`origin/main` is `e11459d`, merge of PR #33. This checkout is `feat/T-045-fred-macro` at `9253cd7`, one commit behind that merge. Local `main` is old (`e2b7eae`). Run `git fetch origin main` before saying what is on main. Do not commit the current working tree: the modified files are line endings. If `git diff` is empty, leave them.

`tasks/BOARD.md` and `tasks/archive/NEXT.md` on this checkout are stale. Follow `tasks/PLAN-FULL.md` (gates). T-030 and T-031 stay assigned.

## Already on origin/main

Manual trading only. No `order_send`. Report decision stays `NO TRADE`. Score is not a win probability. Historical win probability stays `NOT VALIDATED`.

- Schema migrations `20261217_0001` through `20261217_0010`. Text plus CHECK. No PostgreSQL ENUM.
- Price age: LIVE at most 5 min, DELAYED at most 15 min, older is STALE. Green only for LIVE or VERIFIED.
- MT5 read on the Windows PC. Symbol `XAUUSD`. Investor password env is `MT5_INVESTOR_PASSWORD`.
- Score, six categories, eleven checks, lot 0.5% trade and 1% day, Decimal. Stop band in config is proposed `1.0` to `3.0` ATR.
- Telegram whitelist and hourly text, sections A–J. Empty sections are `DATA UNAVAILABLE`.
- Hourly slot is a pure function. Celery is not installed. Do not switch the scheduler.
- Model gate: fewer than 3 keys means no HTTP and `DATA UNAVAILABLE`. Three or more keys raises `VoteNotImplemented`. There is no vote rule.
- Feed gate: macro, calendar, news, yields, dxy, cot, futures, sentiment always return `DATA UNAVAILABLE`. The FRED readers are a separate path. Do not change the feed gate to hide that.
- FRED yields: `DGS2`, `DGS10`, `DFII10` in `src/xauusd/data/fred_yields.py`. Store only a VERIFIED Decimal. `DATA UNAVAILABLE` is never inserted. `macro.yields.data_status` allows only LIVE, DELAYED, STALE, MISSING, VERIFIED.
- FRED macro: `T10YIE` and `DFF` in `src/xauusd/data/fred_macro.py`. `DFII10` is the 10-year TIPS yield. Do not add a second id.
- Fed documents: `src/xauusd/data/fed_docs.py`, feed `https://www.federalreserve.gov/feeds/press_all.xml` only. No tone row. No hardcoded chair name.
- ADR-0003 swing is a 5-bar fractal. ADR-0004 text plus CHECK. ADR-0007 code decides, AI is veto or comment only. ADR-0008 Fed Chair is a role. `docs/strategy-v1.md` is a draft. The choice line is blank.

## Do not start

Entry zone, stop, targets, the ten trader modules, backtest, and live BUY or SELL. They wait until the owner marks a candidate CHOSEN in `docs/strategy-v1.md` and section 5 says PASSED. Candidate C names ADX, but section 1 has no ADX number.

DXY has no broker symbol and `macro.dollar_data` has no price column. News needs a licence check. CME has no data terms and no task file on this checkout. Do not fetch it. Do not invent a series id, a NIPA table id, a COT market code, or a person name.

## Next work, one at a time

1. `tasks/T-047-bls-releases.md`. Branch `feat/T-047-bls-releases` from `origin/main`. Series `CUUR0000SA0`, `CUUR0000SA0L1E`, `LNS14000000`, `CES0000000001`. Key `BLS_API_KEY`. No claims and no JOLTS in this task.
2. `tasks/T-048-bea-releases.md` after T-047. GDP, PCE, Core PCE. Key `BEA_API_KEY`. Do not hardcode a NIPA table id.
3. `tasks/T-049-cftc-cot.md` after T-048. Disaggregated file only. Market name GOLD. No legacy row. No percentile.

Max two agents, and only when their files do not overlap. T-047 is the one to start. Missing key, dot, blank, or error stores nothing and returns `DATA UNAVAILABLE`. Values are Decimal. `known_at` is timezone-aware UTC or the call raises. No broker order.

## Server

VPS `13.140.207.69`, code `/opt/xauusd-system`, compose project `xauusd`. Postgres `127.0.0.1:5435`, Redis `127.0.0.1:6379`. Last applied migration was `20261217_0008`. Do not apply `0009` or `0010` until the owner asks. Do not overwrite the server `.env`. Do not touch `/opt/fishing_game`, `/opt/icash-exchange`, `/opt/mailcow-dockerized`, or `/opt/securityblackrock-webmail`. Desk is static on port 8090 and does not read the database. MT5 stays on the Windows PC.

## Stashes

Do not drop these. `stash@{0}` on `feat/T-044-yield-sync` is `t044 wip`. `sync_verified_yields` is not in the current `fred_yields.py`. Also keep `next-doc`, `docs-aside`, `wip-before-t041`, `board-t032`, and `board`.

## Commands

Report: `uv run --env-file .env python -m xauusd.delivery.report`. Force send only when the owner asks. `uv.exe` is `C:\Users\MAHAFUJ\.local\bin\uv.exe`. PowerShell has no `&&`.
