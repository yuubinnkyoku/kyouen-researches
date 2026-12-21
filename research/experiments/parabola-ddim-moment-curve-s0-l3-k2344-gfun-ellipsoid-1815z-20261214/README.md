# L3 K2344-GFUN-ELLIPSOID: the exact 2-D ellipsoid identity of the K2344 on-lattice window quadratic, the COMPLETE integer superlevel set (95 points), and the THIRD consecutive corner-gap form with lambda_min = 1

Kit: `parabola-ddim-moment-curve-s0-l3-k2344-gfun-ellipsoid-1815z-20261214`
Verifier: `scripts/k2344gfun_ellipsoid.py` -- prints
`K2344GFUN_OK checks=33 failures=0`; three runs byte-identical on
stdout, stderr (empty) and the output JSON; runtime < 0.5 s.

Setting (identical to K2344 D3b): the K2344 on-lattice template has
cap algebra `20m - inc = 2[(6-2b-2e)m + Q]` with
`Q = b^2+4be+e^2+7b+11e+12`, `m0 = 2b+2e+9`, `D = 2b+2e-6`, and the
window classification is governed by
`Gfun(b,e) = Q - m0*D = -3b^2-4be-3e^2+b+5e+66`
(window nonempty iff `Gfun >= 0`; K2344 proved Gfun strictly
decreasing with the `Gfun(5,1) = -22` kill).

## THEOREM G (PROVED, S1-S3): the 2-D ellipsoid identity

```
100 * Gfun(b,e) = 6890 - w^T M w,
w = (10b+7, 10e-13),   M = [[3,2],[2,3]],
```

i.e. `Gfun(v) = 689/10 - (v-c)^T M (v-c)` with the NON-LATTICE
center `c = (-7/10, 13/10)` and M positive definite: Sylvester
minors 3/5, characteristic polynomial `x^2-6x+5 = (x-1)(x-5)`,
eigenvalues `{1, 5}`, so `lambda_min(M) = 1` EXACTLY (verified as
`M - I = [[2,2],[2,2]]` PSD by the principal-minor criterion and
singular).  This is the THIRD consecutive corner-gap form with
`lambda_min = 1`, after K2338/K2347 (`M = I+J`, eigenvalues
{4,1,1}) and K2344-OL/K2348 ({1, (9+-sqrt(41))/2}) -- observed
across 2-D and 3-D, integer and non-integer centers; still not
claimed as a family invariant.

Consequences (all machine-checked):

- the lattice maximum of Gfun is **68**, attained at EXACTLY the
  three points `(-1,1), (-1,2), (0,1)` (all OFF-wedge); the
  non-lattice maximum is 689/10 = 68.9 at c;
- the wedge maximum is 50 at the IMMORTAL pair (2,1) (D = 0) --
  the unique pair where the cap gap never dies.

## COROLLARY (COMPUTED, complete by a PROVED containment): the integer superlevel set

`S = {v in Z^2 : Gfun(v) >= 0}` is exactly
`{v : w(v)^T M w(v) <= 6890}`, contained in the box
`b in [-9,7], e in [-7,9]` (`lambda_min = 1` gives
`||w||^2 <= 6890`, `|w_i| <= 83` (83^2 = 6889 <= 6890 < 84^2),
then the parity `w = (7,7) mod 10`).  The enumeration is complete:

- **|S| = 95 points**, every member re-verified through the two
  independent paths `Q - m0*D` and the expanded polynomial;
- a strictly larger box contains NO further `Gfun >= 0` point;
- the `Gfun = 0` cap-tight shell is **EMPTY**: no lattice point
  attains Gfun = 0 (a new phenomenon vs the 3-D instances'
  144-point and 108-point shells), and every member of S satisfies
  the strict inequality `w^T M w < 6890`;
- `S` intersected with the K2344 census wedge
  `W = {b >= e+1, e >= 1}` is EXACTLY the four visible pairs of
  K2344: the immortal `(2,1)` (Gfun = 50, D = 0) and the three
  windowed `(3,1)` (Gfun = 32 = 16D, window length 17), `(3,2)`
  (Gfun = 16 = 4D, length 5), `(4,1)` (Gfun = 8 = 2D, length 3) --
  byte-consistent with the published b4t4_output.json D3b claim
  string and `r2 visible_pairs = 4`: the window classification is
  decidable by DIRECT enumeration of the ellipse, with no
  monotonicity kill needed (K2344's Gfun-decrease sharpens the
  box but is not needed for finiteness or decidability).

## GENERAL LEMMA instantiation (S6; the lemma is K2347's)

`d = (1,5)`, `||d||^2 = 26`, `e_plus = 66`, `lambda = 1`,
`R^2 = 79 + sqrt(7540)/2 ~= 122.43`, so `Gfun >= 0` implies
`b^2+e^2 <= 122` UNCONDITIONALLY (machine-confirmed on S); the
exact ellipse gives the sharper `||v||^2 <= 95`
(`(sqrt(218)/10 + sqrt(689/10))^2 ~= 95.61`).  Both verified
exhaustively over S.

## Epistemic precision

Theorem G, the superlevel determination and the ball bounds are
UNCONDITIONAL arithmetic statements about the window quadratic;
they do not use the VIS theorem or the wedge structure.  The
window semantics (window = [m0, m0+floor(Gfun/D)], visible pairs)
is K2344's proved D3b; this kit makes that classification decidable
by finite enumeration and confirms the four visible pairs exactly.
Off-wedge points of S (including the 3 maximizers) are pure
arithmetic objects with NO census-visibility claim.

## Reproduction

```
cd scripts && python3 k2344gfun_ellipsoid.py   # < 0.5 s, prints K2344GFUN_OK
```

Dependencies (published, pinned in MANIFEST-sha256, sha256-verified
at run time): the K2344 b4t4 kit `b4t4_output.json`
(`cb4f43e3...`).

11x11 empty board: UNKNOWN; verdicts not consumed; check.py /
build.py not run (no repo checkout, fast-lane convention); user's
computer unreachable (scheduled task).
