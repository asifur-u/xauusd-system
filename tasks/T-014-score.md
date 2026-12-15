# T-014 Score and caps
## Goal
A deterministic 0-100 quality score from seven component scores.
Below 70 is NO TRADE. The score is not a win probability.
## FR/AC ids
AC-07, AC-24, RULE-04
## Doc anchors
requirements 12.2-12.7 and 12.9
## Owner | Model tier | Risk tier
signal-dev | T2 | High
## Depends on | Branch
none | feat/T-014-score
## Files allowed to touch
src/xauusd/signals/, tests/signals/
## Acceptance criteria
- Weights: Fundamental 20, News 15, Macro 15, Technical 20, Institutional 10, Entry 10, Risk 10. Decimal only.
- Score = sum(weight * component) / 100. Display half-up. Category uses that integer.
- Bands: below 70 NO TRADE, 70-74 NORMAL, 75-79 GOOD, 80-84 GREAT, 85-89 STRONG, 90-94 SUPER STRONG, 95-100 PERFECT.
- A missing sub-score is 0 and the component is PROVISIONAL or UNAVAILABLE. A gap never scores 100.
- Caps: higher-timeframe conflict or blackout max 69. Any DELAYED or PROVISIONAL max 84. UNAVAILABLE on Fundamental, Technical, Entry, or Risk is BLOCKED. 90+ needs every component at least 75 and all LIVE or VERIFIED. 95+ needs every component at least 85 and no HIGH opposing evidence.
- Fixture scores 78, 70, 80, 85, 60, 90, 75 display 78 GOOD. Win probability text is NOT VALIDATED.
## Out of scope
Swing detection, Telegram, lot size, AI calls
## Stop-and-ask triggers
Missing input, unclear spec, or two failed attempts.
