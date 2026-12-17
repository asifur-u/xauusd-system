"""Schema lock for migration 0008. No live Postgres required."""

from pathlib import Path

MIGRATION = (
    Path(__file__).resolve().parents[2]
    / "migrations"
    / "versions"
    / "20261217_0008_eval_perf.py"
)
CORE = (
    Path(__file__).resolve().parents[2]
    / "migrations"
    / "versions"
    / "20261217_0002_core_schemas.py"
)

_NEW = (
    "ai.consensus",
    "ai.eval_sets",
    "ai.eval_cases",
    "ai.eval_runs",
    "ai.eval_results",
    "journal.screenshots",
    "perf.daily_metrics",
    "perf.score_bucket_stats",
    "perf.model_scorecard",
    "perf.postmortems",
)

_EXISTING = (
    "ai.model_registry",
    "ai.prompts",
    "ai.prompt_sets",
    "ai.model_runs",
    "journal.trades",
    "perf.paper_runs",
    "signals.signals",
    "analysis.snapshots",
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
    assert 'revision: str = "20261217_0008"' in source
    assert 'down_revision: str | None = "20261217_0007"' in source
    core = CORE.read_text(encoding="utf-8")
    assert "CREATE TABLE analysis.snapshots (\n    id uuid PRIMARY KEY" in core
    assert "CREATE TABLE ai.model_registry (\n    id uuid PRIMARY KEY" in core
    assert "CREATE TABLE ai.prompt_sets (\n    id uuid PRIMARY KEY" in core
    assert "CREATE TABLE signals.signals (\n    id uuid PRIMARY KEY" in core
    assert (
        "CREATE TABLE journal.trades (\n    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY"
        in core
    )
    assert "CREATE TABLE ai.eval" not in core


def test_ten_tables_only() -> None:
    sql = _upgrade_sql()
    for table in _NEW:
        assert f"CREATE TABLE {table} " in sql
    assert sql.count("CREATE TABLE ") == 10
    for existing in _EXISTING:
        assert f"CREATE TABLE {existing}" not in sql
    assert "CREATE TYPE" not in sql
    assert "CREATE VIEW" not in sql.upper()
    assert "bytea" not in sql.lower()
    assert "float" not in sql.lower()
    assert "double precision" not in sql.lower()
    assert "NOT VALIDATED" not in sql
    assert "REFRESH" not in sql.upper()
    assert "TRIGGER" not in sql.upper()
    assert "win probability" not in sql.lower()


def test_checks_types_and_keys() -> None:
    sql = _upgrade_sql()
    assert "CHECK (result IN ('BUY', 'SELL', 'NO TRADE'))" in sql
    assert "CHECK (bucket IN ('0-59', '60-69', '70-79', '80-89', '90-100'))" in sql
    assert "id uuid PRIMARY KEY DEFAULT gen_random_uuid()" in sql
    assert sql.count("id uuid PRIMARY KEY DEFAULT gen_random_uuid()") == 4
    assert "PRIMARY KEY (run_id, case_id)" in sql
    assert "date date PRIMARY KEY" in sql
    assert "PRIMARY KEY (rule_version, bucket)" in sql
    assert "PRIMARY KEY (model_id, period)" in sql
    assert sql.count("id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY") == 2
    assert "timestamptz" in sql
    assert "numeric(7, 4)" in sql
    assert "numeric(10, 4)" in sql
    assert "numeric(12, 2)" in sql
    assert "win_rate numeric(7, 4)" in sql
    assert sql.count("win_rate numeric(7, 4)") == 2
    assert "valid_rate numeric(7, 4)" in sql
    assert "number_error_rate numeric(7, 4)" in sql
    assert "direction_agree_rate numeric(7, 4)" in sql
    assert "veto_useful_rate numeric(7, 4)" in sql
    assert "avg_r numeric(10, 4)" in sql
    assert "expectancy numeric(10, 4)" in sql
    assert "max_dd_r numeric(10, 4)" in sql
    assert "ci_low numeric(10, 4)" in sql
    assert "ci_high numeric(10, 4)" in sql
    assert "cost_usd numeric(12, 2)" in sql
    snapshot_fk = (
        "snapshot_id uuid NOT NULL REFERENCES analysis.snapshots (id) ON DELETE RESTRICT"
    )
    assert snapshot_fk in sql
    assert "set_id uuid NOT NULL REFERENCES ai.eval_sets (id) ON DELETE RESTRICT" in sql
    assert sql.count("set_id uuid NOT NULL REFERENCES ai.eval_sets (id) ON DELETE RESTRICT") == 2
    model_fk = "model_id uuid NOT NULL REFERENCES ai.model_registry (id) ON DELETE RESTRICT"
    assert model_fk in sql
    assert sql.count(model_fk) == 2
    prompt_fk = "prompt_set_id uuid NOT NULL REFERENCES ai.prompt_sets (id) ON DELETE RESTRICT"
    assert prompt_fk in sql
    assert "run_id uuid NOT NULL REFERENCES ai.eval_runs (id) ON DELETE RESTRICT" in sql
    assert "case_id uuid NOT NULL REFERENCES ai.eval_cases (id) ON DELETE RESTRICT" in sql
    trade_fk = "trade_id bigint NOT NULL REFERENCES journal.trades (id) ON DELETE RESTRICT"
    assert trade_fk in sql
    signal_fk = "signal_id uuid NOT NULL REFERENCES signals.signals (id) ON DELETE RESTRICT"
    assert signal_fk in sql
    assert "UNIQUE (snapshot_id, rule_version)" in sql
    assert "UNIQUE (name, version)" in sql
    assert "UNIQUE (set_id, case_key)" in sql
    assert "votes jsonb" in sql
    assert "votes jsonb NOT NULL" not in sql
    assert "metrics jsonb" in sql
    assert "metrics jsonb NOT NULL" not in sql
    assert "note text" in sql
    assert "note text NOT NULL" not in sql
    assert "lesson text" in sql
    assert "lesson text NOT NULL" not in sql
    assert "rule_change_proposed text" in sql
    assert "rule_change_proposed text NOT NULL" not in sql
    assert "file_ref text" in sql
    assert "file_ref text NOT NULL" not in sql
    assert "labeled_by text" in sql
    assert "labeled_by text NOT NULL" not in sql
    assert "created_by text" in sql
    assert "created_by text NOT NULL" not in sql
    assert "label text" in sql
    assert "label text NOT NULL" not in sql
    assert "rule_version text NOT NULL" in sql
    assert "result text NOT NULL" in sql
    assert "name text NOT NULL" in sql
    assert "version text NOT NULL" in sql
    assert "case_key text NOT NULL" in sql
    assert "bucket text NOT NULL" in sql
    assert "period text NOT NULL" in sql
    assert "timestamp without time zone" not in sql
    sets = sql.index("CREATE TABLE ai.eval_sets")
    cases = sql.index("CREATE TABLE ai.eval_cases")
    runs = sql.index("CREATE TABLE ai.eval_runs")
    results = sql.index("CREATE TABLE ai.eval_results")
    assert sets < cases < results
    assert sets < runs < results


def test_downgrade_children_first() -> None:
    source = _source()
    down = source[source.index("_DOWNGRADE_SQL") :]
    for table in _NEW:
        assert f"DROP TABLE IF EXISTS {table}" in down
    for existing in _EXISTING:
        assert f"DROP TABLE IF EXISTS {existing}" not in down
    assert down.index("DROP TABLE IF EXISTS ai.eval_results") < down.index(
        "DROP TABLE IF EXISTS ai.eval_runs"
    )
    assert down.index("DROP TABLE IF EXISTS ai.eval_results") < down.index(
        "DROP TABLE IF EXISTS ai.eval_cases"
    )
    assert down.index("DROP TABLE IF EXISTS ai.eval_cases") < down.index(
        "DROP TABLE IF EXISTS ai.eval_sets"
    )
    assert down.index("DROP TABLE IF EXISTS ai.eval_runs") < down.index(
        "DROP TABLE IF EXISTS ai.eval_sets"
    )
