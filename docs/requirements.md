# XAUUSD Intelligence System — requirements

Owner export 19 Dec 2026. Source: owner paste (PROJECT MISSION IMPOSSIBLE). Do not invent extra FR. Manual trading only. No broker order.

## 1. Mission

Personal advanced AI-powered XAUUSD (Gold) trading intelligence system. Analyze together: economic situation, financial news, central bank policy, inflation, employment, interest rates, US dollar, Treasury yields, gold futures, institutional positioning, market sentiment, fundamental, technical, quantitative analysis, and risk management.

The system acts as a combined research desk: macro research, quantitative analyst, fundamental analyst, technical analyst, institutional researcher, risk manager. The owner places every trade in MT5. The system never executes a live trade.

Hourly full market analysis report. Instant Telegram when a valid setup appears, without waiting for the hour.

Every analysis ends with BUY, SELL, or NO TRADE, plus a 0–100 Signal Quality Score, plus: why; entry position and zone; stop; take profit; strength; supporting analyses; opposing evidence; invalidation.

## 2. Trading philosophy and research framework

Use published philosophy of: George Soros, Stanley Druckenmiller, Bill Lipschutz, Bruce Kovner, Andrew Krieger, Paul Tudor Jones, Michael Marcus, John R. Taylor Jr., Joe Lewis, Kathy Lien.

Each philosophy is a separate research module (lens / checklist). Do not invent unproven entry rules or a strategy in a trader’s name.

## 3. Complete system architecture — 28 modules

1. Data Collection Engine
2. News Intelligence Engine
3. Economic Calendar Engine
4. Fundamental Analysis Engine
5. Market Expectation Engine
6. Macro Economic Regime Engine
7. Dollar Intelligence Engine
8. Treasury Yield Analysis Engine
9. Gold Futures Intelligence Engine
10. COT Institutional Positioning Engine
11. Market Sentiment Engine
12. Technical Analysis Engine
13. Liquidity and Market Structure Engine
14. Quantitative Analysis Engine
15. Trading Session Analysis Engine
16. Risk Management Engine
17. Trading Decision Engine
18. Signal Validation Engine
19. AI Signal Confidence Engine
20. Position Identification Engine
21. Hourly Monitoring Engine
22. Event-Triggered Alert Engine
23. Telegram Notification Engine
24. Historical Data and Backtesting Engine
25. Performance Evaluation Engine
26. Personal Dashboard
27. Database and Logging System
28. Data Reliability and Security Engine

Modules work separately and share data as needed.

## 4. Data collection engine

Use official sources where possible.

### A. Federal Reserve — https://www.federalreserve.gov/

Collect: federal funds rate, FOMC decision, minutes, chair statements, speeches, projections, dot plot, policy direction, QT/QE, rate expectations.

Analyze: hawkish vs dovish; change vs prior statement; cut/hike expectation change; effect on gold. Do not hardcode a chair name in code.

### B. BLS — https://www.bls.gov/

Collect: CPI, Core CPI, NFP, unemployment, average hourly earnings, initial and continuing claims, JOLTS, revisions.

Analyze: inflation up/down; employment strong/weak; actual vs forecast; revisions; effect on Fed policy.

### C. BEA — https://www.bea.gov/

Collect: PCE, Core PCE, GDP, real GDP, personal income, personal consumption, GDP price index.

Analyze: inflation trend, growth, spending, slowdown, recession risk.

### D. CME Group gold

Collect: futures price, volume, open interest, curve, expiration, contract activity, volume profile if available.

Analyze: price vs volume, price vs OI, futures activity, spot vs futures. Licence and feed named in an ADR before live CME. T-050 is skipped until then.

### E. CFTC COT — https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm

Collect: managed money long/short, commercial long/short, non-commercial, net, weekly change, open interest.

Store as weekly. Do not present COT as live institutional order flow.

### F. FRED — https://fred.stlouisfed.org/

Collect: US 2Y, 10Y, 10Y real, TIPS, breakeven, effective federal funds, yield curve.

Analyze: nominal/real yield trend, inflation expectations, curve, rate environment.

### G. Dollar and currency market

Collect: DXY, EURUSD, USDJPY, GBPUSD, USDCHF, USDCNH if a reliable feed exists.

