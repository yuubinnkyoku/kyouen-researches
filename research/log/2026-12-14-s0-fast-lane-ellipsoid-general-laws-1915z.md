# 2026-12-14 s0 fast lane: ellipsoid general laws (1915z)

Claim (1915z): build the GENERAL-laws layer of the parametric
ellipsoid pipeline (K2351 next-task (c)), as a zero-import kit
whose theorems are proved by hand and whose arithmetic is
machine-checked on every published instance plus a
deterministic sweep.

Scope: no branch/PR, direct main; 11x11 lane untouched;
verdicts not consumed; check.py/build.py not run (no repo
checkout, fast-lane convention); user's computer unreachable
(scheduled task).

Parallel-session note (disclosed in the kit README and the K
item): the same-line 1815z session published Theorem A as
K2354 (19:25:54Z, commit d512c908) while this kit was under
construction.  This kit is an INDEPENDENT re-derivation of
that theorem plus a 299-instance machine confirmation;
priority for the theorem statement is K2354's.  Everything
else in the kit (Theorems B/C/D/F, Proposition E, the
eight-row tie-in table) is new with this session.

## Outcome (1915z)

**ELLIPSOIDGENERAL_OK checks=6289 failures=0**, three runs
byte-identical (stdout / stderr empty / output JSON), ~7 s
per run, zero import from the published verifiers, exact
integer/Fraction arithmetic throughout (no floats anywhere),
deterministic LCG (seed 20261214).  Kit published at
`research/experiments/parabola-ddim-moment-curve-s0-l3-ellipsoid-general-laws-1915z-20261214/`
(verifier + output JSON + 3 run logs + 3 empty stderr +
README + MANIFEST-sha256), K item
`research/knowledge/items/K2355-ellipsoid-general-laws.md`,
cross-walk Addendum 64.

The theorems (all proved by the written two-line algebra;
the kit machine-checks every instantiation exactly):

- **Theorem A (integrality, = K2354)**: beta*c in Z^k for ANY
  positive integer beta (minimality not needed) implies
  beta^2*e+ in Z.  The K2351 L2 law is a formal consequence
  of the pipeline's own definition of alpha, not an
  independent arithmetic condition.
- **Theorem B (canonical-scaling classification)**: the
  integer-coordinate complete-square identities exist EXACTLY
  at beta in alpha*Z_{>0}, i.e. N = alpha^2*s^2; the minimal
  scale N = alpha^2 is FORCED (K2351 L1 completely
  classified; only-if side w(0) = -beta*c in Z^k).
- **Theorem C (parity, full lattice -- K2354 next-task (a)
  settled)**: w = alpha*(v-c) satisfies w = -alpha*c
  (mod alpha) for EVERY v in Z^k (K2351 L4 was a full-lattice
  statement all along).
