# L3 WEDGE-SHIFT-NEGATIVITY: Proposition G (the general form of K2346's W1 monotonicity kill), with the composite-move decomposition of K2356's three upward transitions

Kit: `parabola-ddim-moment-curve-s0-l3-wedge-shift-negativity-1915z-20261214`
Verifier: `scripts/wedge_shift_negativity.py` -- prints
`WEDGESHIFTNEG_OK checks=53 failures=0`; three runs
byte-identical on stdout, stderr (empty) and the output JSON;
runtime < 1 s.

## PROPOSITION G (proved, hand proof; premises and finite conclusions machine-checked)

Let g(v) = e+ - (v-c)^T A (v-c) with A symmetric positive
definite, and let W = {x in Z^3 : x1 >= x2+1, x2 >= 2,
1 <= x3 <= x2-1} with the W-minimum m = (3,2,1) (the
coordinatewise least point of W).  Assume

- (G1) every entry of A is nonnegative, and
- (G2) the three W-minimum shifts
  shift_i(m) := g(m+e_i) - g(m) = -2(A(m-c))_i - A_ii
  are all strictly negative.

Then argmax over W is EXACTLY {m}: every v in W with v != m
has g(v) < g(m).  This is a statement over the INFINITE
wedge, not just the finite superlevel set.

PROOF: every v in W satisfies v >= m coordinatewise, so
v = m + sum k_i e_i with k_i >= 0.  Walk from m to v one
coordinate increment at a time.  At a current point u >= m,
the step shift is g(u+e_i) - g(u) = -2(A(u-c))_i - A_ii.
Since u_j - c_j >= m_j - c_j and A_ij >= 0 (G1), each term
A_ij (u_j - c_j) >= A_ij (m_j - c_j), so (A(u-c))_i >=
(A(m-c))_i, hence shift_i(u) <= shift_i(m) < 0 by (G2).
Every step strictly decreases g, so g(v) < g(m).  QED.

K2346's W1 (the K2338 monotonicity kill) is the instance of
this argument with the closed forms db = 4-4b-2d-2f,
dd = 6-4d-2b-2f, df = 8-4f-2b-2d and the W-minimum values
-14/-10/-6 (pinned in fw-log.json W1); Proposition G extracts
the GENERAL argument.

## Instance checks (all machine-checked)

- **K2338** (A = I+J, c = (0,1,2), e+ = 110): (G1) holds;
  the W-minimum shifts are -14/-10/-6, byte-equal to the
  pinned fw-log W1 at_wedge_min; the closed forms db/dd/df
  re-derived and matched to the pinned strings on a grid;
  g(b,2,1) = 108-2b^2 (fw-log g_b21) on the five wedge
  points b=3..7; all 13 non-vertex wedge intersection
  points have g < 90 (finite confirmation of the proved
  argmax); the 14 fw-log W2 g values reproduced by the
  identity.
- **K2344-OL** (M = [[6,2,2],[2,2,1],[2,1,2]], c =
  (-1/2,1,2), e+ = 259/2): (G1) holds; the W-minimum shifts
  are **-48/-18/-14** (NEW -- K2346's W1 was never run on
  this instance); the closed forms
  shift_b = -12b-4e-4f, shift_e = -4b-4e-2f+4,
  shift_f = -4b-2e-4f+6 verified on a grid; both wedge
  intersection points have g < 54 (finite confirmation).

## Composite-move decomposition (K2356 next-task (b), NEW)

K2356 recorded that the K2338 wedge g-profile in the
published lexicographic order has exactly three upward
transitions, all "from a larger-d point to the next-b point
with d=2".  Each is a COMPOSITE move +e_b followed by the
needed d/f descents, decomposed here step by step (the
b-step is strictly negative by Proposition G, the descent
steps are REVERSED shifts, strictly positive):

```
(4,3,2) -> (5,2,1): -22 + 16 + 10         = +4  (58-54)
(5,4,2) -> (6,2,1): -28 + 22 + 18 + 12    = +24 (36-12)
(6,4,1) -> (7,2,1): -30 + 22 + 18         = +10 (10-0)
```

So the upward transitions are NOT violations of shift
negativity: the descent gains simply outweigh the ascent
loss.  (Recorded as computed; the pattern -- every
lexicographic upward transition is a composite move whose
descent gains dominate -- is an observation, not a theorem.)

## Protocol

Zero import from the published verifiers; the four
published output JSONs (fw-log, b4t4_output, gap-log,
olg-log) are sha256-pinned and provide the expected records.
Exact integer/Fraction arithmetic throughout (no floats
anywhere).  Deterministic; run three times, byte-identical.
Final line `WEDGESHIFTNEG_OK`.

Self-disclosure: the first draft evaluated the reversed
shifts at the pre-descent point instead of the descended
point and FAILED its own composite-sum checks; the checks
caught the error and the evaluation point was corrected
before publication (the composite sums now reproduce the
observed g differences exactly).

Epistemic state: 11x11 empty board UNKNOWN; verdicts not
consumed; check.py/build.py not run (no repo checkout,
fast-lane convention); user's computer unreachable
(scheduled task).
