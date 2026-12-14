# L3 K2344OL-GAP-ELLIPSOID: the exact ellipsoid identity of the K2344 off-lattice corner gap (the OL3 visibility function), the COMPLETE integer superlevel set (1,990 points), and the second instance of the K2347 decidability core

Kit: `parabola-ddim-moment-curve-s0-l3-k2344ol-gap-ellipsoid-1815z-20261214`
Verifier: `scripts/k2344olgap_ellipsoid.py` -- prints
`K2344OLGAP_OK checks=31 failures=0`; three runs byte-identical on
stdout, stderr (empty) and the output JSON; runtime < 0.5 s.

Setting (identical to K2344 OL1-OL3): the K2344 off-lattice corner
at `m = 2b+e+f+8` has corner total inc (OL2)
`6b^2+4be+4bf+2e^2+2ef+2f^2+34b+14e+12f+40`, so the corner gap
(the OL3 visibility function V) is
`g(b,e,f) = 20m - inc = -6b^2-4be-4bf-2e^2-2ef-2f^2+6b+6e+8f+120`.

## THEOREM F (PROVED, S1-S3): the half-integer ellipsoid identity

```
4 * g(b,e,f) = 518 - w^T M w,
w = (2b+1, 2e-2, 2f-4),   M = [[6,2,2],[2,2,1],[2,1,2]],
```

i.e. `g(v) = 259/2 - (v-c)^T M (v-c)` with the NON-LATTICE center
`c = (-1/2, 1, 2)` (a new feature vs K2338's integer center) and M
positive definite: Sylvester minors 6/8/10, characteristic
polynomial `x^3-10x^2+19x-10 = (x-1)(x^2-9x+10)`, eigenvalues
`{1, (9-sqrt(41))/2, (9+sqrt(41))/2}`, so `lambda_min(M) = 1`
EXACTLY (verified as `M - I` PSD by the principal-minor criterion
and singular).  This is the SECOND consecutive corner gap with
`lambda_min = 1` (K2338/K2347 was the first) -- observed, not yet
claimed as a family invariant.

Consequences (all machine-checked):

- the lattice maximum of g is **128**, attained at EXACTLY the six
  points `(-1,1,2), (-1,1,3), (-1,2,2), (0,0,2), (0,1,1), (0,1,2)`
  (all OFF-wedge): the half-integer center splits the maximizer
  into the 6 nearest lattice points of the correct w-parity
  (odd, even, even); the parity is what forbids the would-be 129
  at the even-w1 point `w = (0,1,-1)`.
- the wedge maximum is the familiar 54 at (3,2,1) (K2344 OL3);
  the wedge "cost" is 74 here (vs 20 in K2338) -- observed.

## COROLLARY (COMPUTED, complete by a PROVED containment): the integer superlevel set

`S = {v in Z^3 : g(v) >= 0}` is exactly
`{v : w(v)^T M w(v) <= 518}`, contained in the box
`b in [-11,10], e in [-10,12], f in [-9,13]`
(`lambda_min = 1` gives `||w||^2 <= w^T M w <= 518`, `|w_i| <= 22`,
then the parity of w).  The enumeration is complete:

- **|S| = 1,990 points**, every member re-verified through the two
  independent paths `g = 20m - inc` and the K2344 OL3 polynomial;
  the whole box double-checked (membership flip count 0);
- a strictly larger box contains NO further `g >= 0` point;
- the `g = 0` cap-tight shell has **108 points** (`w^T M w = 518`
  exactly), NONE on the wedge;
- `S` intersected with the K2344 off-lattice corner wedge
  `W = {b >= e+1, e >= 2, 1 <= f <= e-1}` is EXACTLY the two
  visible corners of K2344 OL3: `(3,2,1)` (g = 54, m = 17,
  inc = 286) and `(4,2,1)` (g = 6, m = 19, inc = 374),
  byte-equal to the published b4t4_output.json r2c
  `visible_4block` records and consistent with the OL2/OL3 claim
  strings: the visible-corner classification is decidable by
  DIRECT enumeration of the ellipsoid, with no monotonicity kill
  needed (K2344's V-decrease sharpens the box but is not needed
  for finiteness).

## GENERAL LEMMA instantiation (S6; the lemma is K2347's)

`d = (6,6,8)`, `||d||^2 = 136`, `e_plus = 120`, `lambda = 1`,
`R^2 = 188 + 4*sqrt(1309) ~= 332.72`, so `g >= 0` implies
`b^2+e^2+f^2 <= 332` UNCONDITIONALLY (machine-confirmed on S);
the exact ellipsoid gives the sharper `||v||^2 <= 186`
(`(sqrt(21)/2 + sqrt(259/2))^2 ~= 186.95`).  Both verified
exhaustively over S.

## Epistemic precision

Theorem F, the superlevel determination and the ball bounds are
UNCONDITIONAL arithmetic statements about the corner gap; they do
not use the VIS theorem or the wedge structure.  Off-wedge points
of S (including the 6 maximizers and the 108 shell points) are
pure arithmetic objects with NO census-visibility claim:
"census-visible corner" additionally needs VIS (K2310) and the
corner-state existence (grammar completion), which K2344
established universally (OL1-OL3, proved).  The wedge intersection
S intersect W reproduces K2344's visible corners exactly, which
makes the classification decidable by finite enumeration -- the
second instance of the K2347 decidability core, now with a
half-integer center.

## Reproduction

```
cd scripts && python3 k2344olgap_ellipsoid.py   # < 0.5 s, prints K2344OLGAP_OK
```

Dependencies (published, pinned in MANIFEST-sha256, sha256-verified
at run time): the K2344 b4t4 kit `b4t4_output.json`
(`cb4f43e3...`).

11x11 empty board: UNKNOWN; verdicts not consumed; check.py /
build.py not run (no repo checkout, fast-lane convention); user's
computer unreachable (scheduled task).
