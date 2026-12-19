# T-108 — Read-only metal feed batch
## Goal
One injected batch for XAUUSD, XAGUSD, DXY, FX pairs and MT5 tick-volume proxy. Missing data stays DATA UNAVAILABLE.
## FR/AC ids
AC-02; T-104 package FEED; T-021; T-094; T-095.
## Doc anchors
[T-104 FEED](T-104-multi-asset-plan.md#work-packages-and-dependencies) · [feeds](../src/xauusd/data/feeds.py)
## Owner | Model tier | Risk tier
data-dev | T2 | Medium
## Depends on | Branch | Worktree
103 + DB in review (owner authorized next) | `feat/T-108-feed-batch` | `C:/projects/wt-T-108-run`
## Files allowed to touch
`src/xauusd/data/feed_batch.py`, `tests/data/test_feed_batch.py`, `docs/handoffs/T-108-feed-batch.md`
Do not edit collectors in place except via injection. Do not open MT5 or HTTP.
## Acceptance criteria
- Batch reports XAUUSD, XAGUSD, DXY, FX (EURUSD…), volume. No gateway / None ticks → DATA UNAVAILABLE. No fabricated prices.
- Reconnect: 3 attempts then fail closed. Duplicate bar_open rejected. Future known_at rejected. Stale (>15 min) is STALE, not LIVE.
- `label_mt5_volume` stays APPROXIMATE. Never call tick volume CME/futures volume.
- UTC `source_at` vs `known_at` kept distinct when the caller supplies both. Stage 1 no orders.
- Live open-session samples remain unproven without a terminal. Do not fake them.
## Out of scope
SNAP, live MT5 attach, VPS, merge/push/deploy, T-103 config.yaml.
## Stop-and-ask
Need for a real terminal sample, or >400-line PR. Two failures: stop.
