# T-111 — Private Home gate (login before preview)
## Goal
Unauthenticated, expired, wrong-user, or logged-out callers see no private Home fields. MFA not verified → deny. No MFA vendor invented.
## FR/AC ids
AC-18; T-104 package HOME; T-105 HOME→SEC; T-102 six fields.
## Doc anchors
[T-105](T-105-private-control-room.md) · [T-102](T-102-desk-home.md) · [T-104 HOME](T-104-multi-asset-plan.md#work-packages-and-dependencies)
## Owner | Model tier | Risk tier
devops-dev | T2 | High
## Depends on | Branch | Worktree
SNAP T-109 in review (owner authorized next) | `feat/T-111-home-gate` | `C:/projects/wt-T-111-run`
## Files allowed to touch
`src/xauusd/delivery/home_gate.py`, `tests/delivery/test_home_gate.py`, `docs/handoffs/T-111-home-gate.md`
Do not edit `dashboard/index.html` with private records. Do not put secrets in source. No HTTP server required.
## Acceptance criteria
- `private_home(session, snapshot)` (or equivalent): missing/expired/wrong user/revoked/logged-out/mfa_ok False → every Home field DATA UNAVAILABLE, decision NO TRADE, no snapshot payload, no analyst text.
- Valid owner session + mfa_ok: only the six T-102 fields. Empty stays DATA UNAVAILABLE. No api_key, token, equity, sk-.
- Direct snapshot id without session is denied. Logout revokes that session for a later call. Naive timestamps raise.
- MFA provider stays unset (`CONFIGURE_ME` / DATA UNAVAILABLE). Do not invent TOTP/WebAuthn. Stage 1 no orders. HTTPS is a later host concern, not faked here.
## Out of scope
Live IdP, cookie jar, T-102 page layout, five-model calls, Telegram, merge/push/deploy.
## Stop-and-ask
Owner names MFA provider, or >400-line PR. Two failures: stop.
