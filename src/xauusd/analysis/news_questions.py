"""Twelve news questions. Answers stay empty until a licence fills them. No fetch."""

from __future__ import annotations

from dataclasses import dataclass

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
QUESTIONS = (
    "What happened?",
    "Why did it happen?",
    "What is the economic importance?",
    "Which currencies can it affect?",
    "What is the possible USD effect?",
    "What is the possible gold effect?",
    "What did the market expect?",
    "Did the print match that expectation?",
    "Was it already in the price?",
    "How did price react?",
    "Is the effect temporary or lasting?",
    "Does it conflict with other data?",
)


@dataclass(frozen=True, slots=True)
class NewsAnswer:
    question: str
    answer: str


def news_answers() -> tuple[NewsAnswer, ...]:
    """Questions only. No headline is fetched and no answer is invented."""
    return tuple(NewsAnswer(text, DATA_UNAVAILABLE) for text in QUESTIONS)
