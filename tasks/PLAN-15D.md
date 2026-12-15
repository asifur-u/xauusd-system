# 15-day production

Target: 30 Dec 2026. One implementer. Manual trading only. The system sends the report and the signal. You place any trade in MT5.

Production means the hourly job runs on the server, Telegram delivers, and a bad or missing feed becomes `NO TRADE` or `BLOCKED`. It does not mean Gate 5, a validated win rate, or real-money size. `Historical Win Probability` stays `NOT VALIDATED`.

## In these 15 days

| Days | Dates | Done when |
| --- | --- | --- |
| 1-2 | 15-16 Dec | Docker Postgres + Redis, env secrets, UTC, data status, `/pause` |
| 3-4 | 17-18 Dec | MT5 read-only candles M5 through Weekly, spread, stale price blocks |
| 5 | 19 Dec | Telegram whitelist, `/status`, hourly report shell |
| 6-7 | 20-21 Dec | Closed-candle ATR and swing structure, same candle gives the same result |
| 8-9 | 22-23 Dec | Score from requirements section 12, caps, default `NO TRADE` |
| 10 | 24 Dec | Lot size Decimal, round down, 0.5% trade, 1% day |
| 11 | 25 Dec | 11 checks and signal state machine, one alert per signal |
| 12 | 26 Dec | Hourly report A-J and instant signal template |
| 13 | 27 Dec | Failure tests: stale, pause, duplicate, missing feed |
| 14 | 28 Dec | Staging on the VPS |
| 15 | 29-30 Dec | Production. Green only if all critical checks pass |

## After 30 Dec, before any real-money decision

Four-model consensus, full news verification, FRED/COT/calendar completeness, Streamlit, three-year backtest, journal performance, 12-week paper trading, Gate 5. A missing feed stays `DATA UNAVAILABLE`. It does not become a number.

## Locked for this cut

- Scheduler: Celery Beat, as in the project plan.
- Symbol: `XAUUSD` until the broker symbol is confirmed.
- Labels: English. Times stored in UTC, shown in UTC+6.
- AI: veto and comment only, and only when a key exists. No key means a code-only report.
- Risk, score, SL, TP, and lot size stay in code.

## Needs from you, in `.env` only

Never paste these into chat. MT5 investor login, server, and symbol. Telegram bot token and chat id. The Windows VPS. Provider keys when you have them.
