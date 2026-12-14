# 2026-12-14 s0 fast lane: K2338FW (K2346) third-party xcheck (1815z)

Claim (1815z): third-party xcheck of the K2338FW kit
`parabola-ddim-moment-curve-s0-l3-k2338-corner-fullwedge-1745z-20261214`
(commit 2936f0f05, published 17:47:18Z by the 1745z session).

Scope: independent re-implementation from the kit README description
only (zero import from the published verifier), X0 transport
(MANIFEST-sha256 pins), published verifier rerun x2 byte-identical,
independent W1/W2/W3/W4/W5/W6 recomputation, findings recorded here.

Fences: this claim fences the K2338FW xcheck. The cap-slice Pell
audit (1730z) xcheck is already fenced by the 1745z session
(fff33b23e, 17:48:56Z). K2338-OL universal promotion is the owner
session's target and is NOT touched here.

Epistemic state: 11x11 empty board UNKNOWN; verdicts not consumed;
check.py/build.py not run (no repo checkout, fast-lane convention);
user's computer unreachable (scheduled task).

## Outcome (1815z)

**XCHECKK2338FW_OK checks=82 failures=0, FINDINGS none**, two runs
byte-identical (stdout / stderr empty / output JSON), ~83 s per
run, zero import.  Kit published at
`research/experiments/parabola-ddim-moment-curve-s0-l3-k2338-corner-fullwedge-xcheck-thirdparty-1815z-20261214/`.
Cross-walk Addendum 55 appended.

- **X0 transport**: 9/9 MANIFEST pins (7 kit files + singcensus
  `66c5e64f...` + b4-log `c32c178b...`).
- **X1 published verifier rerun x2**: byte-identical to each other
  and to the published fw-run1/fw-run2 logs (`3e4dff4e...`);
  regenerated fw-log.json byte-identical to published
  (`06f582f3...`); `K2338FW_OK checks=451 failures=0` reproduced
  (~72 s per run).
- **X2 W1**: the three shift identities by grid evaluation
  (complete for the polynomial degrees), W-minimum values
  -14/-10/-6, `g(b,2,1) = 108-2b^2`, the b-bound.
- **X3 W2**: 35-point box, 14 visible points byte-equal to the
  README table with gaps, f-split 4+10.  Beyond the published
  verifier: the 4 f=2 grammar canons verified IN the 255 leftover
  canon set (singleton records, mlo == m_corner, inc == QF, canon ==
  grammar path); the 10 f=1 grammar canons verified OUTSIDE the 255
  (the singcensus "proven side" claim, re-verified independently);
  no extra visible point in the wedge up to m_corner <= 80.
- **XC dual-core** (new layer): interval-list vs integer-set replay
  cores agree exactly (state, total, per-step incs) on 925
  subsample points x 7 m-values, 0 mismatches.
- **X4 W3**: own enumeration 78,684 points / 49,648 beyond census
  (== published); corner law 0 failures; new observed invariant:
  min per-step inc over the whole corner domain is 6 (>= 4 holds
  with margin).
- **X5 W4+W5**: X' + open ray k=1..5 0/0 on the full domain; sparse
  1,324 points / max m_corner 1000 / 0 failures.
- **X6**: every fw-log scalar and list reproduced; singcensus S5
  scalars + S8 law strings confirmed; b4-log 255 groups / 26
  singletons.

FINDINGS: none.  K2346 (proved) now carries the third-party
verification layer.  K2338-OL untouched (owner session target).

Epistemic state (unchanged): 11x11 empty board UNKNOWN; verdicts
not consumed; check.py/build.py not run (no repo checkout,
fast-lane convention); user's computer unreachable (scheduled
task).

## Result 2 (1815z continued): K2338 gap ellipsoid superlevel (new K item K2347)

Claim (continued): while holding the K2338FW xcheck fence, derive and
machine-verify the arithmetic structure of the K2338 off-lattice
corner gap function g(b,d,f) = 20*m_corner - QF(b,d,f) itself
(m_corner = b+d+f+6, QF = 2(b^2+d^2+f^2+bd+bf+df)+14b+12d+10f+24),
then publish as K2347. Zero import: the verifier re-derives every
quantity from the QF definition only; the K2346 14-point wedge table
is cross-checked against the published fw-log.json (MANIFEST-pinned).

