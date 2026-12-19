"""Headline ingest. No fetch until a news licence is confirmed. No article body."""

from __future__ import annotations

import hashlib
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from datetime import datetime, timedelta

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
CONFIGURE_ME = "CONFIGURE_ME"
Transport = Callable[[], Sequence[Mapping[str, object]] | None]


@dataclass(frozen=True, slots=True)
class Headline:
    headline: str
    publisher: str
    source: str
    published_at: datetime
    url: str
    url_hash: str
    known_at: datetime


def load_headlines(
    now: datetime,
    rows: Sequence[Mapping[str, object]] | None = None,
    *,
    licence: str | None = None,
    transport: Transport | None = None,
) -> tuple[Headline, ...] | str:
    """Unset licence never HTTP. Injected rows hash+dedupe by URL. No body stored."""
    if now.utcoffset() != timedelta(0):
        raise ValueError("now must be timezone-aware UTC")
    if licence is None or not str(licence).strip() or str(licence).strip() == CONFIGURE_ME:
        return DATA_UNAVAILABLE
    payload = rows
    if payload is None and transport is not None:
        payload = transport()
    if payload is None:
        return DATA_UNAVAILABLE
    seen: set[str] = set()
    out: list[Headline] = []
    for item in payload:
        row = _row(item, now)
        if row is None:
            return DATA_UNAVAILABLE
        if row.url_hash in seen:
            continue
        seen.add(row.url_hash)
        out.append(row)
    return tuple(out)


def _row(item: Mapping[str, object], now: datetime) -> Headline | None:
    if "body" in item:
        return None
    headline = item.get("headline")
    publisher = item.get("publisher")
    source = item.get("source")
    url = item.get("url")
    published_at = item.get("published_at")
    known_at = item.get("known_at", now)
    if not isinstance(headline, str) or not headline.strip():
        return None
    if not isinstance(publisher, str) or not publisher.strip():
        return None
    if not isinstance(source, str) or not source.strip():
        return None
    if not isinstance(url, str) or not url.strip():
        return None
    if not isinstance(published_at, datetime) or published_at.utcoffset() != timedelta(0):
        return None
    if not isinstance(known_at, datetime) or known_at.utcoffset() != timedelta(0):
        return None
    digest = hashlib.sha256(url.strip().encode("utf-8")).hexdigest()
    return Headline(
        headline=headline.strip(),
        publisher=publisher.strip(),
        source=source.strip(),
        published_at=published_at,
        url=url.strip(),
        url_hash=digest,
        known_at=known_at,
    )
