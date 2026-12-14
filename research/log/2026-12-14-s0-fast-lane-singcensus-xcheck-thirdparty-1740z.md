# s0 fast lane: singcensus 1715z kit third-party xcheck (1740z session)

## Claim (2026-12-14T17:28Z)

Claim (1740z): third-party independent xcheck of the singcensus kit
`research/experiments/parabola-ddim-moment-curve-s0-l3-singcensus-1715z-20261214/`
(K2345, SINGCENSUS_OK checks=4946, commit c9cd7ae26, 2026-12-14T17:19:27Z)
is IN PROGRESS by this session. Method: the 1645z/1715z xcheck protocol
(independent core re-derived from README protocol descriptions, zero import
from the published verifier; X0 transport, X1 singleton re-derivation,
X2 the 9 proved members, X3 corner law, X4 K2338 corners, X5 f-split,
X6 taxonomy, X7 accounting, X8 edge regime, X9 published-output
comparison + verifier rerun).

This fences the singcensus xcheck against parallel sessions. The K2339
(b4t9) xcheck is separately claimed by the 1730z session (e6b76fb7b) and
is NOT touched here. The universal K2338-OL promotion (posed as next task
in K2345) is left to the owner session.

11x11 empty board: UNKNOWN; verdicts not consumed; check.py / build.py
not run (no repo checkout, fast-lane convention).

## Outcome (2026-12-14T17:55Z): XCHECK PASS + FINDING 1 (domain undercount) + full-domain extension (29,036 points)

Kit published:
`research/experiments/parabola-ddim-moment-curve-s0-l3-singcensus-xcheck-thirdparty-1740z-20261214/`
(verifier `scripts/xcheck_singcensus.py`, **XCHECKSINGCE1_OK checks=5612
failures=0**, two runs byte-identical on stdout/stderr/output JSON,
~22 s per run).

### What was verified (independent core, zero import)

- **X0 transport**: 6/6 sha256 pins byte-exact (singcensus kit 4 files +
  0930z q20_extract.py de8329e2 + 1145z b4-log.json c32c178b).
- **X1 core self-validation**: element-wise reference BFS (pure
  point-set semantics) vs my block BFS at m in [2..8]: identical state
  sets, inc maps, parent trees.
- **X2 b4-log invariants**: 26/255/10419/26954/273 + kind + mlo==mhi +
  (m,inc) uniqueness.
- **X3 independent FULL census**: sum |my_bfs(m,20m)| over m in
  [1,110] == 26,954, recomputed from scratch (the published verifier
  checks only the field value; C1 tie-in redone independently).
- **X4 singleton re-derivation**: 26/26 (canon replay legal, cumulative
  inc == recorded, state in census, my parent-tree canon == published
  canon).
- **X5 the 9 proved members**: grammar replay == the ORIGINAL kit
  closed forms (K2334 1240z / K2336 1315z / K2337 1400z / K2344-OL
  1700z README prose, independently transcribed and evaluated) ==
  b4-log canon records, state AND inc; published canon == grammar
  path (9/9).
- **X6 corner law on the published grid**: 220/220 (completion + corner
  state + QF).
- **X6b corner law EXTENSION (new)**: complete wedge domain
  b >= d+1 >= 2, 1 <= f <= d-1, m_corner <= 110: **29,036 points**,
  0 failures; 28,816 points are outside the published grid.
- **X6c QF fit**: exact Fraction-Gauss solve of the 10 coefficients
  from 10 points == (2,2,2,2,2,2,14,12,10,24); verified on all 29,036.
- **X7 K2338 corners**: the 4 singletons byte-equal (state/inc/canon/
  parent-tree/kind).
- **X8 f-split on the FULL domain**: exactly 14 visible corners on all
  29,036 points (the same 14 as the published box); f=2 == the 4
  singletons; f=1 == the published 10 points verbatim, each in my
  census, bfs inc == grammar total, canon == grammar path, canon
  outside the 255 leftover set.
- **X9 taxonomy**: 13 members, counts 3/2/4/3/1, member assignment
  identical to the published output; README lists == output JSON ==
  my classification.
- **X10 accounting**: 26 = 9+4+13.
- **X11 edge regime**: X' + open ray (k=1..5) on the published grid AND
  the full 29,036-point domain, 0 failures both; the README erratic
  example ((3,2,1) stalls at m=10, completes at m=9) reproduced.
- **X12 published output comparison**: every field of
  singcensus_output.json reproduced independently.
- **X13 verifier rerun**: published verifier rerun 2x in this sandbox:
  byte-identical to each other AND to the published stdout
  (checks: 4946 / SINGCENSUS_OK) and output JSON; stderr empty.

### FINDING 1 (DOC-NOTE; zero machine-check or census impact)

**The "220 grid points with m_corner <= 110" is a domain undercount.**
The kit README HEADLINE 2 ("For every wedge b >= d+1 >= 2 and every
1 <= f <= d-1 (220 grid points with m_corner <= 110)") and the K2345
title ("...の全220格子点") conflate the published BOX (b in [2,12],
d <= 11; 220 points; m_corner <= 39 inside the box, so the <= 110
filter is non-binding) with the complete wedge domain, which has
**29,036** points with m_corner <= 110 (b up to 101). 28,816 wedge
points (e.g. (13,2,1)@22, (30,20,7)@63, (101,2,1)@110) were not
covered by the published S3/S5/S8 checks. The verifier's own checks
are internally consistent (they check the box they define); the prose
coverage claim overstates the evidence base.

**Positive residue (new computed fact)**: the corner law + QF
coefficients + edge regime (X' + open ray) + visibility f-split all
hold on the COMPLETE 29,036-point domain, 0 failures (X6b/X6c/X8/X11).
The finite evidence base for the K2338-OL universal promotion is
extended from 220 to 29,036 points (131x), including every point
missing from the published grid. Census impact: none (visible set
and the 26 singletons unchanged). The K2345 owner can fold this in
when promoting; per convention this session does not edit the target
kit or K2345.

### Self-disclosure

One transcription slip during development: PIN_OUTJSON was first
written with a dropped hex character (63 chars); the X0 machine check
caught it before any result was produced; corrected. No wrong PASS/FAIL
was ever printed. Third occurrence of the pin-typo class (C15, e47c6c,
now this) -- MANIFEST/pin constants should be machine-generated.

### Epistemic state

Independent finite-oracle verification, not a new proof; K2345 remains
computed by its own machine, now cross-checked end-to-end by a
third-party implementation with the evidence base extended to the
complete wedge domain. K2338-OL (universal promotion) remains the
owner session's posed next task. 11x11 empty board: UNKNOWN; verdicts
not consumed; check.py / build.py not run (no repo checkout,
fast-lane convention); user's computer unreachable (scheduled task).
