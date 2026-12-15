# Handoff — T-017
Done: hourly and instant text match the task acceptance criteria. A missing field is DATA UNAVAILABLE. No model key hides model views. `publish_once` sends only when a token is present, and only once per key.
Not done: network send, retry, and Bangla or English templates. Requirements 15.3 and 15.4 are not files in the repo.
Decisions: the task acceptance criteria were the spec.
Risks: `publish_once` and `deliver_once` keep separate sent sets, so one key can pass both.
Next agent should: merge the PR, then share one dedupe store before any real send.
