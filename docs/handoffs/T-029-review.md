# Handoff — T-029
Done: stale not green, pause sends nothing, one dedupe key sends once, missing feed is DATA UNAVAILABLE. The same-hour test failed in the suite because the dedupe set is process-wide. The two hourly test modules clear it for the test and restore it after. 27 tests passed.
Not done: `feat/T-027-seen-file` is not merged. CI is not confirmed. A phone delivery is not confirmed.
Decisions: none.
Risks: a later test can still trip on a shared dedupe key if it does not clear that set.
Next agent should: merge this branch only after CI is green. Do not start a live MT5 read.
