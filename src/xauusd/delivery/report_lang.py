"""A–J headings in English or Bangla. Body text is not translated. No order."""

from __future__ import annotations

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
_EN = {
    "A": "Macro",
    "B": "Fundamental",
    "C": "News",
    "D": "Institutional",
    "E": "Technical",
    "F": "Scores",
    "G": "Position and risk",
    "H": "Model views",
    "I": "Philosophy checks",
    "J": "Next update",
}
_BN = {
    "A": "\u09ae\u09cd\u09af\u09be\u0995\u09cd\u09b0\u09cb",
    "B": "\u09ab\u09be\u09a8\u09cd\u09a1\u09be\u09ae\u09c7\u09a8\u09cd\u099f\u09be\u09b2",
    "C": "\u09a8\u09bf\u0989\u099c",
    "D": "\u0987\u09a8\u09b8\u09cd\u099f\u09bf\u099f\u09bf\u0989\u09b6\u09a8\u09be\u09b2",
    "E": "\u099f\u09c7\u0995\u09a8\u09bf\u0995\u09cd\u09af\u09be\u09b2",
    "F": "\u09b8\u09cd\u0995\u09cb\u09b0",
    "G": "\u09aa\u099c\u09bf\u09b6\u09a8 \u0993 \u099d\u09c1\u0981\u0995\u09bf",
    "H": "\u09ae\u09a1\u09c7\u09b2",
    "I": "\u099a\u09c7\u0995\u09b2\u09bf\u09b8\u09cd\u099f",
    "J": "\u09aa\u09b0\u09c7\u09b0 \u0986\u09aa\u09a1\u09c7\u099f",
}


def section_line(letter: str, body: str | None, *, language: str) -> str:
    """Heading follows language. Empty body stays DATA UNAVAILABLE in both."""
    key = letter.strip().upper()
    titles = _EN if language == "en" else _BN if language == "bn" else None
    if titles is None or key not in titles:
        return DATA_UNAVAILABLE
    text = DATA_UNAVAILABLE if body is None or not body.strip() else body.strip()
    return f"{key}. {titles[key]}: {text}"