Analyze: dollar strength/weakness, relative strength, correlation, momentum, rate differential. Do not trade DXY.

### H. Global news

Monitor: Reuters, Bloomberg, Financial Times, CNBC, Forex Factory, Investing.com, Fed, BLS, BEA.

Fields: headline, publisher, original source, published time, event time, country, currency, asset, actual, forecast, previous, impact, URL, verification, market reaction.

Dedupe. Prefer original source. Developer must verify API access and licensing before a paid news feed.

## 5. News intelligence engine

For each news item answer: what happened; why; economic importance; currencies; USD; gold; prior expectation; actual vs expectation; already priced in; actual price reaction; temporary vs lasting; conflict with other data.

Impact: CRITICAL, HIGH, MEDIUM, LOW.

Priority: FOMC, CPI, Core CPI, PCE, Core PCE, NFP, unemployment, GDP, Powell speeches, rate decisions, major geopolitics.

Explain bullish, bearish, and neutral possibility separately.

## 6. Economic calendar engine

Fields: name, country, currency, date, time, time zone, previous, forecast, actual, impact, source, release status.

Show important events in the next 24h, 48h, and 7 days. High-impact events trigger a trading risk review.

## 7. Fundamental analysis engine

Together: USD, Fed policy, rate expectations, inflation, employment, growth, real yield, Treasury yield, risk sentiment, geopolitics, other CB policy, gold safe-haven demand.

Per topic: current condition, historical context, previous trend, current trend, potential impact, bullish evidence, bearish evidence.

Bias: STRONG BULLISH, BULLISH, NEUTRAL, BEARISH, STRONG BEARISH. Do not change bias on a single news print.

## 8. Market expectation engine

Per event: actual vs forecast, actual vs previous, revision, expectations, surprise, USD/yield/gold reaction, similar history.

The same print can produce a different reaction in a different regime.

## 9. Macro economic regime engine

Identify: high/low inflation with strong/weak growth; tight vs easing policy; expansion, slowdown, recession risk.

Compare gold’s historical behaviour. Do not present history as a guaranteed future.

## 10. Dollar and Treasury yield engine

Watch DXY, 2Y, 10Y, real yield, breakeven, funds-rate expectations.

Ask: dollar stronger/weaker; real yield up/down; nominal vs real; rate expectations; gold-dollar correlation change.

Do not emit a trade from a simple correlation.

## 11. Gold futures and institutional analysis

Volume, open interest, COT, managed money, commercials, curve, expiration, spot vs futures, historical extremes.

Explain only what the data supports.

## 12. Market sentiment engine

Dollar sentiment, gold sentiment, risk-on/off, safe-haven, futures positioning, volatility, options sentiment if a reliable feed exists, expectations.

Report when sentiment and structure disagree.

## 13. Technical analysis engine

HTF: Weekly, Daily, H4. Middle: H1, M30. Entry: M15, M5.

Include: trend, HH/HL/LH/LL, BOS, CHoCH, support/resistance, supply/demand, PDH/PDL/PWH/PWL, equal high/low, liquidity context, price action, candle confirmation, ATR, momentum, volatility, volume.

Bias per timeframe. HTF direction does not confirm LTF entry.

## 14. Liquidity and market structure engine

Previous high/low, equal high/low, liquidity zones, swings, structure, BOS, CHoCH, supply/demand, imbalance/FVG, rejection, breakout confirmation, retest.

Do not present a chart pattern as proven institutional activity.

## 15. Quantitative analysis engine

Historical volatility, ATR, return distribution, trend strength, momentum, correlation, surprise response, similar conditions, session performance, strategy statistics.

Store per model: input, version, method, output, historical accuracy, limits. Keep AI guess separate from statistical output.

## 16. Trading session analysis

Asia, London, New York, London-New York overlap.

Volatility, session high/low, liquidity, volume, continuation vs reversal, important events.

If the market is closed or live data is missing, say so.

## 17. Risk management engine

Capital protection first.

Per trade 0.5%. Daily loss 1%. R:R generally 1:2 or better if backtesting supports it. Stop mandatory. Size from equity and stop distance. Always include spread, slippage, commission.

Per candidate trade: equity, risk percent, risk amount, stop distance, lot, spread, slippage, commission, potential loss/profit, R:R.