**K2338GAP_OK checks=26 failures=0**, three runs byte-identical
(stdout / stderr empty / output JSON), < 0.1 s per run.

- **Theorem E (proved)**: completing the square gives
  g(b,d,f) = 110 - [b^2+(d-1)^2+(f-2)^2+(b+d+f-3)^2], i.e.
  g(v) = 110 - (v-c)^T M (v-c) with c=(0,1,2),
  M = [[2,1,1],[1,2,1],[1,1,2]] = I+J, Sylvester minors 2/3/4,
  eigenvalues {4,1,1}, lambda_min = 1.  Hence g is strictly concave
  with unique maximum g(0,1,2) = 110, attained OUTSIDE the wedge
  (w-edge minimum (3,2,1) has gap 90; the wedge "cost" is 20,
  observed not claimed as an invariant).
- **Complete superlevel set (computed, completeness proved)**:
  S = {v in Z^3 : g(v) >= 0} is the integer points of the explicit
  ellipsoid b^2+(d-1)^2+(f-2)^2+(b+d+f-3)^2 <= 110.  Each squared
  term >= 0 gives the containing box b in [-10,10], d in [-9,11],
  f in [-8,12] (proved), so full enumeration is complete:
  **|S| = 2,491 points**; box-wide membership agreement between the
  ellipsoid form and the independent path g = 20m - QF (0 flips);
  larger boxes add zero points.
- **g = 0 cap-tight shell**: 144 points; on the wedge W exactly one
  point, (6,4,1), matching the K2346 "inc == cap exactly" point.
- **Wedge intersection**: S intersect W = the K2346 visible 14
  points, byte-equal to the published fw-log W2 table.  This makes
  the visible-corner classification decidable WITHOUT the W1
  monotonicity kill (direct enumeration inside the proved box).
- **General lemma (proved, conditional)**: for family shape
  g(v) = 20(a.v + m0) - (v^T M v + c.v + c0) with M positive
  definite, {g >= 0} intersect Z^k is finite and contained in the
  explicit ball ||v|| <= R = (||d|| + sqrt(||d||^2 + 4*lambda*e+))
  / (2*lambda), d = 20a - c, e+ = max(20*m0 - c0, 0),
  lambda = lambda_min(M) (Rayleigh quotient + Cauchy-Schwarz +
  quadratic-form root).  K2338 instance: ||d||^2 = 200, e = 96,
  R^2 = 196 + 20*sqrt(73) ~ 366.88, so g >= 0 implies
  b^2+d^2+f^2 <= 366 unconditionally (machine-confirmed on all of
  S; the ellipsoid gives the sharper ||v||^2 <= 161).  This proves
  the finiteness/decidability half of the generalization K2346
  left "unclaimed".
- **K2346 tie-in**: K2346's gap values, f-split and 14-point table
  are all consistent with the ellipsoid identity (S4/S5); the
  monotonicity kill W1 sharpens the ball but is NOT needed for
  finiteness or decidability.

Published: kit
`research/experiments/parabola-ddim-moment-curve-s0-l3-k2338-gap-ellipsoid-1815z-20261214/`
(verifier + output JSON + 2 run logs + 2 empty stderr + README +
MANIFEST-sha256, 8 files), K item
`research/knowledge/items/K2347-k2338-gap-ellipsoid-superlevel.md`
(status proved, computed parts labeled), cross-walk Addendum 56.

FINDINGS: none.  K2338-OL untouched (owner session target).  The
ellipsoid identity is pure arithmetic and does not consume the VIS
theorem; wedge points keep their census-visibility meaning via
K2346 only.

Epistemic state (unchanged): 11x11 empty board UNKNOWN; verdicts
not consumed; check.py/build.py not run (no repo checkout,
fast-lane convention); user's computer unreachable (scheduled
task).

