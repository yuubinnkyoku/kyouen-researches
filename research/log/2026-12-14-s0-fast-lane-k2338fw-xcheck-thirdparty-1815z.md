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

## Result 4 (1815z continued): K2344 on-lattice Gfun ellipsoid (new K item K2349)

Claim (continued): the third application of the ellipsoid method,
now to the 2-D on-lattice window quadratic of K2344 (D3b), which
also settles K2348's next task (a) trend question with a third
lambda_min data point. Zero import: the verifier re-derives
everything from the K2344 cap algebra (Q, m0, D); the published
b4t4_output.json (sha256-pinned) provides the tie-in records.

**K2344GFUN_OK checks=33 failures=0**, three runs byte-identical
(stdout / stderr empty / output JSON), < 0.5 s per run.

- **Theorem G (proved)**: the 2-D completing-the-square identity
  100*Gfun(b,e) = 6890 - w^T M w with w = (10b+7, 10e-13) and
  M = [[3,2],[2,3]], i.e. Gfun(v) = 689/10 - (v-c)^T M (v-c)
  with the non-lattice center c = (-7/10, 13/10).  M positive
  definite (Sylvester 3/5, char poly (x-1)(x-5), eigenvalues
  {1, 5}), lambda_min(M) = 1 EXACTLY -- the THIRD consecutive
  corner-gap form with lambda_min = 1 (after K2338/K2347 and
  K2344-OL/K2348), now across 2-D and 3-D and integer and
  non-integer centers; observed, not claimed.
- **Lattice maximum 68 at exactly 3 points** (-1,1), (-1,2),
  (0,1), all OFF-wedge; the WEDGE maximum is 50 at the IMMORTAL
  pair (2,1) (D = 0) -- the unique pair whose cap gap never dies.
- **Complete superlevel set (computed, completeness proved)**:
  |S| = 95 points, the lattice points of w^T M w <= 6890,
  contained in b in [-9,7], e in [-7,9] (lambda_min = 1 gives
  |w_i| <= 83, then the parity w = (7,7) mod 10); two independent
  membership paths agree on the whole box; larger boxes add zero
  points.
- **EMPTY g = 0 shell**: no lattice point attains Gfun = 0 (a new
  phenomenon vs the 3-D instances' 144/108-point shells); every
  member of S satisfies w^T M w < 6890 strictly.
- **Wedge tie-in**: S intersect W is EXACTLY the four visible
  pairs of K2344: the immortal (2,1) and the three windowed
  (3,1) len 17, (3,2) len 5, (4,1) len 3 -- byte-consistent with
  the published b4t4_output.json D3b claim string and
  r2 visible_pairs = 4: the window classification is decidable by
  direct enumeration, no monotonicity kill needed.
- **General lemma instantiation (K2347)**: d = (1,5),
  ||d||^2 = 26, e+ = 66, lambda = 1, R^2 = 79 + sqrt(7540)/2
  ~ 122.43, so Gfun >= 0 implies b^2+e^2 <= 122 unconditionally;
  the exact ellipse gives the sharper ||v||^2 <= 95.

Published: kit
`research/experiments/parabola-ddim-moment-curve-s0-l3-k2344-gfun-ellipsoid-1815z-20261214/`
(verifier + output JSON + 2 run logs + 2 empty stderr + README +
MANIFEST-sha256, 8 files), K item
`research/knowledge/items/K2349-k2344-gfun-ellipsoid-superlevel.md`
(status proved, computed parts labeled), cross-walk Addendum 58.

FINDINGS: none.  K2338-OL untouched (owner session target).  The
empty cap-tight shell in 2-D (vs 144/108-point shells in 3-D) is a
new dimension-dependent arithmetic phenomenon, observed.

Epistemic state (unchanged): 11x11 empty board UNKNOWN; verdicts
not consumed; check.py/build.py not run (no repo checkout,
fast-lane convention); user's computer unreachable (scheduled
task).

