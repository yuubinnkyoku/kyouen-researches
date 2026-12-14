# L3 K2338-GAP-ELLIPSOID: the exact ellipsoid identity of the K2338 corner gap, the COMPLETE integer superlevel set (2,491 points), and the finiteness/decidability core of the monotonicity-kill pattern

Kit: `parabola-ddim-moment-curve-s0-l3-k2338-gap-ellipsoid-1815z-20261214`
Verifier: `scripts/k2338gap_ellipsoid.py` -- prints
`K2338GAP_OK checks=26 failures=0`; two runs byte-identical on
stdout, stderr (empty) and the output JSON; runtime < 0.1 s.

Setting (identical to K2346 / the K2338FW kit): the K2338
off-lattice corner gap
`g(b,d,f) = 20*(b+d+f+6) - QF(b,d,f)` with
`QF = 2(b^2+d^2+f^2+bd+bf+df) + 14b + 12d + 10f + 24`.

## THEOREM E (PROVED, S1-S3): the ellipsoid identity

```
g(b,d,f) = 110 - [ b^2 + (d-1)^2 + (f-2)^2 + (b+d+f-3)^2 ].
```

The bracket is `(v-c)^T M (v-c)` with `c = (0,1,2)` and
`M = [[2,1,1],[1,2,1],[1,1,2]] = I + J` (J = all-ones).  Machine
checks: the identity on a 13-value product grid per variable
(complete for degree 2), the quadratic-part identity
`2(b^2+d^2+f^2+bd+bf+df) = b^2+d^2+f^2+(b+d+f)^2` (this IS
`M = I + J`), Sylvester's criterion (leading minors 2, 3, 4), the
characteristic polynomial `(2-x)^3-3(2-x)+2 = (1-x)^2(4-x)`
(eigenvalues 4, 1, 1, so `lambda_min(M) = 1` exactly), and
`ell(v) - ||v-c||^2 = (b+d+f-3)^2 >= 0` (the lambda_min = 1 fact as
an identity, not an estimate).

Consequences (all machine-checked):

- `g` is strictly concave with a UNIQUE maximum
  `g(0,1,2) = 110`, an OFF-wedge point (the wedge maximum is the
  familiar 90 at the W-minimum (3,2,1), consistent with K2346's
  monotonicity).
- `lambda_min(M) = 1` is what makes K2346's W1 shift negativity
  structural rather than accidental.

## COROLLARY (COMPUTED, complete by a PROVED containment): the integer superlevel set

`S = {v in Z^3 : g(v) >= 0}` is exactly the set of integer points
of the explicit ellipsoid
`b^2 + (d-1)^2 + (f-2)^2 + (b+d+f-3)^2 <= 110`, contained in the
box `b in [-10,10], d in [-9,11], f in [-8,12]` (each squared term
is `>= 0` and `<= 110`).  The enumeration is complete:

- **|S| = 2,491 points**, every member re-verified through the
  independent path `g = 20*m_corner - QF`, and the whole box
  double-checked (membership flip count 0);
- a strictly larger box (`b in [-14,14]` etc.) contains NO further
  `g >= 0` point (completeness);
- the `g = 0` cap-tight shell has **144 points**, of which exactly
  ONE lies on the wedge: `(6,4,1)` -- K2346's gap-0 visible corner;
- `S` intersected with the wedge
  `W = {b >= d+1, d >= 2, 1 <= f <= d-1}` is EXACTLY the 14 visible
  corner points of K2346, byte-equal to the published fw-log W2
  list: the visible-corner classification is decidable by DIRECT
  enumeration of the ellipsoid, with no monotonicity argument
  needed (W1 sharpens the box but is not needed for finiteness).

## GENERAL LEMMA (proved; S6 instantiates): the decidability core of the closing pattern

For any corner gap of the family shape
`g(v) = 20*(a.v + m0) - (v^T M v + c.v + c0)` with `M` positive
definite (the shape every off-lattice corner law of the B4T series
has produced so far), `{g >= 0} intersect Z^k` is FINITE and
contained in the explicit ball

```
||v|| <= R = (||d|| + sqrt(||d||^2 + 4*lambda*e_plus)) / (2*lambda),
d = 20a - c,  e = 20m0 - c0,  e_plus = max(e, 0),
lambda = lambda_min(M) > 0.
```

Proof: Rayleigh quotient `v^T M v >= lambda*||v||^2`, Cauchy-Schwarz
`d.v <= ||d||*||v||`; `g(v) >= 0` forces the downward parabola
`lambda*t^2 - ||d||*t - e` (at `t = ||v||`) nonpositive, hence
`||v|| <= R`.  Integer points in a ball are finite, so the
visible-corner classification is always decidable by finite
enumeration.  This is the provable half of K2346's "unclaimed"
generalization observation: the monotonicity kill gives the SHARP
box, positive definiteness alone gives finiteness and decidability.

K2338 instantiation (machine-checked on S): `d = (6,8,10)`,
`||d||^2 = 200`, `e = 96`, `lambda = 1`,
`R = (sqrt(200)+sqrt(584))/2`, `R^2 = 196 + 20*sqrt(73) ~=
366.88`, so `g >= 0` implies `b^2+d^2+f^2 <= 366` UNCONDITIONALLY
(no wedge assumption); the exact ellipsoid gives the sharper
`||v||^2 <= 161` (`(sqrt(5)+sqrt(110))^2 ~= 161.90`).  Both
verified exhaustively over S.

## Epistemic precision

Theorem E, the superlevel determination and the general lemma are
UNCONDITIONAL arithmetic statements about the gap function; they do
not use the VIS theorem or the wedge structure.  Off-wedge points
of S (including the maximizer (0,1,2) and the 143 off-wedge g=0
points) are pure arithmetic objects with NO census-visibility
claim: "census-visible corner" additionally needs VIS (K2310) and
the corner-state existence (grammar completion), which is
established on the wedge (computed to m_corner <= 150 by K2346;
universal promotion is K2338-OL, the owner session's target,
untouched here).

## Reproduction

```
cd scripts && python3 k2338gap_ellipsoid.py   # < 0.1 s, prints K2338GAP_OK
```

Dependencies (published, pinned in MANIFEST-sha256, sha256-verified
at run time): the K2338FW kit `fw-log.json` (`06f582f3...`).

11x11 empty board: UNKNOWN; verdicts not consumed; check.py /
build.py not run (no repo checkout, fast-lane convention); user's
computer unreachable (scheduled task).