- **Theorem D (integer-valuedness + gap law)**: g is
  integer-valued on Z^k; gap = e+ - max_S g lies in
  (1/alpha^2)Z_{>=0}, a positive gap is at least 1/alpha^2,
  and gap = 0 IFF alpha = 1.  Explains the K2351 L5 gap
  table denominators (0, 3/2, 9/10, 1/8, 2/5) and why only
  K2338 attained gap 0 (the family's only alpha = 1 row):
  tight gaps need LARGE alpha, not a special spectrum.
- **Theorem F (denominator formula -- K2354 next-task (c)
  settled)**: den(e+) = alpha^2 / gcd(q(alpha*c), alpha^2)
  (proof: gcd(x + alpha^2*const, alpha^2) = gcd(x,
  alpha^2)).  The published eight rows give den = 1, 2, 10,
  8, 5, 3, 6, 6 against alpha^2 = 1, 4, 100, 16, 25, 9, 36,
  36 -- a proper divisor of alpha^2 in every row except
  K2338.
- **Proposition E (lambda_min = 1 criterion)**:
  lambda_min(A) = 1 iff A - I is PSD and singular.  Four
  spectral configurations, all machine-seen: (a) streak
  det(A-I)=0 PSD (K2347/48/49; also 2/240 random
  small-coefficient forms and 4/30 battery rows -- the
  streak was not a miracle); (b) det(A-I)<0 breaks
  (K2350/K2352, det = -1, -9/4); (c) A - I positive
  definite, lambda_min > 1 -- realized by the three K2353
  k=1 rows (A=[6], det(A-I)=5) and constructed for k=2,3 by
  family F2, NOT yet seen among k>=2 template rows
  (falsifiable prediction); (d) det(A-I)=0 with A - I
  indefinite, 1 strictly inside the spectrum (battery rows
  bat-03/17/21, machine-discovered; not in the published
  rows).

Eight published rows tie-in, all byte-consistent with the
pinned per-kit JSONs (gap-log, olg-log, gfe-log, k41ge-log,
k40ge-log, k1ve-log, ep4-log -- seven pins):

| instance | alpha | alpha^2*e+ | gap | den(e+) | det(A-I) | |S| |
|---|---|---|---|---|---|---|
| K2338 corner gap | 1 | 110 | 0 | 1 | 0 | 2491 |
| K2344-OL visibility | 2 | 518 | 3/2 | 2 | 0 | 1990 |
| K2344 window Gfun | 10 | 6890 | 9/10 | 10 | 0 | 95 |
| K2341 window Gfun | 4 | 946 | 1/8 | 8 | -1 | 133 |
| K2340 window Gfun | 5 | 1710 | 2/5 | 5 | -9/4 | 114 |
| k1-F1-hole-h | 3 | 96 | 2/3 | 3 | 5 | 3 |
| k1-F1-prefix-g | 6 | 78 | 1/6 | 6 | 5 | 1 |
| k1-F3-prefix-f | 6 | 2238 | 1/6 | 6 | 5 | 7 |

Sweep (all deterministic): 240 random integer-coefficient
instances (k=2,3,4, half-integer off-diagonals included)
all pass Theorems A/B/C/D/F; 40 fully enumerated end-to-end
give gap=0 iff alpha=1 with zero exceptions; 30-row
gap-law battery (complete enumeration, 24 rows inside the
work cap): 2 gap=0 rows (both alpha=1), 22 positive-gap rows
with denominators 1/2, 1/3, 1/4, 1/7, 1/8, 2/5, 2/7, 3/20,
3/8 -- every one a multiple of 1/alpha^2; F1 (A=I+uu^T, 12
rows) realizes lambda_min=1 exactly; F2 (A=I+sum u_j u_j^T,
12 rows) realizes lambda_min>1.

Self-disclosure: two pin typos (dropped hex digits) were
caught by the pin checks themselves on the first run and
fixed before publication (the C15 / e47c6c lesson: pins are
copied from machine output, and the pin check is the guard).

## Outcome 2 (1915z): the 3-D wedge parametrized, both wedge intersections re-derived (K2356)

**WEDGEPARAM_OK checks=88 failures=0**, three runs
byte-identical (stdout / stderr empty / output JSON), < 1 s
per run, zero import, exact integer/Fraction arithmetic.
Kit published at
`research/experiments/parabola-ddim-moment-curve-s0-l3-wedge-parametric-1915z-20261214/`,
K item `research/knowledge/items/K2356-wedge-parametric.md`,
cross-walk Addendum 65.  This settles K2351 next-task (b),
the last open structural task of the ellipsoid series.

- **W0 (the parametrization)**: the K2338 kit's wedge
  {b >= d+1, d >= 2, 1 <= f <= d-1} and the K2344-OL kit's
  wedge {b >= e+1, e >= 2, 1 <= f <= e-1} are THE SAME
  half-space system in different coordinate names:
  W = {x in Z^3 : x1 >= x2+1, x2 >= 2, 1 <= x3 <= x2-1}.
  The wedge is the common encoding of the B4T visible-corner
  geometry, NOT instance-specific; its unique vertex (all
  four inequalities tight) is the W-minimum (3,2,1); the
  four one-step violations are outside W; the small-box
  census matches the closed count (56 in [1,8]^3).
- **W1 (K2338, re-derived end to end)**: c=(0,1,2), alpha=1,
  e+ = 110, identity on a 15^3 grid (both paths), |S| = 2491,
  unique maximizer (0,1,2).  NEW: S intersect W = EXACTLY
  the 14 visible corner points, byte-equal to the published
  fw-log.json W2 list (coordinates, m_corner, g, order);
  wedge max 90 at the W-minimum (3,2,1); exactly one g=0
  point on the wedge, (6,4,1).
- **W2 (K2344-OL, re-derived end to end)**: c=(-1/2,1,2),
  alpha=2, e+ = 259/2, published identity 4g = 518 - w^T M w
  on a grid, |S| = 1990 (parity sublattice of the proved
  ball), lattice max 128 at the six published points.  NEW:
  S intersect W = EXACTLY (3,2,1) (g=54, m=17, inc=286) and
  (4,2,1) (g=6, m=19, inc=374), coordinates-and-m byte-equal
  to the b4t4_output.json r2c visible_4block; wedge max 54
  at the W-minimum; the 108-point g=0 shell is disjoint
  from W.
- **W3 (structure, finite observations, NOT claimed as
  theorems)**: both wedge argmaxes are the W-minimum
  (3,2,1); wedge cost 20 (K2338) and 74 (K2344-OL); the
  K2338 wedge g-profile in the published lexicographic
  order has exactly three upward transitions, all of the
  shape "from a larger-d point to the next-b point with
  d=2" (54->58, 12->36, 0->10), the 14 g values pairwise
  distinct; the b-monotone column g(b,2,1) = 108-2b^2
  (K2346 W1) holds on the five d=2,f=1 wedge points; the
  K2344-OL second point is at L1 distance 1 from the
  vertex with a g drop of 48.

Self-disclosure (Outcome 2): the first verifier draft
predicted a g-monotone lexicographic profile and FAILED its
own check on the first run; the data showed exactly three
upward transitions, and the check was corrected to assert
that pattern instead (the check caught the wrong
prediction, not a published-record mismatch).  A tuple/list
type mismatch in the fw-log comparison was also caught by
the kit's own byte-equality check and fixed before
publication.

## Outcome 3 (1915z): Proposition G -- the general shift-negativity argument, K2356 next-tasks (b)(c) settled (K2357)

**WEDGESHIFTNEG_OK checks=53 failures=0**, three runs
byte-identical (stdout / stderr empty / output JSON), < 1 s
per run, zero import, exact integer/Fraction arithmetic.
Kit published at
`research/experiments/parabola-ddim-moment-curve-s0-l3-wedge-shift-negativity-1915z-20261214/`,
K item `research/knowledge/items/K2357-wedge-shift-negativity.md`,
cross-walk Addendum 66.

- **Proposition G (proved, hand proof)**: with g(v) = e+ -
  (v-c)^T A (v-c), the common wedge W and its W-minimum
  m = (3,2,1), if (G1) all entries of A are nonnegative
  and (G2) the three vertex shifts
  shift_i(m) = -2(A(m-c))_i - A_ii are strictly negative,
  then argmax over the INFINITE wedge is exactly {m}.  Proof:
  every v in W is >= m coordinatewise; walking from m to v
  one increment at a time, (G1) gives
  (A(u-c))_i >= (A(m-c))_i at every intermediate u, so every
  step shift is <= shift_i(m) < 0 by (G2).  K2346's W1 (the
  K2338 monotonicity kill, closed forms db/dd/df, vertex
  values -14/-10/-6 pinned in fw-log W1) is the instance of
  this argument; Proposition G extracts the general form.
