"""Every section runs on the hour. Missing input stays DATA UNAVAILABLE. No order."""

from __future__ import annotations

from datetime import datetime, timedelta
from decimal import Decimal

from xauusd.ai.consensus import vote  # type: ignore[import-untyped]
from xauusd.ai.cost_guard import daily_cap_usd  # type: ignore[import-untyped]
from xauusd.ai.lenses import lens_answer  # type: ignore[import-untyped]
from xauusd.analysis.bias_regime import fundamental_bias, macro_regime  # type: ignore[import-untyped]
from xauusd.analysis.cot_rank import rank_cot  # type: ignore[import-untyped]
from xauusd.analysis.dollar_yield import dollar_yield_board  # type: ignore[import-untyped]
from xauusd.analysis.news_questions import news_answers  # type: ignore[import-untyped]
from xauusd.analysis.quant_stats import quant_stats  # type: ignore[import-untyped]
from xauusd.analysis.sessions import session_stats  # type: ignore[import-untyped]
from xauusd.analysis.surprise import event_surprise  # type: ignore[import-untyped]
from xauusd.data.calendar import load_calendar  # type: ignore[import-untyped]
from xauusd.data.crypto_candles import collect_crypto  # type: ignore[import-untyped]
from xauusd.data.fx_pairs import read_fx_pairs  # type: ignore[import-untyped]
from xauusd.data.gram_dex import collect_gram  # type: ignore[import-untyped]
from xauusd.data.news_headlines import load_headlines  # type: ignore[import-untyped]
from xauusd.data.volume_label import label_mt5_volume  # type: ignore[import-untyped]
from xauusd.delivery.feed_health import feed_health  # type: ignore[import-untyped]
from xauusd.delivery.journal import record_mark  # type: ignore[import-untyped]
from xauusd.delivery.report_lang import section_line  # type: ignore[import-untyped]
from xauusd.risk.asset_config import load_asset  # type: ignore[import-untyped]
from xauusd.risk.streak import apply_streak  # type: ignore[import-untyped]
from xauusd.signals.chosen import evaluate_candidate_c  # type: ignore[import-untyped]
from xauusd.signals.structure_levels import structure_levels  # type: ignore[import-untyped]
from xauusd.validation.backtest import CostSet, run_backtest  # type: ignore[import-untyped]
from xauusd.validation.category_stats import category_stats  # type: ignore[import-untyped]
from xauusd.validation.performance import performance  # type: ignore[import-untyped]
from xauusd.validation.smoke import start_smoke  # type: ignore[import-untyped]

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
NO_TRADE = "NO TRADE"
SECTIONS = (
    "dollar_yield",
    "cot",
    "surprise",
    "bias",
    "regime",
    "quant",
    "sessions",
    "news_questions",
    "lenses",
    "fx",
    "calendar",
    "headlines",
    "gram",
    "crypto",
    "volume",
    "feeds",
    "categories",
    "performance",
    "streak",
    "cap",
    "consensus",
    "asset",
    "levels",
    "chosen",
    "backtest",
    "smoke",
    "headings",
    "journal",
    "decision",
)


def compose_sections(now: datetime, **_: object) -> dict[str, str]:
    """Call each module with no fresh payload. Does not invent a number or a trade."""
    if now.utcoffset() != timedelta(0):
        raise ValueError("now must be timezone-aware UTC")
    one = Decimal("1")
    levels = structure_levels(())
    chosen = evaluate_candidate_c(
        weekly=None,
        daily=None,
        h4=None,
        swings=None,
        leg_start=one,
        leg_end=one,
        price=one,
        m15_with_trend=False,
        adx_h1=None,
        atr_h1=None,
        costs=one,
        prior_h1_extreme=one,
        h1_close=None,
        now=now,
        price_time=now,
    )
    rows = {
        "dollar_yield": dollar_yield_board(
            now, dxy=None, two_y=None, ten_y=None, real_yield=None
        ).status,
        "cot": rank_cot(None, as_of=now.date()).status,
        "surprise": event_surprise(
            now,
            actual=None,
            forecast=None,
            previous=None,
            revised_previous=None,
            known_at=None,
        ).status,
        "bias": fundamental_bias(prior=None, proposed=None, prints=0).status,
        "regime": macro_regime(inflation=None, growth=None, policy=None).status,
        "quant": quant_stats(None, model_version="").status,
        "sessions": _join(session_stats(now, None, None), "name"),
        "news_questions": _join(news_answers(), "answer"),
        "lenses": lens_answer(),
        "fx": _join(read_fx_pairs(now, None), "symbol"),
        "calendar": load_calendar(now, None).status,
        "headlines": _text(load_headlines(now)),
        "gram": _text(collect_gram(contract=None, transport=None, now=now)),
        "crypto": _text(collect_crypto("BTCUSDT", exchange=None, transport=None, now=now)),
        "volume": label_mt5_volume(None).status,
        "feeds": feed_health(None).status,
        "categories": _join(category_stats(None), "status"),
        "performance": performance(None).status,
        "streak": apply_streak(one, losses=None, cut_pct=None, after_n=None).status,
        "cap": DATA_UNAVAILABLE if daily_cap_usd() is None else "OK",
        "consensus": vote(None, keyed=0).status,
        "asset": load_asset("XAUUSD").status,
        "levels": levels.bos,
        "chosen": chosen.decision,
        "backtest": run_backtest((), CostSet(None, None, None)).label,
        "smoke": start_smoke().label,
        "headings": section_line("A", None, language="en"),
        "journal": _text(
            record_mark("/took", signal_id="s", chat_id=0, whitelist=frozenset(), now=now)
        ),
        "decision": NO_TRADE,
    }
    if tuple(rows) != SECTIONS:
        raise RuntimeError("a section was dropped")
    return rows


def _join(rows: object, field: str) -> str:
    if not isinstance(rows, tuple) or not rows:
        return DATA_UNAVAILABLE
    parts: list[str] = []
    for item in rows:
        value = getattr(item, field)
        extra = getattr(item, "status", None)
        if extra is not None and field != "status":
            parts.append(f"{value}:{extra}")
        else:
            parts.append(str(value))
    return "; ".join(parts)


def _text(value: object) -> str:
    if isinstance(value, str):
        return value
    return DATA_UNAVAILABLE
