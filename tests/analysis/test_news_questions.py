"""Twelve questions. Every answer is DATA UNAVAILABLE."""

from xauusd.analysis.news_questions import DATA_UNAVAILABLE, news_answers


def test_twelve_unanswered_questions() -> None:
    rows = news_answers()
    assert len(rows) == 12
    assert all(item.answer == DATA_UNAVAILABLE for item in rows)
    blob = " ".join(item.question for item in rows).lower()
    assert "buy" not in blob
    assert "sell" not in blob