- **K2338 premises and conclusions (computed)**: (G1), (G2)
  byte-equal to the pinned at_wedge_min, closed forms
  matched on a grid, g(b,2,1) = 108-2b^2 on the five wedge
  points, all 13 non-vertex wedge points have g < 90.
- **K2344-OL premises and conclusions (computed, NEW)**:
  vertex shifts -48/-18/-14 (K2346's W1 was never run on
  this instance), closed forms shift_b = -12b-4e-4f,
  shift_e = -4b-4e-2f+4, shift_f = -4b-2e-4f+6, both wedge
  points confirmed below the vertex value 54.
- **Composite-move decomposition (computed, K2356
  next-task (b) settled)**: the three upward transitions of
  the K2338 lexicographic wedge profile decompose step by
  step into one negative b-ascent plus positive reversed
  descent shifts, summing exactly to the observed g
  differences: (4,3,2)->(5,2,1): -22+16+10 = +4;
  (5,4,2)->(6,2,1): -28+22+18+12 = +24;
  (6,4,1)->(7,2,1): -30+22+18 = +10.  The upward transitions
  are NOT violations of shift negativity: the descent gains
  outweigh the ascent loss.

Self-disclosure (Outcome 3): the first verifier draft
evaluated the reversed descent shifts at the pre-descent
point instead of the descended point and FAILED its own
composite-sum checks (+12/+36/+18 instead of +4/+24/+10);
the checks caught the error and the evaluation point was
corrected before publication.