## Result 5 (1815z continued): K2341 (B4T6) on-lattice Gfun ellipsoid (new K item K2350) -- the FIRST BREAK of the lambda_min = 1 streak

Claim (continued): the FOURTH application of the ellipsoid
method, to the 2-D on-lattice window quadratic of K2341 (B4T6),
which settles K2349 next-task (a) NEGATIVELY for the trend: the
three-instance lambda_min = 1 streak is NOT a family invariant.
Zero import: the verifier re-derives everything from the K2341
cap algebra (Q, m0, D); the published b4t6 kit output files
(sha256-pinned x2) provide the tie-in records.

**K2341GFUN_OK checks=54 failures=0**, three runs byte-identical
(stdout / stderr empty / output JSON), < 0.5 s per run.

- **Theorem H (proved)**: the 2-D completing-the-square identity
  16*Gfun(b,e) = 946 - w^T M w with w = (4b-1, 4e-7) and
  M = [[3,1],[1,1]], i.e. Gfun(v) = 473/8 - (v-c)^T M (v-c)
  with the QUARTER-INTEGER center c = (1/4, 7/4) (the FOURTH
  center type: integer, half-integer, tenth, quarter) and the
  FIRST IRRATIONAL spectrum of the series {2-sqrt2, 2+sqrt2}.
- **TREND BREAK (exact)**: lambda_min(M) = 2-sqrt2 is NOT 1
  (p(1) = -1 != 0; 1/2 < lambda_min < 1 < 2 < lambda_max < 4 all
  by integer arithmetic).  The streak lambda_min = 1
  (K2347/K2348/K2349, observed and never claimed) is falsified
  as a family invariant by this fourth instance; recorded as a
  counterexample, and the search shifts from binary
  lambda_min-in-1-or-not to recording the spectral distribution.
- **Lattice maximum 59 at the UNIQUE point (0,2)**, off-wedge;
  real max 473/8 = 59.125, so the real-vs-lattice gap is 1/8 --
  the TIGHTEST of the series (K2347: 0, K2348: 3/2, K2349: 9/10).
  Wedge max 52 at the immortal pair (2,1) (D = -2).
- **Complete superlevel set (computed, completeness proved)**:
  |S| = 133 points, contained in b in [-10,11], e in [-9,12]
  (lambda_min > 1/2 gives |w|^2 < 1892, |w_i| <= 43, then the
  parity w = (3,1) mod 4); two independent membership paths
  agree; larger boxes add zero points.
- **g = 0 shell has EXACTLY 4 points** (-5,5), (-5,9), (-2,-3),
  (-2,11), all off-wedge, each cross-checked through the
  representation 946 = 2w1^2 + (w1+w2)^2 -- a THIRD shell
  behaviour after the 3-D instances' 144/108-point shells and
  K2349's empty shell (observed).
- **Wedge tie-in**: S intersect W is EXACTLY the six visible
  pairs of K2341: immortals (2,1) (Gfun = 52, D = -2), (3,1)
  (Gfun = 40, D = 0, window algebra N/A) and windowed (3,2)
  (35 = 35D, len 36), (4,1) (22 = 11D, len 12), (4,2) (15 = 5D,
  len 6), (4,3) (6 = 1.5D, len 2 -- the series' shortest window)
  -- byte-consistent with the published b4t6_output.json theorem
  string, r2 visible_pairs = 6, r3 windowed = 4 / immortal = 2,
  immortal_pairs = 2, and the published stdout D3b claim string:
  the window classification is decidable by direct enumeration,
  no monotonicity kill needed (the kill re-derived as a
  cross-check: integer difference identities Delta_b = -6b-2e+2
  < 0, Delta_e = -2b-2e+3 < 0 on the wedge, Gfun(5,1) = -2).
- **General lemma instantiation (K2347)**: d = (5,4),
  ||d||^2 = 41, e+ = 473/8, lambda = 2-sqrt2, R^2 ~ 285.69, so
  Gfun >= 0 implies b^2+e^2 <= 285 unconditionally; the exact
  ellipse gives the sharper ||v||^2 <= 139 (attained max 130).

Published: kit
`research/experiments/parabola-ddim-moment-curve-s0-l3-k2341-gfun-ellipsoid-1815z-20261214/`
(verifier + output JSON + 2 run logs + 2 empty stderr + README +
MANIFEST-sha256, 8 files), K item
`research/knowledge/items/K2350-k2341-gfun-ellipsoid-superlevel.md`
(status proved, computed parts labeled), cross-walk Addendum 59.

FINDINGS: none against the published K2341/b4t6 records (all
tie-ins byte-equal).  The lambda_min trend break is a finding
about OUR OWN earlier observation streak, not about any
published claim (the streak was never claimed).

Epistemic state (unchanged): 11x11 empty board UNKNOWN; verdicts
not consumed; check.py/build.py not run (no repo checkout,
fast-lane convention); user's computer unreachable (scheduled
task).

