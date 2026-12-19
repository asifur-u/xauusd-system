"""3 of 4. Split vote is DATA UNAVAILABLE. Decision stays NO TRADE."""

from xauusd.ai.consensus import DATA_UNAVAILABLE, NO_TRADE, Ballot, vote

_BUY = (
    Ballot("ChatGPT", "BUY", "macro"),
    Ballot("Gemini", "BUY", "yields"),
    Ballot("Claude", "BUY", "structure"),
    Ballot("DeepSeek", "SELL", "dollar up"),
)


def test_three_agree_and_dissent_is_kept() -> None:
    board = vote(_BUY, keyed=4)
    assert board.status == "OK"
    assert board.agreed == "BUY"
    assert board.dissent == ("DeepSeek: dollar up",)
    assert board.decision == NO_TRADE


def test_split_is_unavailable() -> None:
    rows = (
        Ballot("ChatGPT", "BUY", "a"),
        Ballot("Gemini", "BUY", "b"),
        Ballot("Claude", "SELL", "c"),
        Ballot("DeepSeek", "SELL", "d"),
    )
    board = vote(rows, keyed=4)
    assert board.status == DATA_UNAVAILABLE
    assert board.decision == NO_TRADE


def test_duplicate_analyst_is_unavailable() -> None:
    rows = (
        Ballot("Claude", "BUY", "a"),
        Ballot("Claude", "BUY", "b"),
        Ballot("Claude", "BUY", "c"),
    )
    board = vote(rows, keyed=3)
    assert board.status == DATA_UNAVAILABLE
    assert board.decision == NO_TRADE


def test_fewer_than_three_keys_is_unavailable() -> None:
    assert vote(_BUY, keyed=2).status == DATA_UNAVAILABLE
