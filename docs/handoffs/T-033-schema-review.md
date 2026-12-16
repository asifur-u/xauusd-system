# T-033 PR #24 review — FAIL (do not merge)
Reviewer: Grok 4.6 (different from parent Grok 4.7). PR author model not visible (commit mahafujriyan / 4bbd15e only).
T-032 category fix is **missing** on PR #24 (`feat/T-030-core-schema` vs origin/main).
Failing lines in `migrations/versions/20261217_0002_core_schemas.py` `signals_category_check`:
`'NO TRADE', 'NORMAL', 'GOOD', 'GREAT', 'STRONG',`
`'SUPER STRONG', 'PERFECT', 'BLOCKED'`
Required category only: NORMAL, GOOD, GREAT, STRONG, SUPER STRONG, PERFECT. `NO TRADE`=direction, `BLOCKED`=state.
Also missing: test that fails if those two extra labels are in the category CHECK.
Otherwise present: text+CHECK (no CREATE TYPE); `NO TRADE` in direction; `NOT VALIDATED`; numeric prices; timestamptz; four REVOKE lines.
Do not merge. Do not apply the migration.
`tasks/T-030-core-schema.md` was not in the checkout; verdict is from the PR diff vs T-032/database.md.