## Result 6 (1815z continued): the PARAMETRIC unification of the four ellipsoid instances (new K item K2351)

Claim (continued): the four published ellipsoid instances
(K2347, K2348, K2349, K2350) are re-derived through ONE
parametric code path, establishing the canonical-scaling law
N = alpha^2 and the integrality law alpha^2*e+ in Z, and
recording the spectral table with the K2350 streak break as a
row.  Settles K2350 next-tasks (b) and (c) simultaneously.
Zero import; the four published kit output JSONs are
sha256-pinned and provide the expected records.

**ELLIPSOIDPARAM4_OK checks=99 failures=0**, three runs
byte-identical (stdout / stderr empty / output JSON), < 2 s
per run, exact integer/Fraction arithmetic throughout (no
floats).

- **Parametric pipeline (proved)**: every instance has the
  shape g(v) = const + l^T v - v^T A v with A symmetric integer
  positive definite (k = 3 or 2); the SAME code path derives
  c = (1/2)A^{-1}l, alpha = the MINIMAL center-denominator lcm
  (minimality machine-checked per prime), e+ = const + c^T A c,
  the identity N*g = alpha^2*e+ - w^T A w with w = alpha(v-c),
  the parity w = -alpha*c (mod alpha), the rigorous box via
  lambda_lower = det(A)/trace(A)^(k-1) <= lambda_min(A), and
  the COMPLETE enumeration of S with two membership paths.
- **L1 (canonical scaling law N = alpha^2, M = A)**: the
  published identity scales are exactly alpha^2 (1, 2, 10, 4
  -> 1, 4, 100, 16), and the w-coordinate matrix is A itself:
  the four published identities are ONE parametric theorem
  with four instantiations.
- **L2 (integrality law)**: alpha^2*e+ is an integer in every
  instance (110, 518, 6890, 946).
- **L3 (spectral table)**: lambda_min = 1, 1, 1, 2-sqrt2 -- the
  K2350 streak break is now a machine-checked table row.
- **L4 (parity law)**: w = -alpha*c (mod alpha) on ALL of S in
  every instance (the structural reason the sweep is a
  sublattice sweep).
- **L5 (gap table)**: e+ - max_S g = 0, 3/2, 9/10, 1/8.
- **Re-derivations equal to the published records**: |S| =
  2491/1990/95/133; g=0 shells 144/108/EMPTY/4 with the shell
  POINT SETS byte-equal to the pinned per-kit JSON records;
  lattice maxima 110@UNIQUE/128@6/68@3/59@UNIQUE with the
  maximizer sets byte-equal; the two 2-D wedge intersections
  re-derived (exactly 4 and exactly 6 pairs); the two 3-D
  wedge counts (14, 2) are pinned tie-ins (their wedge
  definitions are stated in their own kits, not re-derived
  here -- disclosed).

Published: kit
`research/experiments/parabola-ddim-moment-curve-s0-l3-ellipsoid-parametric-unify-1815z-20261214/`
(verifier + output JSON + 2 run logs + 2 empty stderr + README
+ MANIFEST-sha256, 8 files), K item
`research/knowledge/items/K2351-ellipsoid-parametric-unify.md`
(status proved, computed parts labeled), cross-walk Addendum 60.

