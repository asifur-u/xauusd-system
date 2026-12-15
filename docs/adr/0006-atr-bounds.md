# ADR-0006: Proposed stop ATR bounds
Status: accepted
## Context
Check 8 needs a minimum and a maximum ATR multiple. The spec leaves the numbers in config. The owner asked for the gate to be ready.
## Decision
`risk.sl_atr_min` is `1.0` and `risk.sl_atr_max` is `3.0`. Both are proposed, not validated. A blank value stays DATA UNAVAILABLE. A stop outside the band fails the check.
## Consequences
Change the two config strings to change the band. The code does not pick a second pair.