## Outcome 4 (1915z): Proposition G-2D -- the two-dimensional form, all three 2-D Gfun instances pinned (K2358)

**WEDGE2DSHIFTNEG_OK checks=52 failures=0**, three runs
byte-identical (stdout / stderr empty / output JSON), < 1 s
per run, zero import, exact integer/Fraction arithmetic.
Kit published at
`research/experiments/parabola-ddim-moment-curve-s0-l3-wedge2d-shift-negativity-1915z-20261214/`,
K item `research/knowledge/items/K2358-wedge2d-shift-negativity.md`,
cross-walk Addendum 67.

- **Proposition G-2D (proved, hand proof)**: with the 2-D
  census wedge W = {x1 >= x2+1, x2 >= 1} and its W-minimum
  m = (2,1), (G1) nonnegative entries + (G2) negative
  vertex shifts force argmax over the INFINITE wedge to be
  exactly {m}.  Same three-line proof as Proposition G
  (K2357) with k=2.
- **All three published 2-D instances re-derived and
  pinned**: K2344 window (M=[[3,2],[2,3]], vertex shifts
  -18/-12, wedge max 50 -- NEW, not in the published
  record, 4-point list (2,1)50/(3,1)32/(3,2)16/(4,1)8);
  K2341 window (M=[[3,1],[1,1]], vertex shifts -12/-3,
  wedge max 52 == the pinned k41ge S3 wedge_max, 6-point
  list); K2340 window (M=[[1,3/2],[3/2,6]], the half-
  integer form, vertex shifts -8/-18, wedge max 56 == the
  pinned k40ge S3 wedge_max, 7-point list byte-equal to
  the K2352 session log).
- With K2357 (3-D, two instances) and K2358 (2-D, three
  instances), the wedge argmax of ALL FIVE published
  ellipsoid instances is pinned by the single Proposition
  G/G-2D premise check; the half-integer form matrix is
  covered (the proof uses only nonnegativity, not
  integrality).

Self-disclosure (Outcome 4): none -- all hand-computed
predictions (vertex shifts, wedge maxima, point lists)
were confirmed by the verifier on the first run.

FINDINGS: none.  All hand-computed values (the eight-row
table, the theorem identities, the battery denominators)
were confirmed by the verifier on the first run; the two pin
typos were transcription, not computation, and were caught
by the kit's own pin checks.

Epistemic state (unchanged): 11x11 empty board UNKNOWN;
verdicts not consumed; check.py/build.py not run (no repo
checkout, fast-lane convention); user's computer unreachable
(scheduled task).

## Outcome 5 (K2359): Proposition G premise failure-mode classification (K2357 next-task (b) settled)

Kit: `research/experiments/parabola-ddim-moment-curve-s0-l3-propg-failure-modes-1915z-20261214/`
verifier `scripts/propg_failure_modes.py`
(PROPGFAILUREMODES_OK checks=75 failures=0, three runs
byte-identical, < 1 s, zero import, no dependency pins --
five self-defined instances, disclosed as outside the
published template family).

- **Lemma R (proved, hand proof; membership machine-checked
  for both wedge families)**: for W2 = {x1 >= x2+1,
  x2 >= 1} with m = (2,1) and W3 = {x1 >= x2+1, x2 >= 2,
  1 <= x3 <= x2-1} with m = (3,2,1), m+e_1 is in W but
  m+e_2 is not (and m+e_3 is not in W3).  Hence
  shift_1(m) > 0 forces g(m+e_1) > g(m) with m+e_1 in W:
  the Proposition-G conclusion ALWAYS fails.  Direction 1
  (the free direction) negativity of (G2) is necessary for
  both published wedge families; directions 2/3 admit no
  immediate witness.
