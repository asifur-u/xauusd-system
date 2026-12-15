# ADR-0003: Swing method is a 5-bar fractal
Status: accepted
## Context
FR-M12-03 requires a named swing method with parameters. The spec allows fractal or ATR. ATR(14) is already a separate field in FR-M12-04.
## Decision
Swings use a Williams fractal: 2 closed bars on the left and 2 on the right. A swing high is a strict high above those four bars. A swing low is a strict low below them. Ties are not swings. A swing exists only once the right-hand bars have closed.

Labels from the previous swing of the same kind: HH, LH, HL, LL. The first swing has no label.

ATR is Wilder, period 14, on closed bars only. Until 14 true ranges exist, ATR is DATA UNAVAILABLE.
## Consequences
T-013 can start. This does not set the stop-loss ATR multiple. That stays out of T-013.
