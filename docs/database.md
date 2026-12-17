# Database design

Accepted from the owner paste on 17 Dec 2026. Live data is PostgreSQL. Backtest archive is Parquet plus DuckDB. Redis is cache only. ClickHouse and TimescaleDB stay out.

Enums are text plus CHECK. No PostgreSQL ENUM type (ADR-0004). Product labels keep their spaces: `NO TRADE`, `DATA UNAVAILABLE`, `SUPER STRONG`, `NOT VALIDATED`.

pgvector waits. Fed chunks do not store an embedding yet.

Migration `20261217_0002` creates the first tables for ops versions, market candles, macro releases and COT, news articles, analysis snapshots, AI runs, signals, journal trades, and paper runs. Append-only tables revoke UPDATE and DELETE. Collectors, the four-model vote rule, and the backtest engine are not in this design.

Ops tables for migration `20261217_0003` are specified only in `tasks/T-034-ops-tables.md`. Market tables for `20261217_0004` are specified only in `tasks/T-035-market-tables.md`. Signal child tables for `20261217_0005` are specified only in `tasks/T-036-signal-children.md`. Analysis output tables for `20261217_0006` are specified only in `tasks/T-037-analysis-outputs.md`. News and macro extra tables for `20261217_0007` are specified only in `tasks/T-038-news-macro.md`. Eval, perf, and screenshot tables for `20261217_0008` are specified only in `tasks/T-039-eval-perf.md`.
