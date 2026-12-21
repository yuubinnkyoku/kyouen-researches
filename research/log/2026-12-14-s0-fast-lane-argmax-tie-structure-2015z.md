# 2026-12-14 s0 fast lane: argmax tie structure (2015z)

Claim (2015z): settle K2360 next-task (b) -- the closed form of
the cone-max gain and the tie multiplicity (FM1's 3-point tie
generalized) -- as a zero-import kit whose lemma and theorem are
proved by hand and whose arithmetic is machine-checked on every
published instance.

Scope: no branch/PR, direct main; 11x11 lane untouched;
verdicts not consumed; check.py/build.py not run (no repo
checkout, fast-lane convention); user's computer unreachable
(scheduled task).

Parallel-session note: the 1915z session (commits 8a4a431,
912e540, 34f05b78 and earlier) was publishing pin-horizon and
wedge-criterion results while this kit was under construction.
This kit depends on, and byte-equal cross-checks against, the
K2357/K2358/K2359 kit logs (wsn-log, w2sn-log, pgfm-log), all
sha256-pinned as in the K2360 MANIFEST.  No overlapping claims:
K2360 next-task (b) was open at session start.

## Outcome (2015z)

**TIESTRUCTURE_OK checks=241 failures=0**, three runs
byte-identical (stdout / stderr empty / output JSON), < 1 s
per run, zero import, exact integer/Fraction arithmetic
throughout.  Kit published at
`research/experiments/parabola-ddim-moment-curve-s0-l3-argmax-tie-structure-2015z-20261214/`
(verifier + output JSON + 3 run logs + 3 empty stderr + README +
MANIFEST-sha256), K item
`research/knowledge/items/K2361-argmax-tie-structure.md`,
cross-walk Addendum 70.

The results (Lemma P and Theorem T proved by the written
algebra; everything instantiated exactly):

- **Lemma P (parity/midpoint gap identity)**: with the W2a gain
  convention phi(t) = 2 s^T t - t^T A t and t* = A^{-1} s,
  phi(t) = phi(t*) - (t-t*)^T A (t-t*).  If t1, t2 are TIED and
  t1 = t2 (mod 2), the midpoint u = (t1+t2)/2 is an integer
  point with phi(u) = phi(t1) + (t1-t2)^T A (t1-t2)/4 >
  phi(t1).  So the argmax tie set meets each parity class in
  Z^k/2Z^k in at most one point.
- **Theorem T (tie cap 2^k, TIGHT in every setting)**: at most
  2^k argmax ties (k=1: 2, k=2: 4, k=3: 8), independent of the
  domain's shape.  Tightness witnesses (all full enumerations,
  pad-stable): 1-D Z: s=3, A=6 -> 2-tie {0,1}; 2-D lattice:
  A=I, s=(1/2,1/2) -> 4-tie unit square corners, max 0;
  2-D census cone C\{0}: A=I, s=(5/2,3/2) -> 4-tie
  {(2,1),(2,2),(3,1),(3,2)}, max 8; 3-D census cone C3\{0}:
  A=I3, s=(5/2,3/2,1/2) -> 8-TIE at the 8 corners of
  [2,3]x[1,2]x[0,1], max 8 (cap tight); census wedge W:
  A=I, c=(9/2,5/2), e+=0, m=(2,1) -> 4-tie
  {(4,2),(4,3),(5,2),(5,3)}, g(m)=-17/2, max=-1/2; wedge W3:
  A=I3, c=(11/2,7/2,3/2), e+=0, m=(3,2,1) -> 8-tie, g(m)=-35/4,
  max=-3/4.  WEDGE GEOMETRY DOES NOT FORCE A UNIQUE ARGMAX --
  the W2 theory was right not to assume one.
