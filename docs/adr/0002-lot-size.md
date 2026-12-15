# ADR-0002: Lot size and risk locks
Status: accepted
## Context
T-015 sizes a manual-trade lot from equity, stop distance, tick value, spread, slippage, and round-trip commission. `config/config.yaml` stores `risk.per_trade_pct` and `risk.daily_pct` as percent points (`"0.5"`, `"1.0"`).
## Decision
Convert those config values with `/ 100` before use (`0.005`, `0.01`). `risk_percent` and `daily_risk_used` are fractions of equity.

`loss_per_lot = (|entry - stop| + spread + expected_slippage) / tick_size * tick_value + commission_per_lot`. Commission is account currency per lot, round trip. It is not added to the stop distance.

Round the raw lot down to `lot_step`. Below `min_lot` is `NO_TRADE`. Above `max_lot` is capped at `max_lot` floored to `lot_step`. `risk_percent` above the per-trade cap raises `RiskLimitError` (no clamp). `daily_cap - daily_risk_used <= 0` is `RISK_LOCK`. `risk_percent` above the remainder is `NO_TRADE` / `DAILY_LIMIT` (no shrink-to-fit).
## Consequences
Callers pass spread, slippage, commission, `max_lot`, and `daily_risk_used`. The losing-streak ladder stays out of T-015.