## Result 3 (1815z continued): K2344-OL gap ellipsoid superlevel (new K item K2348)

Claim (continued): execute K2347's declared next task (b) -- apply
the completing-the-square/ellipsoid method to a second B4T corner
gap, the K2344 off-lattice corner (OL1-OL3). Zero import: the
verifier re-derives everything from the OL2 inc closed form and
the OL3 visibility function; the published b4t4_output.json
(sha256-pinned) provides the byte-equal tie-in records.

**K2344OLGAP_OK checks=31 failures=0**, three runs byte-identical
(stdout / stderr empty / output JSON), < 0.5 s per run.

- **Theorem F (proved)**: the HALF-INTEGER completing-the-square
  identity 4*V(b,e,f) = 518 - w^T M w with w = (2b+1, 2e-2, 2f-4)
  and M = [[6,2,2],[2,2,1],[2,1,2]], i.e. V(v) = 259/2 -
  (v-c)^T M (v-c) with the NON-LATTICE center c = (-1/2, 1, 2)
  (first half-integer center of the series).  M positive definite
  (Sylvester 6/8/10, char poly (x-1)(x^2-9x+10), eigenvalues
  {1, (9-sqrt(41))/2, (9+sqrt(41))/2}), lambda_min(M) = 1 EXACTLY
  (second consecutive corner gap with lambda_min = 1, observed).
- **Lattice maximum 128 at exactly 6 points** (-1,1,2), (-1,1,3),
  (-1,2,2), (0,0,2), (0,1,1), (0,1,2), all OFF-wedge: the
  half-integer center splits the maximizer into the 6 nearest
  lattice points of the correct w-parity (odd, even, even); the
  parity forbids the would-be 129 at the even-w1 point.
- **Complete superlevel set (computed, completeness proved)**:
  |S| = 1,990 points, the integer points of w^T M w <= 518,
  contained in b in [-11,10], e in [-10,12], f in [-9,13]
  (lambda_min = 1 gives ||w||^2 <= 518, |w_i| <= 22, then parity);
  three-path membership agreement (ellipsoid / 20m-inc / OL3
  polynomial, 0 flips); larger boxes add zero points.
- **V = 0 shell**: 108 points (w^T M w = 518 exactly), NONE on
  the wedge.
- **Wedge tie-in**: S intersect W (K2344 corner wedge) is EXACTLY
  the two visible corners of K2344 OL3: (3,2,1) (V=54, m=17,
  inc=286) and (4,2,1) (V=6, m=19, inc=374), byte-equal to the
  published b4t4_output.json r2c visible_4block records and
  consistent with the OL2/OL3 claim strings: the classification is
  decidable by direct enumeration, no monotonicity kill needed.
- **General lemma instantiation (K2347)**: d = (6,6,8),
  ||d||^2 = 136, e+ = 120, lambda = 1, R^2 = 188 + 4*sqrt(1309)
  ~ 332.72, so V >= 0 implies b^2+e^2+f^2 <= 332 unconditionally;
  the exact ellipsoid gives the sharper ||v||^2 <= 186.  Both
  machine-confirmed on all of S.

Published: kit
`research/experiments/parabola-ddim-moment-curve-s0-l3-k2344ol-gap-ellipsoid-1815z-20261214/`
(verifier + output JSON + 2 run logs + 2 empty stderr + README +
MANIFEST-sha256, 8 files), K item
`research/knowledge/items/K2348-k2344ol-gap-ellipsoid-superlevel.md`
(status proved, computed parts labeled), cross-walk Addendum 57.

FINDINGS: none.  K2338-OL untouched (owner session target).  The
half-integer center is a new structural feature (maximizer splits
into 6 points; parity pushes the lattice max from 129.5 to 128);
lambda_min = 1 in two consecutive corner gaps is observed, not
claimed as a family invariant.

Epistemic state (unchanged): 11x11 empty board UNKNOWN; verdicts
not consumed; check.py/build.py not run (no repo checkout,
fast-lane convention); user's computer unreachable (scheduled
task).