- **Five constructed instances, complete S^W enumerations**
  (rigorous: lambda_min >= det/tr ball bound, exact
  isqrt box, +2 pad stability; infinite-wedge argmax =
  S^W argmax since g(m) >= 0 and W \ S has g < 0):
  - FM1 (M=[[2,1],[1,2]], c=(5,5), e+ = 150, shifts
    +18/+20): FAILS via the Lemma-R witness (3,1) with
    g = 94 > 76; argmax = THREE-point tie {(5,4),(6,4),
    (6,5)} at g = 148, each at A-distance^2 exactly 2
    from c.  |S^W| = 70.
  - FM4 (M=[[2,5],[5,20]], c=(-3,3), e+ = 308, shifts
    -2/+10, direction 2 only): HOLDS -- the reversal is
    absorbed: m+e_2 = (2,2) not in W; the two-step gain
    shift_2(m+e_1) + shift_1(m) = 0 + (-2) = -2 < 0, and
    shift_2(m+e_1) = 0 EXACTLY (g(3,2) = g(3,1) =
    g(m) - 2).  Argmax = {(2,1)}, g* = 278.  |S^W| = 29.
  - FM5 (M=[[2,1],[1,2]], c=(3/2,13/5), e+ = 1791/50,
    shifts -4/5 and +17/5, direction 2 only): FAILS via
    the DIAGONAL step: gain 7/5 - 4/5 = 3/5 > 0, argmax =
    {(3,2)} = m+(1,1), g* = 162/5.  |S^W| = 11.
  - FM2 (M=[[3,-1],[-1,3]], c=(0,0), e+ = 100, (G1)
    fails, shifts -13/-5): HOLDS, argmax = {(2,1)},
    g* = 89 -- (G1) is NOT necessary, even though S^W
    contains local reversals (5,1) shift_2 = +1 and
    (6,1) shift_2 = +3 (no direction-1 reversal can exist
    on W: shift_1 = -6b+2d-3 <= -4d-9 < 0).  |S^W| = 13.
  - FM3 (M=[[3,-1],[-1,3]], c=(27/10,17/10), e+ = 100,
    (G1) fails, both shifts -1/5): FAILS -- the negative
    cross-term tilts the A-metric; c lies exactly on the
    wedge edge b = d+1 and the interior point (3,2) =
    c+(0.3,0.3) beats m = c-(0.7,0.7) by 8/5; argmax =
    {(3,2)}, g* = 2491/25, with 9 reversal points in
    S^W yet a single-point argmax.  |S^W| = 27.
- **Classification**: (i) (G2) direction-1 negativity is
  necessary (Lemma R, general); (ii) direction-2
  negativity is sufficient but neither necessary (FM4)
  nor harmless (FM5); (iii) (G1) is sufficient but not
  necessary (FM2) and cannot be dropped (FM3).  This
  settles K2357 next-task (b) and K2358 next-task (b).
- Next tasks opened: (a) quantify the FM3 mechanism
  (negative cross-term + c near the wedge edge) as a
  sufficient condition in 2-D; (b) sweep A_n =
  [[2,n],[n,20]] to decide whether FM4's exact absorption
  (shift_2(m+e_1) = 0) is accidental or structural;
  (c) construct 3-D W3 analogues of FM4/FM5 for
  directions 2/3.

Self-disclosure (Outcome 5): none -- all hand-computed
predictions (vertex shifts, argmax sets, tie structure,
reversal points, absorption identity shift_2(m+e_1) = 0)
were confirmed by the verifier on the first run; one
argument-order bug (shift(i, v) called as shift(v, i))
was caught by the first run's traceback and fixed before
any record was produced.

Epistemic state (unchanged): 11x11 empty board UNKNOWN;
verdicts not consumed; check.py/build.py not run (no repo
checkout, fast-lane convention); user's computer unreachable
(scheduled task).

