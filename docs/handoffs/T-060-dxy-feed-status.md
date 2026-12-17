# Handoff — T-060 DXY feed status
Done: `feed_status("dxy", tick=Decimal(...))` is not `DATA UNAVAILABLE`. Missing tick stays `DATA UNAVAILABLE`. `macro`, `calendar`, `news`, `yields`, `cot`, `futures`, `sentiment` stay `DATA UNAVAILABLE`. No HTTP, no order. `pytest tests/data/test_feeds.py`: 20 passed. ruff and mypy clean.
Not done: wiring `collect_dxy` into `feed_status`. Other feed collectors.
Decisions: optional `tick: Decimal | None = None`; a Decimal DXY tick returns `OK`. `feed_status("dxy")` with no tick stays the T-041 gate.
Risks: callers that never pass `tick` still see DXY unavailable.
Next agent should: reviewer on `feat/T-060-dxy-feed-status`, different model. Do not merge.
