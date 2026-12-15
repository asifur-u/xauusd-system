# ADR-0005: Stop ATR bounds stay unset
Status: accepted
## Context
Check 8 needs a minimum and a maximum ATR multiple. The spec says those live in config. No number was chosen.
## Decision
Do not invent the multiples. If either multiple or ATR is missing, the stop check is DATA UNAVAILABLE and the signal is BLOCKED.
## Consequences
T-016 can run. A green signal still needs both multiples in config later.
