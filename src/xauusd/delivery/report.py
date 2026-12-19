"""Hourly report text and one whitelist send. Tests pass a fake post."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta, timezone
from decimal import Decimal
from pathlib import Path
from typing import Protocol, cast

import yaml

from .telegram import send_telegram

_SEEN_PATH = Path("var/hourly-sent.txt")
_CONFIG_PATH = Path("config/config.yaml")

_NOT_VALIDATED = "Historical Win Probability: NOT VALIDATED"
_UNAVAILABLE = "DATA UNAVAILABLE"
_UTC_PLUS_6 = timezone(timedelta(hours=6))


@dataclass(frozen=True)
class ReportDraft:
    decision: str | None
    status: str | None
    score: Decimal | None
    data_health: str | None
    macro: str | None
    fundamental: str | None
    news: str | None
    institutional: str | None
    technical: str | None
    scores: str | None
    position_and_risk: str | None
    model_views: str | None
    philosophy_checks: str | None
    next_update: str | None
    model_key: str | None


@dataclass(frozen=True)
class InstantSignal:
    signal_id: str
    direction: str
    score: Decimal | None
    entry_zone: str | None
    stop_loss: Decimal | None
    take_profit: Decimal | None
    reward_risk: Decimal | None
    lot: Decimal | None
    invalidation: str | None
    expires_at: datetime | None


def _text(value: str | None) -> str:
    if value is None or value == "":
        return _UNAVAILABLE
    return value


def _decimal(value: Decimal | None) -> str:
    if value is None:
        return _UNAVAILABLE
    return format(value, "f")


def render_hourly(draft: ReportDraft) -> str:
    views = "unavailable" if not draft.model_key else _text(draft.model_views)
    lines = (
        f"Decision: {_text(draft.decision)}",
        f"Status: {_text(draft.status)}",
        f"Score: {_decimal(draft.score)}",
        f"Data health: {_text(draft.data_health)}",
        f"A. Macro: {_text(draft.macro)}",
        f"B. Fundamental: {_text(draft.fundamental)}",
        f"C. News: {_text(draft.news)}",
        f"D. Institutional: {_text(draft.institutional)}",
        f"E. Technical: {_text(draft.technical)}",
        f"F. Scores: {_text(draft.scores)}",
        f"G. Position and risk: {_text(draft.position_and_risk)}",
        f"H. Model views: {views}",
        f"I. Philosophy checks: {_text(draft.philosophy_checks)}",
        f"J. Next update: {_text(draft.next_update)}",
        _NOT_VALIDATED,
    )
    return "\n".join(lines)


def send_hourly_report(
    draft: ReportDraft,
    *,
    token: str | None,
    chat_id: int,
    whitelist: frozenset[int],
    key: str,
    post: Callable[[str, int, str], None],
) -> tuple[str, bool]:
    """Render the hourly text, then send it once to a whitelisted chat."""
    text = render_hourly(draft)
    sent = send_telegram(
        token=token,
        chat_id=chat_id,
        whitelist=whitelist,
        text=text,
        key=key,
        post=post,
    )
    return text, sent


def telegram_from_env(env: Mapping[str, str]) -> tuple[str | None, int | None, frozenset[int]]:
    token = env.get("TELEGRAM_BOT_TOKEN") or None
    raw = (env.get("TELEGRAM_CHAT_ID") or "").strip()
    if not raw:
        return token, None, frozenset()
    chat_id = int(raw)
    return token, chat_id, frozenset({chat_id})


def build_draft(
    *,
    paused: bool,
    price_status: str | None,
    now: datetime,
    dxy: Decimal | None = None,
    sections: Mapping[str, str] | None = None,
) -> ReportDraft:
    """Every section stays. A gap is DATA UNAVAILABLE. Decision stays NO TRADE."""
    if now.tzinfo is None:
        raise ValueError("now must be timezone-aware")
    live = price_status in {"LIVE", "VERIFIED"}
    blocked = paused or not live
    start = now.astimezone(UTC).replace(minute=0, second=0, microsecond=0)
    nxt = start + timedelta(hours=1)
    rows = sections or {}
    return ReportDraft(
        decision="NO TRADE",
        status="BLOCKED" if blocked else "WATCH",
        score=None,
        data_health=price_status or _UNAVAILABLE,
        macro=_decimal(dxy) if dxy is not None else rows.get("dollar_yield"),
        fundamental=rows.get("bias"),
        news=rows.get("headlines"),
        institutional=rows.get("cot"),
        technical=rows.get("chosen"),
        scores=rows.get("categories"),
        position_and_risk=rows.get("streak"),
        model_views=rows.get("consensus"),
        philosophy_checks=rows.get("smoke"),
        next_update=nxt.strftime("%Y-%m-%d %H:%M UTC"),
        model_key=None,
    )


def run_once(
    now: datetime,
    seen: set[str],
    *,
    paused: bool,
    enabled: bool,
    price_status: str | None,
    token: str | None,
    chat_id: int | None,
    whitelist: frozenset[int],
    post: Callable[[str, int, str], None],
    force: bool = False,
    dxy: Decimal | None = None,
    sections: Mapping[str, str] | None = None,
) -> tuple[str, bool]:
    """One hour, one try. An admin force send ignores that hour lock."""
    if not enabled or paused or now.tzinfo is None:
        if now.tzinfo is None:
            raise ValueError("now must be timezone-aware")
        return "", False
    utc = now.astimezone(UTC)
    key = utc.strftime("hour-%Y-%m-%dT%H")
    if key in seen and not force:
        return "", False
    send_key = key if not force else f"{key}|manual|{utc.strftime('%H%M%S%f')}"
    draft = build_draft(
        paused=paused,
        price_status=price_status,
        now=now,
        dxy=dxy,
        sections=sections,
    )
    text, sent = send_hourly_report(
        draft,
        token=token,
        chat_id=chat_id or 0,
        whitelist=whitelist,
        key=send_key,
        post=post,
    )
    if not force:
        seen.add(key)
    return text, sent


def load_seen(path: Path = _SEEN_PATH) -> set[str]:
    if not path.is_file():
        return set()
    return {line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()}


def save_seen(seen: set[str], path: Path = _SEEN_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = "\n".join(sorted(seen)) + ("\n" if seen else "")
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(path)


def flags_from_config(path: Path = _CONFIG_PATH) -> tuple[bool, bool]:
    """Return paused, hourly enabled. A missing file stays unpaused and enabled."""
    if not path.is_file():
        return False, True
    raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    ops = raw.get("ops") or {}
    schedule = raw.get("schedule") or {}
    paused = bool(ops.get("pause"))
    enabled = bool(schedule.get("hourly_report", True))
    return paused, enabled


def _price_status(now: datetime) -> str | None:
    """Ask the candle module. A missing terminal stays unavailable."""
    import importlib

    module = cast(
        _PriceReader,
        importlib.import_module("xauusd.data.mt5_candles"),
    )
    return module.terminal_price_status(now)


def _dxy_bid(now: datetime) -> Decimal | None:
    """Ask the DXY reader. A missing terminal stays unavailable."""
    import importlib

    try:
        dxy = importlib.import_module("xauusd.data.dxy")
        mt5 = importlib.import_module("MetaTrader5")
    except ImportError:
        return None
    peek = getattr(dxy, "peek_dxy_bid", None)
    if peek is None:
        return None
    try:
        bid = peek(mt5, known_at=now)
    except (LookupError, OSError, TypeError, ValueError):
        return None
    return bid if isinstance(bid, Decimal) else None


class _PriceReader(Protocol):
    def terminal_price_status(self, now: datetime, *, symbol: str = "XAUUSD") -> str | None: ...


def main() -> int:
    """Print one report. A missing token does not send, and the token is not printed."""
    import os
    import sys

    from .telegram import post_telegram

    now = datetime.now(UTC)
    token, chat_id, whitelist = telegram_from_env(os.environ)
    paused, enabled = flags_from_config()
    seen = load_seen()
    text, sent = run_once(
        now,
        seen,
        paused=paused,
        enabled=enabled,
        price_status=_price_status(now),
        token=token,
        chat_id=chat_id,
        whitelist=whitelist,
        post=post_telegram,
        force="--force" in sys.argv,
        dxy=_dxy_bid(now),
    )
    save_seen(seen)
    sys.stdout.write(text + ("\n" if text else ""))
    sys.stdout.write(f"sent={sent}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


def _expiry(expires_at: datetime | None) -> tuple[str, str]:
    if expires_at is None or expires_at.tzinfo is None:
        return _UNAVAILABLE, _UNAVAILABLE
    utc = expires_at.astimezone(UTC)
    local = expires_at.astimezone(_UTC_PLUS_6)
    utc_text = utc.strftime("%Y-%m-%d %H:%M UTC")
    plus_text = local.strftime("%Y-%m-%d %H:%M UTC+6")
    return utc_text, plus_text


def render_instant(signal: InstantSignal) -> str:
    expiry_utc, expiry_plus = _expiry(signal.expires_at)
    lines = (
        f"Id: {_text(signal.signal_id)}",
        f"Direction: {_text(signal.direction)}",
        f"Score: {_decimal(signal.score)}",
        f"Entry zone: {_text(signal.entry_zone)}",
        f"SL: {_decimal(signal.stop_loss)}",
        f"TP: {_decimal(signal.take_profit)}",
        f"R:R: {_decimal(signal.reward_risk)}",
        f"Lot: {_decimal(signal.lot)}",
        f"Invalidation: {_text(signal.invalidation)}",
        f"Expiry UTC: {expiry_utc}",
        f"Expiry UTC+6: {expiry_plus}",
        _NOT_VALIDATED,
    )
    return "\n".join(lines)
