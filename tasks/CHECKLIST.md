# Working checklist

Matched to the full XAUUSD requirement on 17 Dec 2026. Manual trading only. No broker order.

`[x]` code is on main. `[~]` a thin slice exists. `[ ]` not started. A row stays open until you confirm a merged PR and green CI.

## Phase 1 — data

- [x] Postgres and Redis on the Linux VPS, localhost only
- [x] Schema tables through migration `20261217_0008`
- [x] Price status: LIVE, DELAYED, STALE, MISSING, VERIFIED
- [~] MT5 candles M5 through W1, read-only, on the Windows PC
- [ ] Windows VPS collector
- [ ] FRED: 2Y, 10Y, real yield, TIPS, breakeven
- [ ] BLS: CPI, NFP, claims, JOLTS
- [ ] BEA: PCE, GDP
- [ ] Fed documents and tone, no hardcoded chair name
- [ ] CFTC COT, weekly, not live order flow
- [ ] Gold futures: price, volume, open interest, EXACT or APPROXIMATE
- [ ] DXY and the currency pairs
- [ ] Economic calendar, 24h / 48h / 7d
- [ ] News headlines, URL, hash, dedupe. No full article body until a licence check
- [ ] Missing source stays DATA UNAVAILABLE. No invented number
- [ ] `raw.payloads`, roles, seed, COMMENT ON

## Phase 2 — analysis

- [~] Swing: 5-bar fractal. ATR: Wilder 14
- [ ] Weekly through M5 bias, each timeframe separate
- [ ] BOS, CHoCH, supply, demand, FVG, PDH, PDL, PWH, PWL
- [ ] Fundamental bias: STRONG BULLISH through STRONG BEARISH
- [ ] Macro regime. History is not a future promise
- [ ] Dollar, yields, real yield. Correlation alone is not a signal
- [ ] News: 12 questions, impact CRITICAL through LOW
- [ ] Actual vs forecast, revision, known_at
- [ ] Ten lenses. No invented entry rule in a trader's name
- [ ] Quant model version, limits, and a separate AI guess
- [ ] Session stats: Asia, London, New York, overlap

## Phase 3 — signal

- [x] Score 0–100, weights and caps. Below 70 is NO TRADE
- [x] Categories NORMAL through PERFECT. SUPER STRONG keeps the space
- [x] Score is not a win probability. Label stays NOT VALIDATED
- [x] Eleven checks: PASS, FAIL, PENDING, DATA UNAVAILABLE
- [x] Critical fail or stale data is BLOCKED / NO TRADE
- [x] Lot from per-1000, 0.5% trade, 1% day. No equity in an AI prompt
- [~] SL and TP fields exist. Live report decision stays NO TRADE
- [ ] Entry zone, confirmation, invalidation, expiry filled from rules
- [ ] BUY or SELL only when the named checks pass. No forced signal
- [ ] 95 and above stays rare. No padded score

## Phase 4 — proof

- [ ] Backtest with known_at. No look-ahead
- [ ] Spread, slippage, commission in the test
- [ ] Out-of-sample set, separate from the tune set
- [ ] Category stats. Under 100 samples: INSUFFICIENT
- [ ] Paper, 12 weeks. Took and skipped recorded by you
- [ ] Gate 5. Real size is a later decision

## Phase 5 — automation

- [~] Hourly report text, sections A–J, one send per UTC hour
- [~] Telegram whitelist and dedupe
- [ ] Scheduler on the clock, minute 00–60, no manual restart
- [ ] Instant alert: CPI, NFP, PCE, FOMC, speech, structure break
- [ ] Cancellation alert when a signal dies
- [ ] Pause and kill switch tested
- [ ] Four models only when at least 3 keys exist. Otherwise DATA UNAVAILABLE
- [ ] No second model call on replay. Read the stored answer

## Phase 6 — desk

- [~] Static desk at port 8090. It does not read the database
- [ ] Live price, DXY, yields, calendar, COT, score, history, health
- [ ] Source and last-updated time on every feed

## Phase 7 — failure tests

- [~] Stale price, pause, duplicate send, missing feed
- [ ] API down, bad news, DST, delivery fail, restore drill

## Acceptance, 24 items

- [~] 1–2 Data source and timestamp
- [ ] 3–7 News, calendar, fundamental, technical, macro
- [~] 8–11 Decision, score, category, component scores
- [~] 12–14 Entry, SL, TP, green checks
- [~] 15 Hourly Telegram
- [ ] 16–17 Instant and cancellation alerts
- [ ] 18 Dashboard of the analyses
- [~] 19 Signal history tables
- [ ] 20–21 Backtest and paper
- [~] 22 Bad data blocks a green signal
- [x] 23 Score and win probability stay separate
- [x] 24 No live order