FINDINGS: none.  All four pinned per-kit records reproduced
exactly.

Epistemic state (unchanged): 11x11 empty board UNKNOWN;
verdicts not consumed; check.py/build.py not run (no repo
checkout, fast-lane convention); user's computer unreachable
(scheduled task).

## Result 7 (1815z continued): the K2340 (B4T7) Gfun ellipsoid, the SECOND consecutive lambda_min = 1 streak break, and the series' first HALF-INTEGER form matrix (new K item K2352)

Claim (continued): the K2340 on-lattice window quadratic
G(b,d) = Q - m0*D = -b^2-3bd-6d^2+6d+66 (Q = 3(d+1)(b+d+4),
m0 = b+3d+9, D = b+3d-6, window nonempty iff G >= 0) admits the
2-D completing-the-square identity 25*G = 1710 - w^T M w with
w = (5b+6, 5d-4) and M = [[1,3/2],[3/2,6]] -- the series'
FIRST HALF-INTEGER form matrix (the w-form coefficients 1, 3,
6 stay integer; Sylvester runs on the integer matrix 2M =
[[2,3],[3,12]], minors 2, det 15, so det M = 15/4, trace 7,
char poly x^2-7x+15/4, eigenvalues {(7-sqrt34)/2,
(7+sqrt34)/2}).  The center c = (-6/5, 4/5) is the FIFTH
center type of the series (integer, half, tenth, quarter,
fifth).  lambda_min = (7-sqrt34)/2 is NOT 1 (4p(1) = -9 != 0;
1/2 < lambda_min < 1 < 2 < lambda_max < 7 exactly, all integer
arithmetic on 4p(x) = 4x^2-28x+15): the SECOND consecutive
break of the lambda_min = 1 streak, settling the K2340 row of
K2351 next-task (a) negatively; the K2351 parametric law
N = alpha^2 gains its fifth row (alpha = 5, N = 25) with
alpha^2*e+ = 25*342/5 = 1710 in Z, as the law predicts.

**K2340GFUN_OK checks=62 failures=0**, three runs
byte-identical (stdout / stderr empty / output JSON), < 0.5 s
per run, zero import, the two published B4T7 dependency files
(b4t7_output.json, l3_b4t7_stdout.txt) sha256-pinned.

- **Lattice maximum (proved)**: 68 at the TWO points
  (-2,1), (-1,1), both OFF-wedge -- the series' first
  TWO-POINT maximizer set (K2349 also had max 68 at 3 points:
  the coincidence 68 = 68 across templates is recorded, not
  explained); real max 342/5 = 68.4, gap 2/5 (K2347: 0, K2348:
  3/2, K2349: 9/10, K2350: 1/8); wedge max 56 at the immortal
  (2,1) (D = -1).
- **Complete superlevel set (computed, completeness by a
  PROVED containment)**: |S| = 114 points in the box
  b in [-12,10], d in [-10,12] (lambda_min > 1/2 gives
  |w|^2 < 3420, |w_i| <= 58, parity w = (1,1) mod 5); two
  membership paths agree; a +-20 box contains no further
  G >= 0 point.
- **g = 0 shell: EXACTLY 4 points** (-9,5), (-6,-1), (-6,5),
  (9,-1), all OFF-wedge, each cross-checked through
  w^T M w = 1710 -- the SECOND consecutive 4-point shell
  (after K2350), versus the 3-D instances' 144/108 and
  K2349's empty shell.
