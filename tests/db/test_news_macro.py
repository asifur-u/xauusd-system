"""Schema lock for migration 0007. No live Postgres required."""

from pathlib import Path

MIGRATION = (
    Path(__file__).resolve().parents[2]
    / "migrations"
    / "versions"
    / "20261217_0007_news_macro.py"
)
CORE = (
    Path(__file__).resolve().parents[2]
    / "migrations"
    / "versions"
    / "20261217_0002_core_schemas.py"
)

_NEW = (
    "news.clusters",
    "news.impacts",
    "news.reactions",
    "macro.calendar_changes",
    "macro.release_reactions",
    "macro.fed_documents",
    "macro.fed_tone",
    "macro.dollar_data",
    "macro.gold_futures",
)

_EXISTING = (
    "news.sources",
    "news.articles",
    "macro.economic_events",
    "macro.economic_releases",
    "macro.release_revisions",
    "macro.cot_reports",
    "macro.cot_positions",
    "macro.yields",
)


def _source() -> str:
    return MIGRATION.read_text(encoding="utf-8")


def _upgrade_sql() -> str:
    source = _source()
    start = source.index("_UPGRADE_SQL = ")
    end = source.index("_DOWNGRADE_SQL")
    return source[start:end]


def test_revision_and_parent_keys() -> None:
    source = _source()
    assert 'revision: str = "20261217_0007"' in source
    assert 'down_revision: str | None = "20261217_0006"' in source
    core = CORE.read_text(encoding="utf-8")
    articles = (
        "CREATE TABLE news.articles (\n    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY"
    )
    assert articles in core
    assert (
        "CREATE TABLE macro.economic_events (\n"
        "    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY"
    ) in core
    assert (
        "CREATE TABLE macro.economic_releases (\n"
        "    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY"
    ) in core
    assert "CREATE TABLE ai.model_runs (\n    id uuid PRIMARY KEY" in core


def test_nine_tables_only() -> None:
    sql = _upgrade_sql()
    for table in _NEW:
        assert f"CREATE TABLE {table} " in sql
    for existing in _EXISTING:
        assert f"CREATE TABLE {existing}" not in sql
    assert "fed_chunks" not in sql
    assert "embedding" not in sql.lower()
    assert "body" not in sql.lower()
    assert "CREATE TYPE" not in sql


