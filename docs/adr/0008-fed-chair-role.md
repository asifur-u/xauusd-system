# ADR-0008: Fed Chair is a role, not a hardcoded name
Status: accepted
## Context
The mission spec names one chair. A later chair would make that string a lie. `macro.fed_documents.speaker_role` has no name CHECK.
## Decision
Store the office, not a person baked into the code. Allowed roles when the official page states them: Chair, Vice Chair, Governor, President. Copy `speaker_name` only from that page. No default name in code, tests, or a CHECK constraint.
## Consequences
T-046 can store a speech. A fixture may contain a name. Production code must not.