- **Wedge tie-in (computed, published-consistent)**: S
  intersected with the K2340 census wedge W = {b >= d+1,
  d >= 1} is EXACTLY the seven visible pairs: the immortals
  (2,1) (G = 56, D = -1) and (3,1) (G = 48, D = 0) and the
  five windowed (4,1) (G = 38, len 39), (5,1) (G = 26,
  len 14), (6,1) (G = 12, len 5), (3,2) (G = 27, len 10),
  (4,2) (G = 14 = 3.5*D, len 4, the closest one-point-window
  candidate) -- byte-consistent with the published
  b4t7_output.json theorem string, r2 visible_pairs = 7,
  r3 windowed = 5 / immortal = 2, immortal_pairs = 2, and the
  published stdout D3b claim string; the window classification
  is decidable by DIRECT enumeration, no monotonicity kill
  needed (the kills re-derived: Delta_b = -2b-3d-1 < 0,
  Delta_d = -3b-12d < 0, G(7,d) = -6d^2-15d+17 < 0, corner
  G(d+1,d) = -10d^2+d+65 < 0).
- **General lemma instantiation (fourth 2-D)**: d = (0,6),
  ||d||^2 = 36, e+ = 342/5, lambda = (7-sqrt34)/2,
  R^2 ~= 292.60 -> b^2+d^2 <= 292 unconditionally; the exact
  ellipse gives ||v||^2 <= 150 (attained max on S: 137).

Published: kit
`research/experiments/parabola-ddim-moment-curve-s0-l3-k2340-gfun-ellipsoid-1815z-20261214/`
(verifier + output JSON + 3 run logs + 3 empty stderr + README
+ MANIFEST-sha256, 10 files), K item
`research/knowledge/items/K2352-k2340-gfun-ellipsoid-superlevel.md`
(status proved, computed parts labeled), cross-walk Addendum 61.

FINDINGS: none.  Both pinned B4T7 records reproduced exactly;
all hand-computed values (identity, spectrum, lattice max,
|S|, shell, wedge, window lengths, balls) confirmed by the
verifier on the first run.

Epistemic state (unchanged): 11x11 empty board UNKNOWN;
verdicts not consumed; check.py/build.py not run (no repo
checkout, fast-lane convention); user's computer unreachable
(scheduled task).

## Result 8 (1815z continued): the k=1 ellipsoid identities of the three quasi-family visibility functions, the K2351 parametric laws extended to a NEW dimension, and the spectral table COMPLETE (new K item K2353)

Claim (continued): the three published 1-D visibility
functions governing the quasi/clean dichotomy of the F1 and
F3 families -- the F1 hole margin h(e) = -6e^2+4e+10 =
-2(e+1)(3e-5), the F1 prefix margin g(e) = -6e^2+10e-2 =
2-(e-1)(6e-4), and the F3 prefix margin f(b) =
-6b^2-14b+54 (K2342/K2343) -- admit the 1-D
completing-the-square identities (THEOREM J)

  9  * h(e) =   96 - 6 w^2,  w = 3e - 1  (c =  1/3, alpha = 3)
  36 * g(e) =   78 - 6 w^2,  w = 6e - 5  (c =  5/6, alpha = 6)
  36 * f(b) = 2238 - 6 w^2,  w = 6b + 7  (c = -7/6, alpha = 6)

with A = [6] SHARED by all three, the THIRD-INTEGER center
1/3 and the two SIXTH-INTEGER centers 5/6, -7/6 (new center
denominators), and the k=1 spectrum {6}: lambda_min = 6 != 1
-- a THIRD distinct spectral value after 1 and the two
irrational breaks, extending the streak break to a NEW
dimension.  The K2351 laws all hold at k=1 (machine-checked):
L1 N = alpha^2 (9, 36, 36; the w-form coefficient is A = 6
itself), L2 alpha^2*e+ in Z (96, 78, 2238), L4 the parity law
w = -alpha*c (mod alpha) on all of S, L5 the gap table
2/3, 1/6, 1/6; alpha minimality machine-checked per instance
with Fractions.  This COMPLETES K2351 next-task (a): the
B4T window quadratics (k = 2, 3) and the quasi-family
visibility functions (k = 1) fill the spectral table
lambda_min = 1, 1, 1, 2-sqrt2, (7-sqrt34)/2, 6, 6, 6.

