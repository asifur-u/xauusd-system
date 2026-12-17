"""Named feeds with no source stay unavailable. No HTTP and no vendor."""

DATA_UNAVAILABLE = "DATA UNAVAILABLE"

FEED_NAMES = (
    "macro",
    "calendar",
    "news",
    "yields",
    "dxy",
    "cot",
    "futures",
    "sentiment",
)


def feed_status(name: str) -> str:
    """Return DATA UNAVAILABLE for a gated feed name."""
    if name not in FEED_NAMES:
        raise ValueError(f"unknown feed: {name}")
    return DATA_UNAVAILABLE
