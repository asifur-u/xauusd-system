# T-111 — private Home gate
Done: `private_home` / `logout` in `home_gate.py`. Deny missing, expired, wrong user, revoked, logged-out, mfa_ok False. Six T-102 fields only. MFA_PROVIDER=CONFIGURE_ME.
Not done: live IdP, HTTPS cookies, T-102 page bind, merge/push.
Decisions: no MFA vendor. Secrets never in the projection. Stage 1 NO TRADE.
Risks: in-memory revoke set is process-local. High human review. Do not activate.
Next: reviewer. Do not invent TOTP. Do not merge.
Checks: 11 tests. ruff --no-cache (worktree cache panic). No sk- fixture.
