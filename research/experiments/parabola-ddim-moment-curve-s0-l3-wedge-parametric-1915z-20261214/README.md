# L3 WEDGE-PARAMETRIC: the 3-D wedge of the B4T corner series parametrized, with both wedge intersections re-derived from scratch (K2351 next-task (b) settled)

Kit: `parabola-ddim-moment-curve-s0-l3-wedge-parametric-1915z-20261214`
Verifier: `scripts/wedge_parametric.py` -- prints
`WEDGEPARAM_OK checks=88 failures=0`; three runs
byte-identical on stdout, stderr (empty) and the output JSON;
runtime < 1 s.

## W0. The common wedge (the parametrization)

K2351 recorded the 3-D wedge counts (14 and 2) as pin tie-ins
WITHOUT re-derivation.  This kit closes that gap.  The K2338
kit (K2347) uses `W = {b >= d+1, d >= 2, 1 <= f <= d-1}` in
coordinates (b,d,f); the K2344-OL kit (K2348) uses
`W = {b >= e+1, e >= 2, 1 <= f <= e-1}` in coordinates (b,e,f).
These are THE SAME half-space system in different coordinate
names:

```
W = {x in Z^3 : x1 >= x2+1, x2 >= 2, 1 <= x3 <= x2-1}
```

(four inequalities: x1-x2 >= 1, x2 >= 2, x3 >= 1, x3 <= x2-1).
The wedge is NOT instance-specific: it is the common encoding
of the visible-corner geometry of the B4T corner series.  Its
unique vertex (all four inequalities tight) is the W-minimum
(3,2,1); the four one-step violations of the inequalities all
fall outside W, and the small-box census matches the closed
count (for d in 2..8: (8-d)(d-1) points, 56 in [1,8]^3).

## W1. K2338, re-derived end to end from (A,l,const)

A = [[2,1,1],[1,2,1],[1,1,2]] = I+J, l = (6,8,10), const = 96;
g(v) = 20(b+d+f+6) - QF(v).  Pipeline (K2351, re-derived here
with zero import): c = (0,1,2) by exact Gaussian elimination,
alpha = 1 (minimality machine-checked), e+ = 110, identity
g = 110 - (v-c)^T A (v-c) on a 15^3 grid (both paths agree),
complete superlevel |S| = 2491 in the proved box, unique
lattice maximizer (0,1,2).

NEW HERE: S intersect W re-derived = EXACTLY the 14 visible
corner points, byte-equal to the published fw-log.json W2
list (coordinates, m_corner = b+d+f+6 and g values, same
lexicographic order); wedge max 90 at the W-minimum (3,2,1);
exactly ONE g = 0 point on the wedge, (6,4,1) -- K2346's
gap-0 visible corner; the g = 0 shell has 144 points.

## W2. K2344-OL, re-derived end to end

M = [[6,2,2],[2,2,1],[2,1,2]], l = (6,6,8), const = 120;
m = 2b+e+f+8, inc (OL2), g = 20m - inc (OL3).  Pipeline:
c = (-1/2,1,2), alpha = 2, e+ = 259/2, published identity
4g = 518 - w^T M w with w = (2b+1,2e-2,2f-4) (verified on a
grid, both paths agree), |S| = 1990 as the parity sublattice
of the |w_i| <= 22 ball (lambda_min = 1 containment proved),
lattice max 128 at exactly the six published points.

NEW HERE: S intersect W re-derived = EXACTLY the two visible
corners (3,2,1) (g = 54, m = 17, inc = 286) and (4,2,1)
(g = 6, m = 19, inc = 374), coordinates-and-m byte-equal to
the published b4t4_output.json r2c visible_4block records;
wedge max 54 at the W-minimum (3,2,1); neither point is on
the g = 0 shell (the 108-point shell is disjoint from W).

## W3. Structure (finite observations, machine-checked, NOT claimed as theorems)

- In BOTH instances the wedge argmax is the W-minimum (3,2,1)
  itself (consistent with K2346's W1 shift-negativity proof
  for K2338; for K2344-OL only the 2-point intersection is
  available).
- The wedge "cost" (lattice max minus wedge max) is
  110-90 = 20 for K2338 and 128-54 = 74 for K2344-OL.
- The K2338 wedge g-profile in the published lexicographic
  order is NOT monotone: exactly three upward transitions,
  all of the shape "from a larger-d point to the next-b
  point with d=2": (4,3,2) 54 -> (5,2,1) 58, (5,4,2) 12 ->
  (6,2,1) 36, (6,4,1) 0 -> (7,2,1) 10.  The 14 g values are
  pairwise distinct.
- The b-monotone column survives: g(b,2,1) = 108 - 2b^2
  (K2346 W1) holds on the five wedge points with d=2, f=1
  (90, 76, 58, 36, 10).
- K2344-OL: the second wedge point is at L1 distance 1 from
  the vertex and g drops 54 -> 6 (a drop of 48).

## Protocol

Zero import from the published verifiers; the four published
output JSONs (fw-log, b4t4_output, gap-log, olg-log) are
sha256-pinned and provide the expected records.  Exact
integer/Fraction arithmetic throughout (no floats anywhere).
Deterministic; run three times, byte-identical.  Final line
`WEDGEPARAM_OK`.

Epistemic state: 11x11 empty board UNKNOWN; verdicts not
consumed; check.py/build.py not run (no repo checkout,
fast-lane convention); user's computer unreachable
(scheduled task).
