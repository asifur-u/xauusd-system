"""Headings switch language. The unavailable token stays English."""

from xauusd.delivery.report_lang import DATA_UNAVAILABLE, section_line


def test_english_and_bangla_headings() -> None:
    assert section_line("A", None, language="en") == f"A. Macro: {DATA_UNAVAILABLE}"
    assert section_line("A", None, language="bn") == f"A. ম্যাক্রো: {DATA_UNAVAILABLE}"


def test_body_is_copied_not_rewritten() -> None:
    line = section_line("C", "DATA UNAVAILABLE", language="bn")
    assert line == "C. নিউজ: DATA UNAVAILABLE"


def test_unknown_language_is_unavailable() -> None:
    assert section_line("A", "x", language="fr") == DATA_UNAVAILABLE
