# Next work

Written 17 Dec 2026 from `tasks/CHECKLIST.md`. One slice at a time. No broker order. A missing source stays `DATA UNAVAILABLE`.

## Already on main

Schema through `20261217_0008`, price age, MT5 candle read, score, eleven checks, lot, Telegram whitelist, hourly report text. The report decision stays `NO TRADE`. The desk does not read the database.

## Land next

`feat/T-040-model-gate` has the key gate and the feed gate. That branch is not on current `main`. Rebase it onto `main`, then open one PR. Do not add a vote or an HTTP call in that PR.

## After that PR

| Order | Work | Stop |
| --- | --- | --- |
| 1 | FRED yields only: DGS2, DGS10, DFII10 | No key means `DATA UNAVAILABLE`. Do not invent a yield. |
| 2 | DXY from the MT5 terminal if that symbol is selected | Missing symbol stays `DATA UNAVAILABLE`. |
| 3 | Calendar and news | No vendor and no licence check yet. Do not start. |
| 4 | COT, BLS, BEA, Fed text, futures | Official file format is not pinned. Do not start. |
| 5 | Four-model vote | Only after three keys exist and you name the vote rule. |
| 6 | Backtest | Only with `known_at`. No look-ahead. Not this week. |

## Still later

Hourly clock, instant alerts, live desk, paper (12 weeks), Gate 5. Win probability stays `NOT VALIDATED`.
