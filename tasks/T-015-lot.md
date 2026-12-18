# T-015 Lot size
## Goal
Lot size is a Decimal function.
It rounds down and stays inside the risk caps.
## FR/AC ids
FR-M16-01, FR-M16-02, AC-14, RULE-08
## Doc anchors
tasks/archive/PLAN-15D.md
## Owner | Model tier | Risk tier
risk-dev | T1 | High
## Depends on | Branch
none | feat/T-015-risk
## Files allowed to touch
src/xauusd/risk/, tests/risk/
## Acceptance criteria
- ADR-0002. Config percent points `/ 100` (`0.5` -> `0.005`, `1.0` -> `0.01`).
- `loss_per_lot = (|entry-stop| + spread + slippage) / tick_size * tick_value + commission_per_lot`
- Floor to `lot_step`. `< min_lot` -> `NO_TRADE`. `> max_lot` capped (floored to step).
- `risk_percent` above `risk.per_trade_pct` raises `RiskLimitError` (no clamp).
- `daily_risk_used` fraction. Remaining `<= 0` -> `RISK_LOCK`. `risk_percent` above remaining -> `NO_TRADE` `DAILY_LIMIT` (no shrink).
- Result: status `OK|NO_TRADE|RISK_LOCK`, lot, reason, risk_amount, loss_per_lot. All `Decimal`.
- Raise if `tick_size <= 0`, `loss_per_lot <= 0`, or stop equals entry.

## Out of scope
Broker connection, Telegram, scoring, order send
## Stop-and-ask triggers
Missing input, unclear spec, or two failed attempts.
