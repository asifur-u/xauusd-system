"""Named feeds with no source stay unavailable. No HTTP and no vendor."""

from decimal import Decimal

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
LIVE = "LIVE"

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


def feed_status(name: str, tick: Decimal | None = None) -> str:
    """Return DATA UNAVAILABLE unless dxy has a Decimal tick."""
    if name not in FEED_NAMES:
        raise ValueError(f"unknown feed: {name}")
    if name == "dxy" and isinstance(tick, Decimal):
        return LIVE
    return DATA_UNAVAILABLE
