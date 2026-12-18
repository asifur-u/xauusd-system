"""Ten checklists. No entry rule and no filled answer."""

from xauusd.ai.lenses import DATA_UNAVAILABLE, lens_answer, trader_lenses


def test_ten_named_checklists() -> None:
    rows = trader_lenses()
    assert len(rows) == 10
    assert len({item.name for item in rows}) == 10
    blob = " ".join(q for item in rows for q in item.questions).lower()
    assert "buy" not in blob
    assert "sell" not in blob
    assert "entry" not in blob


def test_answers_are_not_filled() -> None:
    assert lens_answer() == DATA_UNAVAILABLE
