"""Official Fed press feed only. Fixture names must not live in production code."""

from datetime import UTC, datetime
from pathlib import Path

import httpx

from xauusd.data.fed_docs import DATA_UNAVAILABLE, INSERT_SQL, collect_fed_documents

NOW = datetime(2026, 12, 17, 8, 0, tzinfo=UTC)
FIXTURE_NAME = "Ada Example"
SOURCE = Path(__file__).resolve().parents[2] / "src" / "xauusd" / "data" / "fed_docs.py"

FEED = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel>
<item>
  <title>Speech by Chair {FIXTURE_NAME} on the outlook</title>
  <link>https://www.federalreserve.gov/newsevents/speech/example20261216a.htm</link>
  <pubDate>Wed, 16 Dec 2026 15:00:00 GMT</pubDate>
</item>
<item>
  <title>Beige Book</title>
  <link>https://www.federalreserve.gov/monetarypolicy/beigebook202612.htm</link>
  <pubDate>Wed, 16 Dec 2026 16:00:00 GMT</pubDate>
</item>
<item>
  <title>FOMC statement</title>
  <link>https://www.federalreserve.gov/newsevents/pressreleases/monetary20261216a.htm</link>
</item>
<item>
  <title>Minutes of the Federal Open Market Committee</title>
  <link>https://www.federalreserve.gov/monetarypolicy/fomcminutes20261216.htm</link>
  <pubDate>Wed, 16 Dec 2026 18:00:00 GMT</pubDate>
</item>
<item>
  <title>Summary of Economic Projections</title>
  <link>https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261216.htm</link>
  <pubDate>Wed, 16 Dec 2026 18:05:00 GMT</pubDate>
</item>
<item>
  <title>Testimony by Vice Chair {FIXTURE_NAME}</title>
  <link>https://www.federalreserve.gov/newsevents/testimony/example20261216a.htm</link>
  <pubDate>Tue, 15 Dec 2026 14:00:00 GMT</pubDate>
</item>
<item>
  <title>Speech by Governor Off Host</title>
  <link>https://example.com/speech</link>
  <pubDate>Mon, 14 Dec 2026 14:00:00 GMT</pubDate>
</item>
</channel></rss>
"""


class MemoryWriter:
    def __init__(self) -> None:
        self.rows: list[dict[str, object]] = []
        self.sql: str | None = None

    def insert_documents(self, sql: str, rows: list[dict[str, object]]) -> None:
        self.sql = sql
        self.rows.extend(rows)


def test_maps_official_titles_and_copies_the_fixture_name() -> None:
    writer = MemoryWriter()
    result = collect_fed_documents(writer, now=NOW, fetch=lambda _timeout: FEED)
    assert result.status == "OK"
    assert result.known_at == NOW
    kinds = [row["doc_type"] for row in writer.rows]
    assert kinds == ["SPEECH", "MINUTES", "PROJECTION", "TESTIMONY"]
    speech = writer.rows[0]
    assert speech["speaker_role"] == "Chair"
    assert speech["speaker_name"] == FIXTURE_NAME
    assert speech["published_at"] == datetime(2026, 12, 16, 15, 0, tzinfo=UTC)
    assert writer.sql == INSERT_SQL
    assert "known_at" not in INSERT_SQL
    assert "macro.fed_documents" in INSERT_SQL
    assert "macro.fed_tone" not in INSERT_SQL
    assert FIXTURE_NAME not in SOURCE.read_text(encoding="utf-8")


def test_failure_inserts_nothing() -> None:
    writer = MemoryWriter()

    def boom(_timeout: float) -> str:
        raise httpx.ConnectError("down")

    result = collect_fed_documents(writer, now=NOW, fetch=boom)
    assert result.status == DATA_UNAVAILABLE
    assert result.known_at == NOW
    assert writer.rows == []

    empty = collect_fed_documents(
        writer, now=NOW, fetch=lambda _timeout: "<rss><channel></channel></rss>"
    )
    assert empty.status == DATA_UNAVAILABLE
    bad = collect_fed_documents(writer, now=NOW, fetch=lambda _timeout: "<rss>")
    assert bad.status == DATA_UNAVAILABLE
    assert writer.rows == []


def test_retries_then_stores() -> None:
    calls = {"n": 0}

    def flaky(_timeout: float) -> str:
        calls["n"] += 1
        if calls["n"] < 3:
            raise httpx.TimeoutException("slow")
        return FEED

    writer = MemoryWriter()
    result = collect_fed_documents(writer, now=NOW, fetch=flaky)
    assert result.status == "OK"
    assert calls["n"] == 3
    assert len(writer.rows) == 4


def test_production_source_has_no_tone_or_trade() -> None:
    lowered = SOURCE.read_text(encoding="utf-8").lower()
    for banned in ("hawkish", "dovish", "fed_tone", "buy", "sell", "order_send"):
        assert banned not in lowered
    assert "www.federalreserve.gov/feeds/press_all.xml" in lowered