## Outcome 6 (K2360): Theorem W2 / Propositions H, H3 -- the general census-wedge argmax criterion, unifying G (K2357), G-2D (K2358) and the FM classification (K2359)

Kit: `research/experiments/parabola-ddim-moment-curve-s0-l3-w2-argmax-criterion-1915z-20261214/`
verifier `scripts/w2_argmax_criterion.py`
(W2ARGMAXCRITERION_OK checks=151 failures=0, three runs
byte-identical, < 1 s, zero import, three published output
JSONs sha256-pinned: w2sn-log, pgfm-log, wsn-log).

- **Theorem W2 (proved, hand proof; A symmetric PD with
  ANY entry signs)**: with s := -A(m-c), every v in the 2-D
  census wedge is m + t with t in the cone C =
  {t1 >= t2 >= 0}, and g(m+t) - g(m) = 2 t^T s - t^T A t.
  (W2a) exact equivalence: g* - g(m) = max(0, max over
  nonzero t in C of the gain); argmax = {m} iff that max
  is < 0.  (W2b) finite reduction: only |t|^2 <= Rw2 =
  4|s|^2 tr^2/det^2 need be checked (lambda_min >= det/tr).
- **Proposition H (sufficient; needs NEITHER (G1) NOR
  (G2))**: s1 <= 0 and s1+s2 <= 0 imply argmax = {m}.
  H is incomparable with (G1)+(G2): FM4 has (G1) but not
  H; FM2 has H but not (G1); ALL THREE published 2-D
  instances satisfy BOTH (s = (-15/2,-9/2), (-9/2,-1),
  (-7/2,-6)), so their wedge argmaxes are re-pinned by H
  alone.
- **Witness hierarchy**: t = (1,0) recovers K2359's Lemma
  R; t = (1,1) is the diagonal step (FM3, FM5).  FM4 has
  NO integer witness: the continuous diagonal-ray max
  225/32 > 0 sits at the non-integer m + (15/32)(1,1)
  while every integer k(1,1) has gain 30k - 32k^2 < 0 --
  an exact INTEGRALITY GAP (recorded as FM4_gap).  FM1's
  three-point tie is explained: t = (3,3), (4,4), (4,3)
  all attain the maximal gain 72.
- **Proposition H3 (3-D extension, hand proof)**: for W3,
  m = (3,2,1), cone C3 = {t1 >= t2 >= t3 >= 0} with the
  three-ray decomposition; s1 <= 0, s1+s2 <= 0,
  s1+s2+s3 <= 0 imply argmax = {m}.  BOTH published 3-D
  instances satisfy H3 (K2338: s = (-6,-4,-2), g(m) = 90;
  K2344-OL: s = (-21,-8,-6), g(m) = 54), all byte-equal
  to the pinned wsn-log records -- their wedge argmaxes
  are re-pinned WITHOUT Proposition G's premises.
- **Machine verification on 8 2-D + 2 3-D instances**:
  for each 2-D instance the criterion verdict (finite
  W2b region) equals the complete-enumeration verdict,
  and g* - g(m) == max(0, region max gain) exactly; all
  pinned records (wedge maxima 50/52/56 and 90/54,
  vertex shifts, FM argmax sets) are byte-equal.
- Next tasks opened: (a) practical region-size assessment
  of W2b for large-|s| template rows; (b) closed form of
  the cone max gain and the tie multiplicity (FM1's
  3-point tie generalized); (c) a practical 3-D finite
  reduction (det/tr^2 is coarse).

Self-disclosure (Outcome 6): one hand-computation error
was caught by the verifier -- K2340win's s2 is -6 (the
hand note said -18/5, a slip in the off-diagonal term);
the kit re-derives s from (M, l, const) and the published
record confirms -6.  Proposition H's verdict is unchanged
(the error did not propagate: H holds either way).  Two
trivial code bugs (str/jz concatenation) were caught by
the first run's traceback and fixed before any record was
produced.

Epistemic state (unchanged): 11x11 empty board UNKNOWN;
verdicts not consumed; check.py/build.py not run (no repo
checkout, fast-lane convention); user's computer unreachable
(scheduled task).
