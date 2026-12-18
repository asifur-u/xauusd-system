# Working checklist

Matched to the full XAUUSD requirement. Gate plan: `tasks/PLAN-FULL.md`. Manual trading only. No broker order.
Universe: ADR-0012. `[x]` only after you confirm merged PR and green CI. `[~]` code is on `origin/main`, still `review`. `[ ]` not started.

## Phase 1 — data

- [x] Postgres and Redis on the Linux VPS, localhost only
- [~] Schema files through `20261218_0011` (VPS migrate 0009–0011 waits on you)
- [x] Price status: LIVE, DELAYED, STALE, MISSING, VERIFIED
- [~] MT5 candles M5 through W1, read-only, on the Windows PC
- [ ] Windows VPS collector
- [~] FRED: 2Y, 10Y, real yield, TIPS, breakeven (T-042/T-043 unused numbers; work on main)
- [~] BLS: CPI, NFP, claims, JOLTS
- [~] BEA: PCE, GDP
- [~] Fed documents and tone, no hardcoded chair name
- [~] CFTC COT, weekly, not live order flow
- [ ] Gold futures: skipped (T-050)
- [~] DXY feed. Currency pairs not started
- [ ] Economic calendar, 24h / 48h / 7d (T-072 BLOCKED: SPEC)
- [ ] News headlines, URL, hash, dedupe (T-073 BLOCKED: SPEC + licence)
- [~] Missing source stays DATA UNAVAILABLE on implemented feeds
- [~] `raw.payloads`, roles, seed, COMMENT ON (schema on main)
- [ ] XAGUSD on MT5 (T-068)
- [ ] History Parquet (T-065)
- [ ] Crypto candles BTC/ETH (T-069)
- [ ] GRAM DEX (T-070 BLOCKED: OWNER)

## Phase 2 — analysis

- [~] Swing: 5-bar fractal. ATR: Wilder 14
- [~] HTF vote Weekly/Daily/H4 only. Not every TF M5–W1
- [ ] BOS, CHoCH, FVG, PDH, PDL, PWH, PWL (T-071 BLOCKED: SPEC)
- [ ] Fundamental bias: STRONG BULLISH through STRONG BEARISH
- [ ] Macro regime. History is not a future promise
- [ ] Dollar, yields, real yield as analysis (feeds exist; not a signal)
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
- [ ] Entry zone, confirmation, invalidation, expiry (T-066 BLOCKED: OWNER)
- [ ] BUY or SELL only after that asset backtest PASSED (Stage 2)
- [ ] 95 and above stays rare. No padded score
- [ ] Per-asset lot config (T-067)

## Phase 4 — proof

- [ ] Backtest engine tests then engine (T-063, T-064)
- [ ] Spread, slippage, commission in the test
- [ ] Out-of-sample 60/20/20 and walk-forward
- [ ] Category stats. Under 100 samples: INSUFFICIENT
- [ ] SMOKE TEST 7 days (T-078). Not paper
- [ ] Paper, 12 weeks (T-079). Took and skipped recorded by you
- [ ] Gate 5. Real size is a later decision

## Phase 5 — automation

- [~] Hourly report text, sections A–J, one send per UTC hour
- [~] Telegram whitelist and dedupe
- [~] Celery Beat UTC minute 0 (48h dry run still yours)
- [ ] Instant alert (T-074 BLOCKED: SPEC)
- [ ] Cancellation alert (T-075 BLOCKED: SPEC)
- [~] Pause and missing-feed tests (T-018). DST/restore (T-077)
- [~] Four-model key gate. Vote rule unnamed. T-080–T-084 listed (ADR-0013)
- [~] Claim hash and reveal-together (ADR-0009). Vote formula still yours

## Phase 6 — desk

- [~] Static desk at port 8090. It does not read the database
- [ ] Live price, DXY, yields, calendar, COT, score, history, health (T-076 BLOCKED: SPEC)
- [ ] Source and last-updated time on every feed

## Phase 7 — failure tests

- [~] Stale price, pause, duplicate send, missing feed
- [ ] API down, bad news, DST, delivery fail, restore drill (T-077)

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

## Spec gap

`docs/requirements.md` and `docs/plan.md` are not in the repo (T-062 BLOCKED: OWNER). `docs/strategy-v1.md` section 6 CHOSEN is blank.
