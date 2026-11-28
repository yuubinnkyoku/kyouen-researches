# n11 twenty-second ladder-top escalation 2026-11-28

Kit of the 15M WIN-stop escalation of the nine parked keys of the
twenty-second ladder-top selection (class 34269), declared
single-owner publish-then-execute (declaration commit `795cc7fd`,
`research/log/2026-11-28-n11-twentysecond-ladder-top-escalation-declaration.md`,
HEAD pin 24d4b7a1), against the canonical head of record
`b6defe10...` (6,907 rows WIN 225 / LOSS 6,682).

## Outcome

- Calibration u01 `1153485622925590528:0` @2M: values identical to
  the published reference (result 0, nodes 2,000,000, fq 95,670);
  raw sha256 `05ce2090...` byte-exact cross-host (fourth host).
- k01 `1152921504624738304:68719476736` (s5 355050, legal 85)
  @15M: **UNKNOWN(0), budget exhausted, nodes 15,000,000**, cold
  pair node-identical (wall_s 84/82) - parked (L50M only under a
  future declaration).
- k02 `1152921504624705536:68719476736` (s5 809575, legal 90)
  @15M: **WIN(1), nodes 9,765,071 (65.1% of the budget)**, cold
  pair node-identical (wall_s 51/50) - WIN-stop rule fired.
- k03-k09: not escalated (WIN-stop at k02); they stay parked at the
  published stage-1 2M UNKNOWN standing record (twentieth
  escalation kit `44290797`).
- Owner unions (recomputed on this host from graph `54f9c364`,
  identical to the inherited twentieth/twenty-first values):
  k01 [10153, 10691, 34269] / k02 [25815, 25867, 26064, 34269] /
  k03 [30322, 34269] / k04 [30341, 34269] / k05 [32720, 32748,
  32861, 34269] / k06 [34080, 34081, 34269, 34903] / k07 [34207,
  34269, 34912] / k08 [34255, 34266, 34269] / k09 [34269, 34912].
- Runner: jsreplay replica sha256 `84585617...`, fresh cold solver
  per row, budget-pinned (`--only=5 --memo=22`).
- Input csvs: byte-identical copies of the twenty-second selection
  kit's `k01..k09.input.csv` (shas in that kit's MANIFEST at
  `aca64aaf`).

## Claim status

Escalation bookkeeping only: NO verdict is claimed or consumed.
The k02 WIN(1) row is single-implementation (jsreplay replica)
and requires the C++ second-implementation scrutiny gate
(expected gate row `90,15000000,1,9765071`) plus a third-
implementation corroboration before any adoption Part.  The
standard 11x11 empty board: UNKNOWN.  All 19 central-reply roots:
UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair
{100,108}: UNKNOWN.  Nodes and wall_s are bookkeeping, never
verdicts.
