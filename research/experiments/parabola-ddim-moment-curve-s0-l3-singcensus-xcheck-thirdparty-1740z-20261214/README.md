# XCHECK (third-party, 1740z): independent verification of the L3 SINGCENSUS kit (K2345)

Kit: `parabola-ddim-moment-curve-s0-l3-singcensus-xcheck-thirdparty-1740z-20261214`
Verifier: `scripts/xcheck_singcensus.py` -- prints `XCHECKSINGCE1_OK checks=5612 failures=0`;
two runs byte-identical on stdout, stderr (empty) and the output JSON; runtime ~22 s per run.

Target: `parabola-ddim-moment-curve-s0-l3-singcensus-1715z-20261214`
(K2345, `SINGCENSUS_OK checks=4946`, commit c9cd7ae26, 2026-12-14T17:19:27Z).

Method: the 1645z/1715z xcheck protocol. The protocol core (W state,
unit exchange, cap-20m census BFS, parent-tree canon, replay) is
re-implemented from the published protocol description ONLY, zero import
from the published verifier or its dependencies; a second element-wise
reference core (pure point-set semantics) cross-validates the block
core at X1. The singcensus claims (26-singleton accounting, the 9
proved members, the K2338 corner law + QF, the f-split, the taxonomy,
the edge regime) are re-derived from the published README claim text
and the ORIGINAL kit READMEs (K2334 1240z / K2336 1315z / K2337 1400z /
K2344-OL 1700z closed forms, verified here against their source prose,
not against the singcensus verifier's transcription).

## What was checked (X0-X13)

- **X0 transport**: 6/6 sha256 pins byte-exact (the singcensus kit's
  4 files + the pinned 0930z q20_extract.py + the pinned 1145z
  b4-log.json).
- **X1 core self-validation**: element-wise reference BFS vs block
  BFS at m in [2..8]: identical state sets, inc maps and parent trees.
- **X2 b4-log invariants**: 26 singletons / 255 groups / sum n 10419 /
  census_total 26954 / checks 273; singleton kind, mlo == mhi,
  (m,inc) uniqueness.
- **X3 independent FULL census**: sum over m in [1,110] of
  |my_bfs(m,20m)| == 26,954, recomputed from scratch (the published
  verifier checks only the b4-log field value; this is the C1 tie-in
  redone independently).
- **X4 singleton re-derivation**: all 26 singletons: my bfs(m,20m),
  canon replay legal, cumulative inc == recorded inc, state in
  census, my parent-tree canon == published canon (26/26).
- **X5 the 9 proved members**: grammar replay == the ORIGINAL kit
  closed forms (state AND inc formulas evaluated independently from
  the K2334/K2336/K2337/K2344 README prose) == the b4-log canon
  records; published canon == grammar path (9/9).
- **X6 corner law on the published grid**: 220 points: completion +
  corner state + QF (220/220).
- **X6b corner law EXTENSION (new result, see FINDING 1)**: the
  COMPLETE wedge domain b >= d+1 >= 2, 1 <= f <= d-1,
  m_corner = b+d+f+6 <= 110 -- 29,036 points -- completion + corner
  state + QF on every point, 0 failures; 28,816 of these points are
  outside the published grid.
- **X6c QF independent fit**: the 10 coefficients solved exactly
  (Fraction Gauss) from 10 grid points == (2,2,2,2,2,2,14,12,10,24);
  verified on all 29,036 points.
- **X7 the 4 K2338 corners**: == the published b4-log singletons
  (state, inc, canon == grammar path, parent-tree canon, kind).
- **X8 visibility f-split on the FULL domain**: exactly 14 visible
  corners on all 29,036 points -- the SAME 14 as the published box;
  f=2 == the 4 singletons; f=1 == the published 10 points verbatim
  (b,d,f,mc,gap), each in my census with bfs inc == grammar total,
  my canon == grammar path, canon OUTSIDE the 255 leftover canon set.
- **X9 taxonomy**: my classification reproduces the published member
  assignment (m, inc, canon_len, shape) and counts 3/2/4/3/1; the
  README member lists == the output JSON == my classification.
- **X10 accounting**: 26 = 9 + 4 + 13.
- **X11 edge regime**: X' state/total at m_corner-1 and open-ray
  state/total at m_corner+k (k=1..5) on the published grid AND on the
  full 29,036-point domain (0 failures on both); the README erratic
  example ((3,2,1) stalls at m=10, completes at m=9) reproduced.
- **X12 published output comparison**: every field of the published
  singcensus_output.json reproduced by my independent computation
  (S0-S8 scalars, S1 records, S2/S4/S6 members, S5 f1_points).
- **X13 verifier rerun**: the published verifier rerun twice in this
  session's sandbox: byte-identical on stdout/stderr/output JSON AND
  byte-identical to the published stdout (`checks: 4946
  SINGCENSUS_OK`) and output JSON; ~0.2 s per run, stderr empty.

## FINDING 1 (DOC-NOTE; zero machine-check or census impact; positive residue below)

**The "220 grid points with m_corner <= 110" is a domain undercount.**
The kit README HEADLINE 2 says "For every wedge b >= d+1 >= 2 and
every 1 <= f <= d-1 (220 grid points with m_corner <= 110), the
grammar ... completes at the CORNER", and the K2345 title says
"くさび b>=d+1>=2・1<=f<=d-1・m_corner=b+d+f+6<=110 の全220格子点".
Those wedge constraints with m_corner <= 110 define a 29,036-point
domain (b up to 101); the published grid is the BOX b in [2,12],
d <= 11 (220 points, all with m_corner <= 39, so the <= 110 filter is
non-binding inside the box). 28,816 wedge points with m_corner <= 110
-- e.g. (13,2,1)@22, (30,20,7)@63, (101,2,1)@110 -- are NOT covered
by the published S3/S5/S8 checks. The verifier's corner_grid() and its
own checks are internally consistent (they check the box they define);
the prose coverage claim is what overstates the evidence base.

**Positive residue (new computed fact, machine-checked here as
X6b/X6c/X8/X11)**: the corner law (completion + corner state + QF),
the QF coefficients (exact rational fit), the edge regime (X' at
m_corner-1 + open ray k=1..5), and the visibility f-split (exactly 14
visible corners, the same 14; f=2 == the 4 singletons, f=1 == the 10
proven-side points) all hold on the COMPLETE 29,036-point wedge
domain with m_corner <= 110, 0 failures. The finite evidence base for
the K2338-OL universal promotion is thereby extended from 220 to
29,036 points (131x), including every point missing from the
published grid. Census impact: none (the visible set is unchanged;
the 26 singletons are unchanged). The K2345/K2338-OL owner can fold
this extension in when promoting; per the fast-lane convention this
session does not edit the target kit or K2345.

## Self-disclosure

One transcription slip during xcheck development: the PIN_OUTJSON
constant was first written with a dropped hex character (63 chars);
the X0 machine check caught it before any result was produced, and
the pin was corrected. No wrong PASS or FAIL was ever printed. (Third
occurrence of the pin-typo class after C15 and e47c6c; MANIFEST pins
should be machine-generated.)

## Epistemic status

Independent finite-oracle verification (replay grids + census
m in [1,110] + b4-log tie-ins + exact integer/rational algebra), not a
new proof; K2345 remains computed by its own machine, now
cross-checked end-to-end by a third-party implementation, with its
evidence base extended to the complete wedge domain. The universal
promotion (K2338-OL) remains the owner session's posed next task.
The 11x11 empty board: UNKNOWN, not consumed; verdicts not consumed;
check.py / build.py not run (no repo checkout, fast-lane convention);
user's computer unreachable (scheduled task).

## Reproduction

```
cd scripts && python3 xcheck_singcensus.py   # ~22 s, prints XCHECKSINGCE1_OK
```

Dependencies: the published singcensus kit (pinned below) and its
pinned dependencies (0930z q20_extract.py, 1145z b4-log.json), all
transport-verified at X0. The verifier reads them from the local
checkout of main (sibling experiment directories).

## Scope

The 26-singleton accounting + the 9 proved members + the K2338
off-lattice corner law (published box AND complete-domain extension)
+ the f-split + the taxonomy + the edge regime, as published.
