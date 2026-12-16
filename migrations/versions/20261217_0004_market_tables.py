"""Market remainder: broker specs, prices, sessions, calendar, gaps.

Revision ID: 20261217_0004
Revises: 20261217_0003
Create Date: 2026-12-17
"""

from collections.abc import Sequence

from alembic import op  # type: ignore[import-not-found]

revision: str = "20261217_0004"
down_revision: str | None = "20261217_0003"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

_UPGRADE_SQL = """
CREATE TABLE market.broker_specs (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    symbol_id bigint NOT NULL REFERENCES market.symbols (id) ON DELETE RESTRICT,
    contract_size numeric(18, 2),
    tick_size numeric(18, 5),
    tick_value numeric(12, 2),
    account_currency text,
    volume_min numeric(10, 2),
    volume_max numeric(10, 2),
    volume_step numeric(10, 2),
    digits smallint,
    commission_per_lot numeric(12, 2),
    server_utc_offset_minutes integer,
    valid_from timestamptz NOT NULL,
    valid_to timestamptz,
    spec_hash text,
    UNIQUE (symbol_id, valid_from)
);

CREATE TABLE market.prices (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    symbol_id bigint NOT NULL REFERENCES market.symbols (id) ON DELETE RESTRICT,
    time timestamptz NOT NULL,
    bid numeric(18, 5),
    ask numeric(18, 5),
    spread numeric(18, 5),
    source text NOT NULL,
    data_status text NOT NULL,
    fetched_at timestamptz,
    UNIQUE (symbol_id, source, time),
    CONSTRAINT prices_data_status_check
        CHECK (data_status IN ('LIVE', 'DELAYED', 'STALE', 'MISSING', 'VERIFIED'))
);

CREATE INDEX prices_symbol_time_idx ON market.prices (symbol_id, time DESC);

CREATE TABLE market.sessions (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name text NOT NULL,
    tz text,
    local_start time,
    local_end time,
    weekdays smallint[],
    valid_from timestamptz,
    valid_to timestamptz,
    CONSTRAINT sessions_name_check
        CHECK (name IN ('ASIA', 'LONDON', 'NEW_YORK', 'OVERLAP'))
);

CREATE TABLE market.market_calendar (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    market text NOT NULL,
    date date NOT NULL,
    status text NOT NULL,
    open_time time,
    close_time time,
    note text,
    UNIQUE (market, date),
    CONSTRAINT market_calendar_status_check
        CHECK (status IN ('OPEN', 'CLOSED', 'EARLY_CLOSE'))
);

CREATE TABLE market.data_gaps (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    symbol_id bigint NOT NULL REFERENCES market.symbols (id) ON DELETE RESTRICT,
    timeframe text NOT NULL,
    gap_start timestamptz NOT NULL,
    gap_end timestamptz NOT NULL,
    detected_at timestamptz NOT NULL,
    filled_at timestamptz
);

CREATE INDEX data_gaps_symbol_timeframe_filled_idx
    ON market.data_gaps (symbol_id, timeframe, filled_at);
"""

_DOWNGRADE_SQL = """
DROP TABLE IF EXISTS market.data_gaps;
DROP TABLE IF EXISTS market.market_calendar;
DROP TABLE IF EXISTS market.sessions;
DROP TABLE IF EXISTS market.prices;
DROP TABLE IF EXISTS market.broker_specs;
"""


def upgrade() -> None:
    op.execute(_UPGRADE_SQL)


def downgrade() -> None:
    op.execute(_DOWNGRADE_SQL)