def test_checks_types_and_keys() -> None:
    sql = _upgrade_sql()
    assert "CHECK (verification IN ('VERIFIED', 'SINGLE_SOURCE', 'UNVERIFIED'))" in sql
    assert "CHECK (impact_level IN ('CRITICAL', 'HIGH', 'MEDIUM', 'LOW'))" in sql
    assert "CHECK (usd_effect IN ('UP', 'DOWN', 'NEUTRAL', 'UNKNOWN'))" in sql
    assert "CHECK (duration IN ('TRANSIENT', 'LASTING', 'UNKNOWN'))" in sql
    assert "CHECK (priced_in IN ('LIKELY', 'UNLIKELY', 'UNKNOWN'))" in sql
    assert "CHECK (minutes_after IN (5, 15, 60))" in sql
    assert sql.count("CHECK (minutes_after IN (5, 15, 60))") == 2
    assert "CHECK (asset IN ('XAUUSD', 'DXY', 'US2Y', 'US10Y'))" in sql
    assert (
        "CHECK (doc_type IN ('STATEMENT', 'MINUTES', 'PROJECTION', 'SPEECH', 'TESTIMONY'))"
        in sql
    )
    assert "CHECK (tone IN ('HAWKISH', 'DOVISH', 'NEUTRAL'))" in sql
    assert 'CHECK ("precision" IN (\'EXACT\', \'APPROXIMATE\'))' in sql or (
        "CHECK (\"precision\" IN ('EXACT', 'APPROXIMATE'))" in sql
    )
    assert "CHECK (data_status IN ('LIVE', 'DELAYED', 'STALE', 'MISSING', 'VERIFIED'))" in sql
    assert "timestamptz" in sql
    assert "numeric(18, 5)" in sql
    assert "numeric(18, 2)" in sql
    assert "numeric(8, 2)" in sql
    assert "double precision" in sql
    for name in (
        "strength_score",
        "momentum_5d",
        "momentum_20d",
        "corr_gold_20d",
        "corr_gold_60d",
    ):
        assert f"{name} double precision" in sql
    article_fk = (
        "first_article_id bigint NOT NULL REFERENCES news.articles (id) ON DELETE RESTRICT"
    )
    assert article_fk in sql
    assert "cluster_id bigint NOT NULL REFERENCES news.clusters (id) ON DELETE RESTRICT" in sql
    assert "model_run_id uuid NULL REFERENCES ai.model_runs (id) ON DELETE RESTRICT" in sql
    event_fk = (
        "event_id bigint NOT NULL REFERENCES macro.economic_events (id) ON DELETE RESTRICT"
    )
    assert event_fk in sql
    release_fk = (
        "release_id bigint NOT NULL REFERENCES macro.economic_releases (id) ON DELETE RESTRICT"
    )
    assert release_fk in sql
    document_fk = (
        "document_id bigint NOT NULL REFERENCES macro.fed_documents (id) ON DELETE RESTRICT"
    )
    assert document_fk in sql
    assert (
        "previous_document_id bigint NULL REFERENCES macro.fed_documents (id) ON DELETE RESTRICT"
        in sql
    )
    assert "UNIQUE (cluster_id, model_run_id)" in sql
    assert "UNIQUE (cluster_id, asset, minutes_after)" in sql
    assert "UNIQUE (release_id, asset, minutes_after)" in sql
    assert "content_hash text NOT NULL UNIQUE" in sql
    assert "UNIQUE (document_id)" in sql
    assert "UNIQUE (contract, snapshot_time, source)" in sql
    assert "obs_date date PRIMARY KEY" in sql
    assert "id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY" in sql
    assert sql.count("id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY") == 8
    assert "ON news.clusters (first_published_at DESC)" in sql
    assert "ON news.impacts (impact_level, created_at DESC)" in sql
    assert "ON macro.calendar_changes (event_id)" in sql
    assert '"precision" text NOT NULL' in sql
    assert "speaker_role text" in sql
    assert "CHECK (speaker_role" not in sql
    assert "CHECK (speaker_name" not in sql
    reactions = sql.split("CREATE TABLE news.reactions", 1)[1].split("CREATE TABLE", 1)[0]
    assert "CHECK (asset" not in reactions
    assert "answers jsonb" in sql
    assert "answers jsonb NOT NULL" not in sql
    assert "gold_bullish_reason text" in sql
    assert "gold_bullish_reason text NOT NULL" not in sql
    assert "text_ref text" in sql
    assert "text_ref text NOT NULL" not in sql
    assert "old_value text" in sql
    assert "old_value text NOT NULL" not in sql
    assert "new_value text" in sql
    assert "new_value text NOT NULL" not in sql
    assert "timestamp without time zone" not in sql


def test_append_only_and_downgrade() -> None:
    source = _source()
    upgrade = _upgrade_sql()
    assert "REVOKE UPDATE, DELETE ON TABLE macro.calendar_changes FROM PUBLIC;" in upgrade
    for table in _NEW:
        if table == "macro.calendar_changes":
            continue
        assert f"REVOKE UPDATE, DELETE ON TABLE {table} FROM PUBLIC;" not in upgrade
    down = source[source.index("_DOWNGRADE_SQL") :]
    for table in _NEW:
        assert f"DROP TABLE IF EXISTS {table}" in down
    for existing in _EXISTING:
        assert existing not in down
    assert down.index("DROP TABLE IF EXISTS news.impacts") < down.index(
        "DROP TABLE IF EXISTS news.clusters"
    )
    assert down.index("DROP TABLE IF EXISTS news.reactions") < down.index(
        "DROP TABLE IF EXISTS news.clusters"
    )
    assert down.index("DROP TABLE IF EXISTS macro.fed_tone") < down.index(
        "DROP TABLE IF EXISTS macro.fed_documents"
    )