Use broker contract size, tick value, account currency, gold spec. Reduce risk on a losing streak. Martingale and uncontrolled leverage forbidden.

Do not put equity or broker credentials in an AI prompt.

## 18. AI signal confidence and position quality scoring

0–100 Signal Quality Score. Not a win probability.

Below 70: NO TRADE / WAIT. 70–74 NORMAL. 75–79 GOOD. 80–84 GREAT. 85–89 STRONG. 90–94 SUPER STRONG. 95–100 PERFECT.

95+ must be rare. Do not pad scores.

Weights: Fundamental 20%; News 15%; Macro and USD 15%; Technical 20%; Institutional 10%; Entry confirmation 10%; Risk/execution 10%.

Per component: score, supporting evidence, opposing evidence, data quality. Weighted average. Missing data is never auto 100%. Missing required data → Unavailable or Provisional.

Historical Win Probability stays NOT VALIDATED until backtest, out-of-sample, and enough forward paper exist.

Critical fail (stale, missing critical, unverified news, invalid stop, bad R:R, excess spread, major news risk, conflicting structure, missing confirmation) → BLOCKED / NO TRADE even if the percent is high.

Track category stats separately. No statistical confidence without sample size.

## 19. Position identification engine

Direction BUY/SELL, current XAUUSD price, preferred entry zone, entry price, entry type (pullback / breakout / retest), required confirmation, SL, TP1, TP2, optional TP3, R:R, size, expiry, invalidation, explanation.

If price has left the zone, do not reuse the old signal. Until confirmation: WAITING FOR CONFIRMATION.

Stage 1: live decision stays NO TRADE until that asset’s backtest is PASSED.

## 20. Trading decision engine

BUY/SELL only when fundamental, macro, HTF structure, valid entry, M15/M5 confirmation, verified data, stop, acceptable R:R, and news risk all support.

NO TRADE on conflict, missing confirmation, unclear structure, abnormal spread, high-impact news, missing/stale data, bad R:R, or no stop.

Do not force BUY or SELL.

## 21. Green signal validation engine

Eleven mandatory checks: fundamental, macro, HTF, technical entry, market data, news risk, spread, stop, position size, R:R, signal quality.

Status: PASS, FAIL, PENDING, DATA UNAVAILABLE. Any critical FAIL or DATA UNAVAILABLE blocks a green signal.

A green signal is not a guaranteed profit.

## 22. Entry, stop loss, and take profit engine

Direction, zone, confirmation, SL, TP1, TP2, optional TP3, R:R, size, invalidation, expiry.

Report distance from current price to the zone. Do not reuse a signal after price has left the zone.

Stop from structure, ATR, and volatility. Targets from resistance, support, and liquidity.

## 23. Hourly automation engine

Full analysis every hour. Suggested minute blocks: 00–05 market data; 05–15 news/calendar; 15–25 fundamental/macro; 25–35 technical; 35–45 institutional; 45–55 risk/score/validation; 55–60 report, decision, Telegram, log.

Live price/candles 1–5 minutes. Hourly report uses the last complete candle. Data that is not hourly keeps its old timestamp.

## 24. Instant alert engine

Triggers: new valid BUY/SELL, new strong signal, cancellation, fundamental bias change, structure break, CPI/NFP/PCE/FOMC/Powell, major geopolitics, large dollar or yield move, abnormal gold volatility, data feed failure.

Do not send the same signal twice. If a signal changes, send a new analysis and the reason.

## 25. Telegram notification engine

Primary channel. Hourly format: XAUUSD INSTITUTIONAL MARKET INTELLIGENCE REPORT sections A–J (report info, macro, fundamental, news, institutional, technical, percentage scores, position and risk, final decision, next update).

Clear language. Empty fields DATA UNAVAILABLE.

## 26. Telegram instant signal format

Short signal: direction, quality /100, classification, GREEN SIGNAL / NOT VALIDATED / BLOCKED, live price, zone, entry type, SL, TP1, TP2, R:R, component scores, supporting/opposing evidence, invalidation, expiry, data quality, historical win probability or NOT VALIDATED.

## 27. Signal history and trade journal

Store: signal id, date/time, XAUUSD price, direction, quality, category, zone, SL, TP, R:R, fundamental/technical bias, evidence, status, invalidation, actual outcome.

