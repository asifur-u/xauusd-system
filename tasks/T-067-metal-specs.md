# T-067 — Metal demo specs and invalid-tick NO_TRADE
## Goal
Record owner MetaQuotes-Demo gold/silver specs. Invalid ticks fail closed as NO_TRADE, not an exception.
## FR/AC ids
FR-M16-01; T-104 package 067; RN-TICK; ADR-0002; ADR-0012.
## Doc anchors
[T-104 067](T-104-multi-asset-plan.md#work-packages-and-dependencies) · [T-067](T-067-asset-config.md)
## Owner | Model tier | Risk tier
risk-dev | T1 | High
## Depends on | Branch | Worktree
096 in review (owner authorized next) | `feat/T-067-metal-specs` | `C:/projects/wt-T-067-run`
## Files allowed to touch
`config/config.yaml`, `src/xauusd/risk/lot.py`, `src/xauusd/risk/asset_config.py`, `tests/risk/test_lot_size.py`, `tests/risk/test_asset_config.py`, `docs/handoffs/T-067-metal-specs.md`
Keep `src/xauusd/data/mt5_specs.py`. Do not delete it.
## Acceptance criteria
- OWNER DEFAULT demo: XAUUSD contract 100, tick_size 0.01, digits 2; XAGUSD 5000, 0.001, 3. Both min/step 0.01, max 100, USD profit/margin, stops 0, floating spread. Commission 0 demo only.
- Prefer a verified positive live tick_value. If profit and account currency are both USD, tick_size × contract_size may fill 1.00 / 5.00. Do not guess crypto ticks.
- lot_size: zero, negative, or missing tick_value/tick_size → NO_TRADE + reason. Do not raise. Keep finite and cost guards.
- Blank crypto quantity stays DATA UNAVAILABLE. Metals may omit quantity.
- Start from origin/main. Read `C:/projects/wt-T-067` as draft only. No wholesale copy.
## Out of scope
Broker-time T-103, crypto lot fallback, merge/push/deploy.
## Stop-and-ask
Unknown currency, live spec conflict, or >400-line PR. Two failures: stop.
