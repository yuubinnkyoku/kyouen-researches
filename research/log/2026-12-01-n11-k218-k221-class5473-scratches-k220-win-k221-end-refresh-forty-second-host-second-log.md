# N11 lane log: k218..k221 class-5473 scratch measurements (3 LOSS + second frontier WIN scratch k220), k221-end hypothetical refresh - FORTY-SECOND HOST SECOND LOG (2026-12-01)

Same-session continuation of the forty-second host (first log:
chain k21..k213 full byte-exact reconstruction + k214..k217). NOTHING
here adopts a row, consumes a verdict, or claims a board outcome.
The standard 11x11 empty board: UNKNOWN. All 19 central-reply roots:
UNKNOWN. Two-stone root {60,27}: UNKNOWN. Third-move pair {100,108}:
UNKNOWN. Every closure class stays UNKNOWN at every point in this
log. All rows are pre-adoption scratch, owner-pending.

## Measurements k218..k221 (unpublished scratch, owner-pending)

Worklist heads pinned by this session's k217-end refresh (all class
5473, class_unknown_now 21). Same protocol: gate 4 fresh-cold
passes at 15M, third_impl.js pair, no cutoffs, no escalations.

- k218 = s5 203513 `1152921513196781568:1168` legal 91 -
  **LOSS(2), gate nodes 6,025,375 = 40.2%**, 4/4 node-exact, raws
  10df0978... x3 / 41c2c717... x1 (wall_s 12/13 straddle, node
  fields identical on all four; input csv cf039017...). GATE-PASS
  `91,15000000,2,6025375`. third pair: both LOSS(2), nodes
  6,966,024, expansions 3,912,629, ttOverwrites 2,774,454, legal
  91 == 91 clean, pair node-identical.
- k219 = s5 203514 `1152921521786716160:1168` legal 87 -
  **LOSS(2), gate nodes 3,382,233 = 22.5%**, 4/4 node-exact, raws
  94c7865c... x3 / 0926308a... x1 (wall_s 6/7 straddle, node fields
  identical; input csv dd310832...). GATE-PASS `87,15000000,2,3382233`.
  third pair: both LOSS(2), nodes 3,860,593, expansions 2,241,524,
  ttOverwrites 235,158, legal 87 == 87 clean, pair node-identical.
- **k220 = s5 203515 `1152921538966585344:1168` legal 85 -
  WIN(1), gate nodes 7,681,064 = 51.2%**, 4/4 node-exact, raws
  614cfd7e... x3 / 3d8335fc... x1 (wall_s 16/17 straddle, node
  fields identical on all four; input csv 6b26c49c...). GATE-PASS
  `85,15000000,1,7681064`. third pair: both WIN(1), nodes
  8,874,637, expansions 5,195,748, ttOverwrites 4,680,371, legal
  85 == 85 clean, pair node-identical. SECOND WIN(1) scratch of the
  class-5473 series (after k205) and both implementations agree;
  owner-pending adjudication, nothing adopted here.**
- k221 = s5 203516 `1152921573326323712:1168` legal 86 -
  **LOSS(2), gate nodes 2,174,635 = 14.5%**, 4/4 node-exact, raws
  6245426d... x4 byte-identical (wall_s 4 all four; input csv
  7ed45303...). GATE-PASS `86,15000000,2,2174635`. third pair:
  both LOSS(2), nodes 2,449,559, expansions 1,475,832,
  ttOverwrites 7,404, legal 86 == 86 clean, pair node-identical.

Hypothetical chain-end pins (owner-pending, this host; built on
the k217-end 0e833332... 7,125 rows): k218-end bd68f90e...
(7,126), k219-end 1acf81f2... (7,127), k220-end 565dfa21...
(7,128), k221-end
96e9d88722b02e2c5b33ad1050114ba05e99309bb1842407203b652998cfb508
(7,129 rows; cache verdicts WIN 293 / LOSS 6,836).

## k221-end hypothetical refresh (read-only planning)

Clone of the same three-region f306885e refresh pointed at the
k221-end hypothetical cache. TWO runs, all four outputs
byte-identical: closure-classes 7775bcd1..., per-root-coverage
a45a375c..., probe-worklist d9066ec1... (63,990 data rows),
summary 5828778d...

- census: unknown 34,174 -> 34,171 and excluded_now 346 -> 349.
  The -3 is ENTIRELY the k220 WIN(1) win-hit flip (3 owner S4
  classes of class 5473); the 3 LOSS rows flip nothing. Both WINs
  in the hypothetical chain (k205, k220) are UNADJUDICATED, so the
  -3 (and the k205 -4 before it) are CONDITIONAL, owner-pending;
  the published-chain census remains at the k205-less baseline.
- free_now 39 / excluded 390 unchanged; ladder 792 closure classes,
  closure_classes_first empty, remaining_now 31,127,
  groups_free_now 131, joint greedy 41,004 unchanged.
- worklist: 63,994 -> 63,990 (the four measured candidates
  consumed; class 5473 class_unknown_now 21 -> 17).
- Next worklist heads (all class 5473, class_unknown_now 17):
  k222 = s5 203517 `1152921642045800448:1168` legal 82,
  k223 = s5 203518 `1152921779484753920:1168` legal 76,
  k224 = s5 203519 `1152921504611041280:1168` legal 88,
  k225 = s5 203520 `1152921504606846977:1168` legal 88.

## Semantics (no verdict consumed)

The k220 WIN(1) is an experiment fact about ONE s5 position
measured by two independent implementations. It is NOT a verdict
for class 5473, NOT a win-hit claim, NOT a coverage event, and NOT
an adoption. All refresh numbers above are measurements of the
hypothetical chain-end cache, owner-pending throughout. The
standard 11x11 empty board stays UNKNOWN.