**K1VIS_OK checks=92 failures=0**, three runs
byte-identical (stdout / stderr empty / output JSON),
< 0.5 s per run, zero import, the four published dependency
files (f1_stdout.txt, f1_output.json,
quasi_uniform_stdout.txt, quasi_uniform_output.json)
sha256-pinned.

- **Complete superlevel sets (computed, completeness by
  PROVED interval containments)**: S_h = {-1,0,1} (|S| = 3),
  S_g = {1} (|S| = 1), S_f = {-4..2} (|S| = 7), via
  w^2 <= e+/6 (16, 13, 373 -> |w| <= 4/3/19), two membership
  paths per instance, no further point in +-30, parity on
  all of S.
- **Shells = integer roots (new k=1 structure)**: S_h's
  shell is the SINGLE point {-1} -- exactly the integer root
  of -2(e+1)(3e-5), cross-checked through 6w^2 = 96; S_g
  and S_f have EMPTY shells (discriminants 52 and
  1492 = 4*373 not perfect squares): in k=1 the shell is
  precisely the integer-root set, so the shell dichotomy is
  the discriminant's squareness.  Shell-size table extends
  144/108/EMPTY/4/4 with 1/EMPTY/EMPTY.
- **Domain tie-in (computed, published-consistent)**:
  S_h and S_g intersected with {e >= 1} are both {1} (the F1
  footprint is exactly {e = 1}); S_f intersected with
  [2,8] is {2} (the F3 prefix visible ONLY at b = 2): the
  quasi/clean dichotomy is decidable by DIRECT enumeration,
  no monotonicity kill needed (kills re-derived: Delta_g =
  -12e+4 < 0, Delta_h = -12e-2 < 0, Delta_f = -(12b+20) < 0
  with the published anchors g(1)=2/g(2)=-6, h(1)=8/h(2)=-6,
  f(2)=2/f(3)=-42) -- byte-consistent with the published
  f1_stdout.txt D3b strings, the quasi_uniform_stdout.txt
  B6 string, and the f1_output.json epistemic record.
- **Lattice maxima**: 10@e=0 (unique, off-domain) / 2@e=1
  (unique, ON-domain) / 62@b=-1 (unique, off-domain); gaps
  2/3, 1/6, 1/6; on-domain maxima 8, 2, 2.
- **General lemma, k=1 rows**: R^2 ~= 2.92 / 3.46 / 21.07
  -> x^2 <= 2 / 3 / 21 unconditionally; exact intervals
  give x^2 <= 2 / 2 / 19 (h's exact ball^2 = 25/9 is
  RATIONAL, e+/6 = 16/9 a perfect-square ratio -- a new
  singular case); attained maxima 1 / 1 / 16.

Published: kit
`research/experiments/parabola-ddim-moment-curve-s0-l3-k1-visibility-ellipsoid-1815z-20261214/`
(verifier + output JSON + 3 run logs + 3 empty stderr + README
+ MANIFEST-sha256, 10 files), K item
`research/knowledge/items/K2353-k1-visibility-ellipsoid.md`
(status proved, computed parts labeled), cross-walk Addendum 62.

FINDINGS: none.  All four pinned dependency records reproduced
exactly; one verifier bug during development (a wrong perfect-
square bound for 373, 38^2 < 373 < 39^2) was caught by the
verifier itself on the first run and fixed (19^2 < 373 < 20^2).

Epistemic state (unchanged): 11x11 empty board UNKNOWN;
verdicts not consumed; check.py/build.py not run (no repo
checkout, fast-lane convention); user's computer unreachable
(scheduled task).

## Result 9 (1815z continued): the integrality law is a THEOREM, not an observation: the universal constructive proof, machine-verified on all eight instances (new K item K2354).  K2351 next-task (c) settled AFFIRMATIVELY

Claim (continued): the K2351 L2 integrality law
(alpha^2*e+ in Z, observed on 4 instances and extended to
7 by K2352/K2353) is NOT an independent arithmetic
condition -- it is a COROLLARY of the canonical scaling.

