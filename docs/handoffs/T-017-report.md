# Handoff — T-017
Done: hourly and instant text match the task acceptance criteria. A missing field is DATA UNAVAILABLE. No model key hides model views. `publish_once` sends only when a token is present, and only once per key.
Not done: network send, retry, and Bangla or English templates. Requirements 15.3 and 15.4 are not files in the repo.
Decisions: the task acceptance criteria were the spec.
Risks: none in the dedupe store. `publish_once` and `deliver_once` share one key set.
Next agent should: merge the PR. A real network send is still out of scope.
