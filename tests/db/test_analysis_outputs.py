"""Schema lock for migration 0006. No live Postgres required."""

from pathlib import Path

MIGRATION = (
    Path(__file__).resolve().parents[2]
    / "migrations"
    / "versions"
    / "20261217_0006_analysis_outputs.py"
)
CORE = (
    Path(__file__).resolve().parents[2]
    / "migrations"
    / "versions"
    / "20261217_0002_core_schemas.py"
)

TABLES = (
    "analysis.technical",
    "analysis.factor_states",
    "analysis.fundamental",
    "analysis.regimes",
    "analysis.quant_models",
    "analysis.quant_results",
    "analysis.session_stats",
    "analysis.lens_results",
)

BIAS = "('STRONG_BULLISH', 'BULLISH', 'NEUTRAL', 'BEARISH', 'STRONG_BEARISH')"
STATUS = "('LIVE', 'DELAYED', 'STALE', 'MISSING', 'VERIFIED')"
SESSIONS = "('ASIA', 'LONDON', 'NEW_YORK', 'OVERLAP')"
VERDICTS = "('SUPPORTS_BUY', 'SUPPORTS_SELL', 'NEUTRAL', 'INSUFFICIENT_DATA')"
SNAPSHOT_FK = "snapshot_id uuid NOT NULL REFERENCES analysis.snapshots (id) ON DELETE RESTRICT"


def _source() -> str:
    return MIGRATION.read_text(encoding="utf-8")


def _upgrade_sql() -> str:
    source = _source()
    start = source.index("_UPGRADE_SQL = ")
    end = source.index("_DOWNGRADE_SQL")
    return source[start:end]


def test_revision_follows_signal_children() -> None:
    source = _source()
    assert 'revision: str = "20261217_0006"' in source
    assert 'down_revision: str | None = "20261217_0005"' in source
    core = CORE.read_text(encoding="utf-8")
    assert "CREATE TABLE analysis.snapshots (\n    id uuid PRIMARY KEY" in core
    assert (
        "CREATE TABLE market.symbols (\n    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY"
        in core
    )
    assert "CREATE TABLE ai.model_runs (\n    id uuid PRIMARY KEY" in core


def test_eight_tables_and_no_snapshot_recreate() -> None:
    sql = _upgrade_sql()
    for table in TABLES:
        assert f"CREATE TABLE {table} " in sql
    assert "CREATE TABLE analysis.snapshots" not in sql
    assert "CREATE TYPE" not in sql


def test_checks_types_and_double_precision_only_where_named() -> None:
    sql = _upgrade_sql()
    compact = " ".join(sql.split())
    assert f"CHECK (bias IN {BIAS})" in compact
    assert compact.count(f"CHECK (bias IN {BIAS})") == 2
    assert f"CHECK (status IN {STATUS})" in compact
    assert "CHECK (factor_code" not in sql
    assert "CHECK (regime_label" not in sql
    assert "CHECK (inflation_state" not in sql
    assert "CHECK (growth_state" not in sql
    assert "CHECK (policy_stance" not in sql
    assert "CHECK (cycle_phase" not in sql
    assert f"CHECK (session_name IN {SESSIONS})" in compact
    assert f"CHECK (verdict IN {VERDICTS})" in compact
    assert "CHECK (lens" not in sql
    assert "numeric(18, 5)" in sql
    assert "numeric(7, 4)" in sql
    assert "timestamptz" in sql
    assert "jsonb" in sql
    assert "timestamp without time zone" not in sql
    assert "float" not in sql.lower()
    for column in (
        "atr double precision",
        "momentum double precision",
        "current_value double precision",
        "trend_5d double precision",
        "trend_20d double precision",
        "range_to_atr double precision",
        "volume_proxy double precision",
    ):
        assert column in sql
    assert sql.lower().count("double precision") == 7


def test_keys_indexes_and_nullability() -> None:
    sql = _upgrade_sql()
    assert sql.count(SNAPSHOT_FK) == 7
    assert (
        "snapshot_id"
        not in sql.split("CREATE TABLE analysis.quant_models", 1)[1].split(
            "CREATE TABLE analysis.quant_results", 1
        )[0]
    )
    assert "symbol_id bigint NOT NULL REFERENCES market.symbols (id) ON DELETE RESTRICT" in sql
    assert "timeframe text NOT NULL" in sql
    assert "bias text NOT NULL" in sql
    assert "factor_code text NOT NULL" in sql
    assert "status text NOT NULL" in sql
    assert "name text NOT NULL" in sql
    assert "version text NOT NULL" in sql
    assert (
        "model_id bigint NOT NULL REFERENCES analysis.quant_models (id) ON DELETE RESTRICT" in sql
    )
    assert "session_name text NOT NULL" in sql
    assert "lens text NOT NULL" in sql
    assert "verdict text NOT NULL" in sql
    assert "UNIQUE (snapshot_id, symbol_id, timeframe)" in sql
    assert "UNIQUE (snapshot_id, factor_code)" in sql
    assert "UNIQUE (snapshot_id)" in sql
    assert "UNIQUE (name, version)" in sql
    assert "UNIQUE (snapshot_id, model_id)" in sql
    assert "UNIQUE (snapshot_id, session_name)" in sql
    assert "UNIQUE (snapshot_id, lens)" in sql
    assert (
        "previous_regime_id bigint NULL REFERENCES analysis.regimes (id) ON DELETE RESTRICT" in sql
    )
    assert "previous_regime_id bigint NOT NULL" not in sql
    assert "model_run_id uuid NULL REFERENCES ai.model_runs (id) ON DELETE RESTRICT" in sql
    assert "model_run_id uuid NOT NULL" not in sql
    assert "ON analysis.regimes (started_at)" in sql
    assert "id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY" in sql
    assert sql.count("id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY") == 8
    assert "last_candle_time timestamptz" in sql
    assert "last_candle_time timestamptz NOT NULL" not in sql
    assert "started_at timestamptz" in sql
    assert "started_at timestamptz NOT NULL" not in sql
    assert "created_at timestamptz" in sql
    assert "created_at timestamptz NOT NULL" not in sql
    assert "limitations text" in sql
    assert "limitations text NOT NULL" not in sql
    assert "swing_points jsonb" in sql
    assert "swing_points jsonb NOT NULL" not in sql
    quant_models = sql.split("CREATE TABLE analysis.quant_models", 1)[1].split("CREATE TABLE", 1)[0]
    quant_results = sql.split("CREATE TABLE analysis.quant_results", 1)[1]
    assert sql.index("CREATE TABLE analysis.quant_models") < sql.index(
        "CREATE TABLE analysis.quant_results"
    )
    assert "snapshot_id" not in quant_models
    assert "model_id" in quant_results


def test_revoke_and_downgrade() -> None:
    source = _source()
    upgrade = _upgrade_sql()
    for table in TABLES:
        assert f"REVOKE UPDATE, DELETE ON TABLE {table} FROM PUBLIC;" in upgrade
    start = source.index("_DOWNGRADE_SQL")
    down = source[start:]
    for table in TABLES:
        assert f"DROP TABLE IF EXISTS {table}" in down
    assert "analysis.snapshots" not in down
    assert down.index("DROP TABLE IF EXISTS analysis.quant_results") < down.index(
        "DROP TABLE IF EXISTS analysis.quant_models"
    )
    assert down.index("DROP TABLE IF EXISTS analysis.lens_results") < down.index(
        "DROP TABLE IF EXISTS analysis.regimes"
    )
