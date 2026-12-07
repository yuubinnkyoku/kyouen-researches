# n11 gate-vs-third verdict agreement check (2026-12-07, long-term lane)

Session: 2026-12-07 ~21:15-21:3xZ long-term-lane session (the same
session that published the union coverage census, commit `f848acbe`).

## What happened

1. Built and ran the first system-wide tally of gate-vs-third
   verdict agreement over every lane-era row that has both raw
   records (`rNNN.done` gate df-pn + `rNNN.third.done` third_impl
   pair): 906 rows, 903 direct agreement, 3 discrepancies.
2. All 3 discrepancies (r724, r730, r660) are the same shape: gate
   decisive at the 30M cap, third INDET at its own 30M cap
   (runlimit:cap, 30,000,001 nodes) - a third-side budget boundary,
   not a verdict conflict. Each is resolved by an existing
   node-identical higher-cap third pair whose verdict equals the
   gate verdict: r724/r730 by the 180th third-60M kit (second-host
   verified by the 190th kit), r660 by the 209th lane's exploratory
   100M thirdx pair (run by the parallel session driving that lane).
   Effective agreement: 906/906, unresolved: 0.
3. The check is fail-closed: any unresolved discrepancy or any
   verdict disagreement between the resolving third pair and the
   gate would be printed and would break the 0-conflict claim.

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third
move {100,108}, S2 and every closure class: UNKNOWN at all times.
No verdict consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn bookkeeping.
