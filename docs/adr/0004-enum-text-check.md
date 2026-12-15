# ADR-0004: Enums are text plus CHECK
Status: accepted
## Context
Database design section 2 stores enums as text plus a CHECK constraint. The sample DDL in later sections uses a PostgreSQL ENUM type.
## Decision
Use text plus CHECK. Do not create PostgreSQL ENUM types. `data_status` is LIVE, DELAYED, STALE, MISSING, VERIFIED.
## Consequences
T-020 is unblocked. Later migrations follow the same rule.
