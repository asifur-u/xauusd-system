# Strategy v1 (CHOSEN: C)

Status: HYPOTHESES, NOT PROVEN. Nothing here is validated. No rule goes live until it passes the backtest gate in section 5. Entry rules come from the owner. Agents implement only the rule marked CHOSEN and never invent or improve a rule.

Scope: manual trading only. The code produces a candidate (direction, entry zone, stop, targets). The owner places the trade in MT5. Each asset is tested separately (section 5).

## 1. Shared building blocks

| Block | Definition | Source |
| --- | --- | --- |
| Higher-timeframe bias | Weekly, Daily, H4 vote. Tie or conflict gives NO TRADE | requirements, direction step |
| Swing points | Fractal swing high/low | ADR-0003 |
| Volatility | ATR(14) per timeframe | ADR-0005, ADR-0006 |
| ADX | ADX(14) on H1 must be at least `P: 20`, else NO TRADE | section 1; candidate C |
| Costs | Spread, expected slippage, commission per lot are part of every stop and every backtest | lot formula |
| Risk | 0.5% per trade, 1% per day, round lot down | risk module |
| Minimum R:R | 2.0 to TP1 after costs, else NO TRADE | config |
| Hard no-trade | Stale price (older than 15 min), high-impact news window, spread above limit, risk lock | checks |

Parameters written as `P:` are proposals to be fixed before testing. Do not tune them on the test data.

ADR-0006 proposes stop bounds `1.0` to `3.0` ATR. Those bounds are not validated. ADX(14) on H1 is frozen at `P: 20`.

## 2. Candidate A: sweep and reclaim

Hypothesis: gold often takes stops beyond an obvious swing level, then closes back inside; trading the reclaim in the direction of the higher-timeframe bias has positive expectancy after costs.

Direction: only with the higher-timeframe bias (BUY when bullish, SELL when bearish).

Setup: H1 key level = most recent confirmed H1 swing low (BUY) or swing high (SELL), at least `P: 6` H1 bars old.

Trigger: on M15, price trades beyond the level by at least `P: 0.2` x ATR(14, M15), then an M15 candle closes back inside the level. That close is the confirmation.

Entry zone: the confirmation candle close down to its 50% level (BUY) or up to its 50% level (SELL).

Stop: beyond the sweep extreme by `P: 0.25` x ATR(14, M15), plus spread and slippage.

TP1: `P: 2R`. TP2: next opposite H1 swing level. Move to break-even only after TP1 (`P: no partial before that`).

Invalidation: M15 candle closes beyond the sweep extreme, or `P: 8` M15 bars pass without entry.

No trade: sweep depth over `P: 1.5` x ATR (a break, not a sweep), or the stop distance is outside the ATR bounds in ADR-0005.

## 3. Candidate B: break and retest

Hypothesis: after a clean H1 close beyond a key level in the bias direction, a retest of that level holds more often than it fails.

Direction: with the higher-timeframe bias.

Setup: H1 candle closes beyond the last confirmed H1 swing level by at least `P: 0.3` x ATR(14, H1), and the breaking candle body is at least `P: 50%` of its range.

Trigger: price returns to the broken level within `P: 12` H1 bars and an M15 candle closes back in the break direction.

Entry zone: the broken level plus or minus `P: 0.15` x ATR(14, M15).

Stop: on the other side of the broken level by `P: 0.5` x ATR(14, M15), plus costs.

TP1: `P: 2R`. TP2: the next H4 swing level.

Invalidation: H1 candle closes back through the broken level, or no retest within `P: 12` H1 bars.

No trade: a high-impact news release inside `P: 30` minutes, or room to the next level is under 2R.

## 4. Candidate C: trend pullback

Hypothesis: in a clear trend, a pullback to a prior structure level with an M15 turn gives a better entry than chasing the move.

Direction: only when Weekly, Daily and H4 all agree (stricter than the shared bias).

Setup: last `P: 3` confirmed swing highs and last `P: 3` confirmed swing lows (5-bar fractal, closed candles). Uptrend: both series strictly rising twice. Downtrend: both strictly falling. Anything else is no trend. A swing is known only after its 2 confirming bars (`known_at`).

Trigger: price pulls back `P: 38%` to `62%` of the last H1 impulse leg and an M15 swing in the trend direction is confirmed.

Entry zone: the 38% to 62% band of the impulse leg.

Stop: beyond the 100% of the leg start minus `P: 0.25` x ATR(14, H1) buffer, plus costs.

TP1: `P: 2R`. TP2: the prior H1 swing extreme.

Invalidation: price closes an H1 candle beyond the 78.6% level of the leg.

No trade: ADX or trend-strength below the limit set in section 1 volatility checks, or stop outside ATR bounds.

## 5. Backtest gate

| Item | Rule |
| --- | --- |
| Data | XAUUSD and XAGUSD from MT5 (broker named in `.env`, not here), M1 or M5 base, with spread. License: the broker's market-data terms for that login. BTCUSDT and ETHUSDT from the public exchange API chosen in ADR; license: that venue's public market-data terms. No API keys in this file. |
| Period | At least 3 years. Split: first 60% build, next 20% validate, last 20% untouched until the end |
| Costs | Spread, slippage and commission on every trade. Same lot formula and caps as live |
| Look-ahead | Only data with `known_at` earlier than the signal time. News-model output is not backtested |
| Parameters | The `P:` values above are frozen before the run. At most `P: 2` rounds of changes, each logged with the reason |
| Sample | At least `P: 100` trades on the validate set, else the result is INSUFFICIENT |
| Pass | Net expectancy after costs above 0.15 R. Max drawdown below 10 R. Profit factor above 1.3. No single month may give more than 30% of total profit. At least 60% of walk-forward windows must be positive. |
| Walk-forward | Re-run on rolling windows. A rule that only works in one window fails. At least 60% of windows must be positive. |
| Scope | The same frozen `P:` values are run on each asset separately. A pass on one asset does not pass another. Each asset needs its own PASSED label. |
| Result label | PASSED, FAILED or INSUFFICIENT. Only PASSED may go to paper |

After PASSED: 12 weeks of paper (took or skipped per signal) before any real-money size. A rule change after the freeze starts a new strategy version and a new paper sample.

## 6. Choice

Chosen candidate: C (trend pullback)

Changes to its `P:` values and why: none. All `P:` values are frozen as written in section 4 and 1. ADX `P: 20` added 2026-12-19.

Date frozen: 2026-12-19

Owner: asifur-u

Agents: implement only the CHOSEN rule, in `src/xauusd/signals/`, with tests that encode each line above. If a line is ambiguous, stop and ask. No candidate runs live before section 5 says PASSED.
