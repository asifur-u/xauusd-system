"""Celery Beat fires the existing hourly report once each UTC hour."""

from __future__ import annotations

import os
from collections.abc import Callable, Mapping
from datetime import UTC, datetime
from decimal import Decimal

from celery import Celery
from celery.schedules import crontab

from xauusd.delivery.compose import compose_sections  # type: ignore[import-untyped]
from xauusd.delivery.report import (  # type: ignore[import-untyped]
    _dxy_bid,
    _price_status,
    flags_from_config,
    load_seen,
    run_once,
    save_seen,
    telegram_from_env,
)
from xauusd.delivery.telegram import post_telegram  # type: ignore[import-untyped]

app = Celery("xauusd.ops.beat")
app.conf.update(
    timezone="UTC",
    enable_utc=True,
    beat_schedule={
        "hourly-report": {
            "task": "xauusd.ops.beat.hourly_report",
            "schedule": crontab(minute=0),
        }
    },
)


def fire_hourly(
    now: datetime,
    seen: set[str],
    *,
    env: Mapping[str, str],
    paused: bool,
    enabled: bool,
    post: Callable[[str, int, str], None],
    price_status: str | None = None,
    dxy: Decimal | None = None,
) -> bool:
    """Call the existing hourly run. A closed flag or a missing token does not send."""
    sections = compose_sections(now, dxy=dxy)
    token, chat_id, whitelist = telegram_from_env(env)
    _text, sent = run_once(
        now,
        seen,
        paused=paused,
        enabled=enabled,
        price_status=price_status,
        token=token,
        chat_id=chat_id,
        whitelist=whitelist,
        post=post,
        dxy=dxy,
        sections=sections,
    )
    return bool(sent)


@app.task(name="xauusd.ops.beat.hourly_report")  # type: ignore[untyped-decorator]
def hourly_report() -> bool:
    """Beat entry. Uses the process clock and the existing report."""
    now = datetime.now(UTC)
    paused, enabled = flags_from_config()
    seen = load_seen()
    sent = fire_hourly(
        now,
        seen,
        env=os.environ,
        paused=paused,
        enabled=enabled,
        post=post_telegram,
        price_status=_price_status(now),
        dxy=_dxy_bid(now),
    )
    save_seen(seen)
    return bool(sent)