- **Proposition W2c (improved finite reduction)**: the true
  cone max lies in the ellipse {t in C: deficit(t) <= D_c}
  around t*, where D_c = deficit(c) is the KNOWN deficit of ANY
  candidate c.  Region sizes (W2b ball -> W2c ellipse):
  K2340win 283 -> 1, K2341win 151 -> 1, K2344win 188 -> 1,
  FM1 651 -> 42, FM2 29 -> 1, FM3 5 -> 2, FM4 797 -> 2,
  FM5 28 -> 2, K2338 (3-D) 221,963 -> 1,
  K2344OL (3-D) 8,887,646 -> 1, NEG 9,643 -> 3.  This also
  answers K2360 next-task (a): the W2b ball explodes on
  large-|s| 3-D template rows, the W2c ellipse does not.
  Caveat recorded: only gain >= 0 points are FORCED into the
  W2b ball, so when the true cone max is negative the ball max
  and the true max need not coincide; the verifier checks sign
  consistency always and ball==true-max equality only when the
  W2c max is >= 0.
- **FM1's 3-point tie, complete closed form**: three parity
  classes attain dist^2 = 2 at their class-nearest points
  t=(3,3),(4,3),(4,4), all with gain 72 -- THIS 3-TIE IS THE
  CONE ARGMAX ITSELF (v-space: the pgfm-pinned
  {(5,4),(6,4),(6,5)}; wedge_max 148 = g(m)+72 = 76+72).  The
  missing (O,E) class tops at 66 (dist^2 = 8) with an internal
  3-tie {(3,2),(5,2),(5,4)} (class-internal ties do not
  contradict Lemma P, which binds only the GLOBAL argmax); the
  midpoints of that 66-triple are (4,2)->68, (4,3)->72,
  (5,3)->68, all above 66.  Continuous cone max 147/2 at
  (7/2,7/2), discrete max 72, integrality gap 3/2.
- **Corner-rounding closed form REFUTED (NEG)**: integer PD
  Q' = [[50,-70],[-70,99]] (det 50), s' = (15,-54/5):
  continuous max x* = (729/50, 51/5) (value 5427/50); the TRUE
  integer max (13,9) = 533/5 is NOT the best corner
  {(14,10),(15,10),(14,11),(15,11)} (best (14,10) = 104, gap
  13/5) and NOT a ray optimum (ray-a max -20 at (1,0), ray-b
  max < 0).  The W2c ellipse (candidate (14,10), D_c = 227/50)
  is exactly the 3 points {(13,9),(14,10),(17,12)}.  No naive
  closed form: the integer max lives only in the W2c reduction.
- Byte-equal cross-checks: the three published 2-D instances'
  shifts/wedge_max/wedge_rows against w2sn-log (K2358), FM1-FM5
  argmax/argmax_g/g_at_m/R2/wsize/reversals against pgfm-log
  (K2359), the two published 3-D instances'
  shifts/wedge_max/argmax against wsn-log (K2357).  All 10
  instances re-pinned (tie counts, argmax sets, runner-up gaps
  8/12/18 and 4/13/8-5ths/2/3-5ths).

Self-disclosure (Outcome 2): the FIRST pushed README (commit
2373571) contained four prose errors inherited from the
hand-off memo, caught by re-reading the verifier's own records
(ts-log.json / run1.log) before the K item was published, and
fixed in commit 61a95c0 (prose-only: verifier, outputs and all
MANIFEST-pinned values were correct from the start, no false
PASS): (1) LATT4 parameters (s=(1/2,1/2), not (3/2,1/2)); (2)
TIE8cone max is 8 not 9, TIE4wedge/TIE8wedge c-vs-s confusion;
(3) FM1's tie points ({(3,3),(4,3),(4,4)} is the argmax; the
{(3,2),(5,2),(5,4)} triple is the (O,E) class-internal 66-tie;
"midpoint (4,2) is the argmax" was wrong); (4) gain-convention
inconsistency (phi defined as s^T t - t^T A t/2 while stating
the 2x-convention constants; unified to phi = 2 s^T t - t^T A t).
Four code bugs were caught by the verifier's own first runs and
fixed before any record was produced (float-returning integer
matrix inverses; W2c ellipse ball bound D_c*tr/det vs D_c; the
3-D {m}-only enumeration guard; the TIE8wedge coordinate
transform).

Epistemic state (unchanged): 11x11 empty board UNKNOWN;
verdicts not consumed; check.py/build.py not run (no repo
checkout, fast-lane convention); user's computer unreachable
(scheduled task).
