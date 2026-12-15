# Security

This system is manual trading only. No code may place, modify, or close broker orders.

Secrets live in the environment or a secret manager. Never commit them, paste them into chat, or print them in logs. CI runs gitleaks.

MT5 access uses the investor (read-only) password only.

Never send equity, positions, or credentials to an AI provider or to Telegram.

If a key was ever pasted into chat, a ticket, or a log, rotate that key first, then report the incident.