THEOREM K (PROVED, hand proof): let
g(v) = const + l^T v - v^T A v (k >= 1) with (P1) const in
Z, l in Z^k; (P2) the form Q(v) = v^T A v integer-valued on
Z^k (equivalently A_ii in Z and 2*A_ij in Z -- this covers
K2352's HALF-INTEGER form matrix); (P3) A symmetric positive
definite, c := (1/2)A^{-1}l, alpha the MINIMAL positive
integer with alpha*c in Z^k.  Then for EVERY integer point
v0, with w0 = alpha*(v0-c) in Z^k:

    alpha^2 * e+ = alpha^2 * g(v0) + Q(w0)  in Z,
    e+ := g(c),

so alpha^2*e+ in Z.  PROOF: completing the square gives
g(v) = e+ - (v-c)^T A (v-c) as an identity in v; multiply
by alpha^2 and evaluate at v0: alpha*c in Z^k gives
w0 in Z^k, (P1) gives alpha^2*g(v0) in Z, (P2) gives
Q(w0) in Z.  QED.  Corollary: e+ is rational with
denominator dividing alpha^2; the proof is CONSTRUCTIVE
(evaluate at v0 = 0).

**INTEGRITYLAW_OK checks=278 failures=0**, three runs
byte-identical (stdout / stderr empty / output JSON),
< 1 s per run, zero import, NO FLOATS AT ALL (exact
integer/Fraction arithmetic), the three published kit
output JSONs (ep4-log.json, k40ge-log.json,
k1ve-log.json) sha256-pinned.

- **All EIGHT instances verified**: K2338-corner-gap
  (alpha = 1, e+ = 110), K2344-OL (2, 259/2),
  K2344-window (10, 689/10), K2341-window (4, 473/8),
  K2340-window (5, 342/5 -- the half-integer form),
  F1-hole (3, 32/3), F1-prefix (6, 13/6), F3-prefix
  (6, 373/6): alpha^2*e+ = 110, 518, 6890, 946, 1710,
  96, 78, 2238 -- all integral, all matching the pinned
  published records (alpha, e+, alpha^2*e+, center,
  N = alpha^2).
- **Per instance the verifier checks**: the published
  form (path 1) equals const + l^T v - v^T A v (path 2)
  on a grid; the premises P1/P2 (Q(v) in Z on a grid);
  c = (1/2)A^{-1}l by exact Gaussian elimination;
  alpha*c in Z^k and alpha's MINIMALITY; e+ by BOTH
  formulas (const + c^T A c and const + l^T c / 2); the
  constructive identity at FIVE lattice points with all
  three terms integral; the denominator corollary.
- **Structural conclusion**: of the three K2351 laws,
  L2 is now a proved theorem; L1 (N = alpha^2) is the
  canonical minimal scale by construction; L4 (parity
  w = -alpha*c mod alpha) follows immediately from
  alpha*c in Z^k (w = alpha*v - alpha*c) -- the laws of
  the ellipsoid series are largely FORCED by the
  canonical scaling, a structural recognition recorded
  for the next session (L4's formal statement is the
  remaining next-task (a) of K2354).

Published: kit
`research/experiments/parabola-ddim-moment-curve-s0-l3-integrality-law-theorem-1815z-20261214/`
(verifier + output JSON + 3 run logs + 3 empty stderr + README
+ MANIFEST-sha256, 10 files), K item
`research/knowledge/items/K2354-integrality-law-theorem.md`
(status proved, computed parts labeled), cross-walk Addendum 63.

FINDINGS: none.  All three pinned records reproduced exactly.
Two verifier bugs during development (a wrong c-derivation
scale and a k=1 list-vs-scalar comparison) were caught by
the verifier itself on early runs and fixed.

Epistemic state (unchanged): 11x11 empty board UNKNOWN;
verdicts not consumed; check.py/build.py not run (no repo
checkout, fast-lane convention); user's computer unreachable
(scheduled task).
