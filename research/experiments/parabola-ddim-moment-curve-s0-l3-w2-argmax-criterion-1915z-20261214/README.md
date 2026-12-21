# L3 W2-ARGMAX-CRITERION: the general theory of the census-wedge argmax, unifying Proposition G (K2357), G-2D (K2358) and the failure modes (K2359)

Kit: `parabola-ddim-moment-curve-s0-l3-w2-argmax-criterion-1915z-20261214`
Verifier: `scripts/w2_argmax_criterion.py` -- prints
`W2ARGMAXCRITERION_OK checks=151 failures=0`; three runs
byte-identical on stdout, stderr (empty) and the output JSON;
runtime < 1 s.

## THEOREM W2 (2-D; hand proof, machine-checked on eight instances)

Let g(v) = e+ - (v-c)^T A (v-c) with A symmetric positive
definite (ANY entry signs), W = {x in Z^2 : x1 >= x2+1,
x2 >= 1}, m = (2,1), and s := -A(m-c).  Every v in W is
m + t with t in the cone C = {t in Z^2 : t1 >= t2 >= 0}
(t2 = v2-1 >= 0; t1 = v1-2 >= v2-1 = t2), and
g(m+t) - g(m) = 2 t^T s - t^T A t.

- **(W2a) exact equivalence**: g* - g(m) = max(0, max over
  nonzero t in C of 2 t^T s - t^T A t); the argmax set is
  {m} exactly when that max is < 0 (ties give the extra
  argmax points m+t).
- **(W2b) finite reduction**: a nonnegative gain forces
  lambda_min |t|^2 <= 2|s||t|, so only the integer t in C
  with |t|^2 <= Rw2 = 4|s|^2 tr^2/det^2 (rational bound,
  lambda_min >= det/tr for 2x2 PD) need checking.  The
  criterion verdict equals the complete-enumeration
  verdict on all eight instances, and
  g* - g(m) == max(0, region max gain) exactly.
- **Proposition H** (sufficient condition; needs NEITHER
  (G1) NOR (G2)): s1 <= 0 and s1+s2 <= 0 imply argmax =
  {m}.  Proof: t = (t1-t2)(1,0) + t2(1,1) gives
  t^T s <= 0, so the gain is < 0 for t != 0.  H is
  INCOMPARABLE with (G1)+(G2): FM4 satisfies (G1) but not
  H; FM2 satisfies H but not (G1); ALL THREE published 2-D
  instances satisfy BOTH, so their wedge argmaxes are
  re-pinned by H alone.
- **Witness hierarchy**: failure iff some nonzero t in C
  has 2 t^T s > t^T A t.  t = (1,0) recovers K2359's
  Lemma R (2 s1 > A11 <=> shift_1(m) > 0; FM1); t = (1,1)
  is the diagonal step (FM3: 28/5 > 4; FM5: 33/5 > 6).
  FM4 has NO integer witness: the continuous diagonal-ray
  maximum 225/32 > 0 sits at the NON-INTEGER point
  m + (15/32)(1,1) while every integer k(1,1) has gain
  30k - 32k^2 < 0 -- an exact integrality gap, recorded as
  FM4_gap.

## Instance roster (eight 2-D + two 3-D, all re-derived, zero import)

| instance | s = -A(m-c) | H | region max gain | minimal witness | conclusion |
|---|---|---|---|---|---|
| K2344win | (-15/2,-9/2) | yes | -18 | none | HOLDS |
| K2341win | (-9/2,-1) | yes | -12 | none | HOLDS |
| K2340win | (-7/2,-6) | yes | -8 | none | HOLDS |
| FM1 | (10,11) | no | +72 | (1,0) | FAILS |
| FM2 | (-5,-1) | yes | -13 | none | HOLDS |
| FM3 | (7/5,7/5) | no | +8/5 | (1,1) | FAILS |
| FM4 | (0,15) | no | -2 | none | HOLDS |
| FM5 | (3/5,27/10) | no | +3/5 | (1,1) | FAILS |

- The three published 2-D instances: argmax = {(2,1)} with
  wedge maxima 50/52/56 and vertex shifts -18/-12,
  -12/-3, -8/-18, all byte-equal to the pinned w2sn-log
  records (K2358).  FM1-FM5: argmax and conclusion records
  byte-equal to the pinned pgfm-log records (K2359).
- FM1's three-point tie is EXPLAINED by the criterion:
  three different cone points t = (3,3), (4,4), (4,3) all
  attain the maximal gain 72 (the continuous cone maximum
  sits at the non-integer t* = A^{-1}s = (3,4) projected
  onto the ray t1 = t2 at 3.5, flanked by the two equal
  integer gains).
- For the published instances the region max gain equals
  shift_1(m) (-18/-12/-8): with s in the negative quadrant
  the single step t = (1,0) is the best cone move.

## 3-D extension (hand proof; premises machine-checked)

For W3 = {x : x1 >= x2+1, x2 >= 2, 1 <= x3 <= x2-1},
m = (3,2,1): every v in W3 is m+t with t in the cone
C3 = {t in Z^3 : t1 >= t2 >= t3 >= 0}, decomposed as
t = (t1-t2)(1,0,0) + (t2-t3)(1,1,0) + t3(1,1,1).
**Proposition H3**: s1 <= 0, s1+s2 <= 0, s1+s2+s3 <= 0
together imply argmax over W3 = {m}.  Both published 3-D
instances satisfy H3 -- K2338: s = (-6,-4,-2) (g(m) = 90,
vertex shifts -14/-10/-6); K2344-OL: s = (-21,-8,-6)
(g(m) = 54, vertex shifts -48/-18/-14) -- all byte-equal
to the pinned wsn-log records (K2357), so their wedge
argmaxes are re-pinned WITHOUT Proposition G's premises.

## Protocol

Zero import from the published verifiers; the three
published output JSONs (w2sn-log, pgfm-log, wsn-log) are
sha256-pinned and provide the expected records.  Exact
integer/Fraction arithmetic throughout.  Deterministic;
run three times, byte-identical.  Final line
`W2ARGMAXCRITERION_OK`.

Epistemic state: 11x11 empty board UNKNOWN; verdicts not
consumed; check.py/build.py not run (no repo checkout,
fast-lane convention); user's computer unreachable
(scheduled task).
