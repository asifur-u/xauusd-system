"""Ten research checklists. Questions only. No entry rule and no score."""

from __future__ import annotations

from dataclasses import dataclass

DATA_UNAVAILABLE = "DATA UNAVAILABLE"


@dataclass(frozen=True, slots=True)
class Lens:
    name: str
    questions: tuple[str, ...]


_LENSES: tuple[Lens, ...] = (
    Lens("George Soros", ("What policy is in force?", "Where do print and expectations differ?")),
    Lens("Stanley Druckenmiller", ("What is the macro theme?", "Do fundamentals and structure agree")),
    Lens("Bill Lipschutz", ("What is the rate differential?", "Is size inside the risk cap?")),
    Lens("Bruce Kovner", ("What is the thesis?", "Is leverage capped?")),
    Lens("Andrew Krieger", ("How is the currency valued?", "What did policy just change?")),
    Lens("Paul Tudor Jones", ("What is the higher-timeframe trend?", "Where does the cycle sit?")),
    Lens("Michael Marcus", ("What is the crowd doing?", "Is waiting the right call?")),
    Lens("John R. Taylor Jr.", ("Which statistic is verified?", "What is the sample size?")),
    Lens("Joe Lewis", ("Which global event is live?", "What is still missing?")),
    Lens("Kathy Lien", ("What did the central bank decide?", "What is on the calendar?")),
)


def trader_lenses() -> tuple[Lens, ...]:
    """Return the ten named checklists. Stance and score stay out of this module."""
    return _LENSES


def lens_answer() -> str:
    """Checklist text is not a filled answer. Answers stay DATA UNAVAILABLE."""
    return DATA_UNAVAILABLE
