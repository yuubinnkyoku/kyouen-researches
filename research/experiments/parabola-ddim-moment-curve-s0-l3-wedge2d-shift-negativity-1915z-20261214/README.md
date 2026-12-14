# L3 WEDGE2D-SHIFT-NEGATIVITY: Proposition G-2D (the two-dimensional form of K2357's Proposition G), applied to all three published 2-D Gfun instances

Kit: `parabola-ddim-moment-curve-s0-l3-wedge2d-shift-negativity-1915z-20261214`
Verifier: `scripts/wedge2d_shift_negativity.py` -- prints
`WEDGE2DSHIFTNEG_OK checks=52 failures=0`; three runs
byte-identical on stdout, stderr (empty) and the output JSON;
runtime < 1 s.

## PROPOSITION G-2D (proved, hand proof; premises and finite conclusions machine-checked)

Let g(v) = e+ - (v-c)^T M (v-c) with M symmetric positive
definite in k=2, and let W = {x in Z^2 : x1 >= x2+1, x2 >= 1}
(the 2-D census wedge of the K2349/K2350/K2352 kits) with the
W-minimum m = (2,1) (the coordinatewise least point of W).
Assume

- (G1) every entry of M is nonnegative, and
- (G2) the two W-minimum shifts
  shift_i(m) = g(m+e_i) - g(m) = -2(M(m-c))_i - M_ii
  are strictly negative.

Then argmax over the INFINITE wedge is EXACTLY {m}.  PROOF:
identical to K2357's Proposition G with k=2: every v in W
satisfies v >= m coordinatewise; walking from m to v, (G1)
gives (M(u-c))_i >= (M(m-c))_i at every intermediate u, so
every step shift is <= shift_i(m) < 0 by (G2).  QED.

## Instance checks (all three re-derived from (M, l, const), zero import, exact Fractions)

| instance | M | c | alpha | e+ | vertex shifts | wedge max | argmax | wedge pts |
|---|---|---|---|---|---|---|---|---|
| K2344 win (K2349) | [[3,2],[2,3]] | (-7/10,13/10) | 10 | 689/10 | -18/-12 | 50 | (2,1) | 4 |
| K2341 win (K2350) | [[3,1],[1,1]] | (1/4,7/4) | 4 | 473/8 | -12/-3 | 52 | (2,1) | 6 |
| K2340 win (K2352) | [[1,3/2],[3/2,6]] | (-6/5,4/5) | 5 | 342/5 | -8/-18 | 56 | (2,1) | 7 |

- All three premises hold ((G1) entries nonnegative, (G2)
  vertex shifts strictly negative), so Proposition G-2D pins
  the wedge argmax to the W-minimum (2,1) over the infinite
  wedge in every instance.
- Complete superlevel sets re-derived (|S| = 95 / 133 / 114,
  larger boxes add nothing) and wedge intersections
  re-derived (4 / 6 / 7 points, matching the pinned S5
  records); the wedge maxima 52 and 56 match the pinned
  k41ge/k40ge S3 wedge_max records; the K2340 7-point list is
  byte-equal to the K2352 session-log list ((2,1) 56,
  (3,1) 48, (3,2) 27, (4,1) 38, (4,2) 14, (5,1) 26,
  (6,1) 12).
- NEW records: the K2344-window wedge max 50 (not in the
  published record) and the full wedge point lists of all
  three instances with their g values:
  K2344: (2,1) 50, (3,1) 32, (3,2) 16, (4,1) 8;
  K2341: (2,1) 52, (3,1) 40, (3,2) 35, (4,1) 22, (4,2) 15,
  (4,3) 6; K2340: as above.
- The published identities (100*g = 6890 - w^T M w with
  w = (10b+7,10e-13); 16*g = 946 - w^T M w with
  w = (4b-1,4e-7); 25*g = 1710 - w^T M w with
  w = (5b+6,5d-4)) re-verified on grids against the
  re-derived e+.

## Protocol

Zero import from the published verifiers; the three
published output JSONs (gfe-log, k41ge-log, k40ge-log) are
sha256-pinned and provide the expected records.  Exact
integer/Fraction arithmetic throughout (no floats anywhere).
Deterministic; run three times, byte-identical.  Final line
`WEDGE2DSHIFTNEG_OK`.

Epistemic state: 11x11 empty board UNKNOWN; verdicts not
consumed; check.py/build.py not run (no repo checkout,
fast-lane convention); user's computer unreachable
(scheduled task).
