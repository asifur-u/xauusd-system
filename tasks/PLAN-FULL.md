# Full process

Live assistant goes up on 25 Dec 2026. The rest of the requirements stay in the product. A missing feed is `DATA UNAVAILABLE`. Win probability stays `NOT VALIDATED` until the paper sample is in. You place every trade in MT5. No order is sent by code.

The owner asked to finish the schema, macro, news, COT, four-model, and backtest code by 25 Dec 2026.

That list is about 250–350 hours. 16–25 Dec is 9 days. At 12 hours a day that is about 110 hours. Two people in parallel still do not finish the list with tests and review. Those modules stay on the dates below. They are not dropped.

## 16–25 Dec 2026 — live assistant

| Date | Done when |
| --- | --- |
| 16 Dec | CI on `main` is green. MT5 read, compose, and the report path are already merged. |
| 17–18 Dec | Hourly slot runs once locally. A stale price blocks green. |
| 19–20 Dec | VPS is up. One real Telegram report arrives. Token stays in `.env`. |
| 21–22 Dec | Review: stale, pause, duplicate, missing feed. |
| 23–24 Dec | Fix only what that review breaks. |
| 25 Dec | Live. Every report section is present. Empty data is `DATA UNAVAILABLE`. |

## 26 Dec 2026 – 28 Feb 2027 — remaining requirements

Nothing in this list is dropped.

| When | What |
| --- | --- |
| 26 Dec – 9 Jan | Rest of the schema, text plus CHECK, append-only audit. |
| 10–23 Jan | Macro, calendar, news, yields, DXY. No key means `DATA UNAVAILABLE`. |
| 24 Jan – 6 Feb | COT, futures, sentiment. Weekly label on COT. |
| 7–20 Feb | Four-model veto, only when a key exists. No key means a code-only report. |
| 21–28 Feb | Entry, SL, TP, and the three-year backtest path. |

## 1 Mar – 23 May 2027 — paper

Twelve weeks. Each signal records took or skipped. The label stays `NOT VALIDATED` until that sample is in.

## 1 Jun 2027 — Gate 5

Real-money size is a separate decision after the paper result. It is not switched on by the 25 Dec launch.