Manual journal for took/skipped. AI signal performance and owner trading performance stay separate.

## 28. Performance and learning engine

Daily and weekly: win rate, profit factor, expectancy, max DD, average R:R, false-signal rate, BUY/SELL accuracy, NO TRADE frequency, cancellation rate, data-failure rate, by regime, session, news, score category.

Compare prior analysis to outcome. The AI must not change trading rules by itself. A new strategy needs backtest and out-of-sample first.

## 29. Personal dashboard

Live XAUUSD, direction, fundamental/technical bias, macro regime, DXY, 2Y, 10Y, real yield, news, calendar, COT, futures volume, OI, BUY/SELL/NO TRADE, quality, category, green status, entry/SL/TP, R:R, hourly history, signal history, performance, upcoming events, feed health, last updated.

Sections: market, fundamental, technical, news, institutional, signals, scoring, risk, history, performance, health.

v1 desk may be static HTML. React/Next.js is later.

## 30. Technology stack

Python, FastAPI optional, MT5 read-only / licensed data, BLS/BEA/FRED/Fed, CFTC, licensed news or official RSS, PostgreSQL, Redis, Celery Beat, Telegram Bot API, Streamlit or static desk, cloud host, logs and freshness monitoring.

OpenAI and other model keys from env only.

## 31. Database structure

At least: users, market_prices, market_candles, economic_events, economic_releases, news_articles, news_impacts, fed_statements, treasury_yields, dollar_data, gold_futures, cot_reports, fundamental_analysis, technical_analysis, macro_regimes, trading_signals, signal_validations, signal_scores, score_components, risk_calculations, signal_history, trade_journal, performance_metrics, strategy_versions, system_logs, notification_logs.

Every record: timestamp, source, metadata. Enums as text plus CHECK.

## 32. API and data reliability

Per external API: auth, rate limit, retry, errors, validation, dedupe, timestamp check, missing-data detection, historical store.

Do not invent numbers. Status: LIVE, DELAYED, STALE, MISSING, VERIFIED.

Critical source failure blocks related green validation. Source and last-updated on the desk.

## 33. Security and manual execution

MANUAL TRADING ONLY. No live order. No broker order from code. Research and signals only. Owner executes in MT5.

API keys in environment. No broker credentials in AI prompts or Telegram. Secure desk and Telegram access.

## 34. Development phases

1 Foundation: backend, DB, APIs, collection, news, calendar, validation.
2 Analysis: news intel, fundamental, regime, dollar, yields, futures, COT, technical.
3 Signal: BUY/SELL/NO TRADE, scoring, classification, position, entry, SL, TP, size, risk.
4 Validation: green checks, data checks, backtest, OOS, paper.
5 Automation: hourly, live monitor, event analysis, Telegram, cancel alerts.
6 Dashboard: live, fundamental, technical, news, history, scores, performance.
7 Final testing: API down, missing, stale, bad news, duplicate, timezone, Telegram, risk math, invalidation, scoring, historical performance.

## 35. Final acceptance criteria

1–2 Data sources connected; source and timestamp visible.
3–7 News, calendar, fundamental, technical, macro/institutional work.
8–11 BUY/SELL/NO TRADE; 0–100 score; NORMAL–PERFECT; component scores.
12–14 Entry position and zone; SL/TP; green validation.
15 Hourly Telegram.
16–17 Instant alert; cancellation alert.
18 Dashboard shows the analyses.
19 Signal history stored.
20–21 Backtest done; paper trading done.
22 Data failure safely blocks a green signal.
23 Score and historical win probability stay separate.
24 No live auto-execution.

## 36. Final development command

Not a generic forex signal bot. Institutional-style personal XAUUSD intelligence.

Evidence-based. NO TRADE when there is no good setup. Never pad 95%+. Never present quality percent as guaranteed profit or win probability. Missing, stale, or unverified data cannot go green.

Process: global data → news → macro → fundamental → institutional → technical → quant → scoring → position → risk → green validation → BUY/SELL/NO TRADE → Telegram → owner manual execution → performance review.

Goal: high-quality opportunities, full market understanding, evidence-based decisions, disciplined execution, capital protection. Waiting is a valid decision.

Build by phase, not all at once: data reliability first, then analysis, then scoring and validation, then Telegram and dashboard.
