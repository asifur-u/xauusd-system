# Handoff — T-057
Done: Celery Beat crontab minute 0 UTC calls the existing hourly report.
Same UTC hour still sends once. `ops.pause` or `schedule.hourly_report` false skips.
Missing TELEGRAM_BOT_TOKEN does not send. Tests inject a fake clock and a fake post.
Not done: VPS Beat process, broker URL, instant alerts.
Decisions: `fire_hourly` wraps `run_once`. Production task reads config, seen file, and env.
Celery pinned `>=5.4,<6`. No new report body. No broker orders.
Risks: Medium. Beat still needs a worker and broker on the VPS. No live Telegram in tests.
Next agent should: review, then open a PR from feat/T-057-hourly-beat. Do not merge from this task.
