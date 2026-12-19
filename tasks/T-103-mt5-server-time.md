# T-103 — MT5 server time and MARKET CLOSED
## Goal
Convert MT5 timestamps with a detected offset. Weekend and daily break are MARKET CLOSED, not STALE.
## FR/AC ids
AC-02, AC-22; T-104 package 103.
## Doc anchors
[T-104 103](T-104-multi-asset-plan.md#work-packages-and-dependencies) · [T-011](T-011-stale.md) · [T-021](T-021-mt5.md)
## Owner | Model tier | Risk tier
data-dev | T2 | Medium
## Depends on | Branch | Worktree
067 in review (owner authorized next) | `feat/T-103-mt5-server-time` | `C:/projects/wt-T-103-run`
## Files allowed to touch
`src/xauusd/data/mt5_session.py`, `src/xauusd/data/freshness.py`, `src/xauusd/data/mt5_candles.py`, `tests/data/test_mt5_server_time.py`, `docs/handoffs/T-103-mt5-server-time.md`
Do not edit `config/config.yaml` (T-067 owns it). T-102 is Home, not this ticket.
## Acceptance criteria
- OWNER DEFAULT: XAUUSD and XAGUSD quote Mon–Fri 00:00–23:00 **server time**. 23:00–24:00 and Sat/Sun are MARKET CLOSED, not STALE.
- Detect offset from a **fresh** last tick vs UTC, nearest hour. Do not hardcode UTC+2. Do not infer from bar opens or a stale tick (>15 min). Missing or unroundable offset = DATA UNAVAILABLE.
- Convert MT5 unix with that offset to UTC `bar_open`/`known_at`. Store `server_utc_offset_minutes` on the batch raw payload.
- Open-session quotes 16 min and 60 min old are STALE, not MARKET CLOSED. Existing collect_candles tests stay green.
- Start from origin/main. Read `C:/projects/wt-T-102` server-time files as draft only. No wholesale copy.
## Out of scope
T-089 clocks, T-067 specs, merge/push/deploy, orders.
## Stop-and-ask
Unknown epoch meaning, or >400-line PR. Two failures: stop.
