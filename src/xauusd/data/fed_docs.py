"""Federal Reserve documents from the official press feed only.

Type and speaker come from the item text. No tone row and no person constant.
"""

from __future__ import annotations

import hashlib
import re
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime
from email.utils import parsedate_to_datetime
from typing import Protocol
from urllib.parse import urlparse
from xml.etree import ElementTree  # nosec B405

import httpx
from tenacity import retry, retry_if_exception_type, stop_after_attempt, wait_none

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
FEED_URL = "https://www.federalreserve.gov/feeds/press_all.xml"
_HOST = "www.federalreserve.gov"

INSERT_SQL = """
INSERT INTO macro.fed_documents (
    doc_type,
    title,
    speaker_role,
    speaker_name,
    meeting_date,
    published_at,
    source_url,
    content_hash,
    text_ref
) VALUES (
    %(doc_type)s,
    %(title)s,
    %(speaker_role)s,
    %(speaker_name)s,
    %(meeting_date)s,
    %(published_at)s,
    %(source_url)s,
    %(content_hash)s,
    %(text_ref)s
)
""".strip()

_SPEAKER = re.compile(
    r"\b(Vice Chair|Chair|Governor|President)\b\s+(.+?)(?=\s+on\b|$)",
    re.IGNORECASE,
)
_ROLES = {
    "vice chair": "Vice Chair",
    "chair": "Chair",
    "governor": "Governor",
    "president": "President",
}


class FedWriter(Protocol):
    def insert_documents(self, sql: str, rows: list[dict[str, object]]) -> None: ...


@dataclass(frozen=True, slots=True)
class FedRead:
    status: str
    known_at: datetime
    documents: tuple[dict[str, object], ...]


def collect_fed_documents(
    writer: FedWriter,
    *,
    now: datetime,
    timeout_s: float = 10.0,
    fetch: Callable[[float], str] | None = None,
) -> FedRead:
    """Read the official feed. Failure returns DATA UNAVAILABLE and writes nothing."""
    if now.tzinfo is None:
        raise ValueError("now must be timezone-aware UTC")
    getter = fetch if fetch is not None else fetch_press_feed
    try:
        body = _read_with_retry(getter, timeout_s)
        rows = parse_feed(body)
    except (httpx.HTTPError, OSError, ValueError, ElementTree.ParseError):
        return FedRead(DATA_UNAVAILABLE, now, ())
    if rows is None:
        return FedRead(DATA_UNAVAILABLE, now, ())
    if rows:
        writer.insert_documents(INSERT_SQL, rows)
    return FedRead("OK", now, tuple(rows))


def fetch_press_feed(timeout_s: float) -> str:
    """GET the official press feed. Another host is refused."""
    if timeout_s <= 0:
        raise ValueError("timeout_s must be positive")
    with httpx.Client(timeout=timeout_s, follow_redirects=True) as client:
        response = client.get(FEED_URL)
        response.raise_for_status()
        if response.url.host != _HOST:
            raise ValueError("unofficial host")
        return response.text


def parse_feed(body: str) -> list[dict[str, object]] | None:
    """Map items the official title types. Skip the rest. No items means unavailable."""
    if not body.strip():
        raise ElementTree.ParseError("empty feed")
    folded = body.casefold()
    if "<!doctype" in folded or "<!entity" in folded:
        raise ElementTree.ParseError("markup declaration refused")
    root = ElementTree.fromstring(body)  # noqa: S314  # nosec B314
    items = list(root.iter("item"))
    if not items:
        return None
    rows: list[dict[str, object]] = []
    for item in items:
        row = _item_row(item)
        if row is not None:
            rows.append(row)
    return rows


def _read_with_retry(fetch: Callable[[float], str], timeout_s: float) -> str:
    @retry(
        retry=retry_if_exception_type((httpx.HTTPError, OSError)),
        stop=stop_after_attempt(3),
        wait=wait_none(),
        reraise=True,
    )
    def _once() -> str:
        return fetch(timeout_s)

    return _once()


def _item_row(item: ElementTree.Element) -> dict[str, object] | None:
    title = _text(item, "title")
    link = _text(item, "link")
    published = _published(item)
    if title is None or link is None or published is None:
        return None
    if urlparse(link).hostname != _HOST:
        return None
    doc_type = _doc_type(title)
    if doc_type is None:
        return None
    role, name = _speaker(title)
    identity = f"{doc_type}|{title}|{published.isoformat()}|{link}"
    digest = hashlib.sha256(identity.encode()).hexdigest()
    return {
        "doc_type": doc_type,
        "title": title,
        "speaker_role": role,
        "speaker_name": name,
        "meeting_date": None,
        "published_at": published,
        "source_url": link,
        "content_hash": digest,
        "text_ref": link,
    }


def _doc_type(title: str) -> str | None:
    folded = title.casefold()
    if "minutes" in folded:
        return "MINUTES"
    if "projection" in folded or re.search(r"\bsep\b", folded) is not None:
        return "PROJECTION"
    if "speech" in folded:
        return "SPEECH"
    if "testimony" in folded:
        return "TESTIMONY"
    if "fomc statement" in folded:
        return "STATEMENT"
    return None


def _speaker(title: str) -> tuple[str | None, str | None]:
    match = _SPEAKER.search(title)
    if match is None:
        return None, None
    role = _ROLES.get(match.group(1).casefold())
    name = match.group(2).strip(" ,.;:")
    if role is None or not name:
        return None, None
    return role, name


def _published(item: ElementTree.Element) -> datetime | None:
    raw = _text(item, "pubDate")
    if raw is None:
        return None
    try:
        parsed = parsedate_to_datetime(raw)
    except (TypeError, ValueError):
        return None
    if parsed.tzinfo is None:
        return None
    return parsed


def _text(item: ElementTree.Element, tag: str) -> str | None:
    node = item.find(tag)
    if node is None or node.text is None:
        return None
    value = node.text.strip()
    if not value:
        return None
    return value
