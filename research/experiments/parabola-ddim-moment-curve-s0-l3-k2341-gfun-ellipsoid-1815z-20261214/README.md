# L3 K2341-GFUN-ELLIPSOID: the exact 2-D ellipsoid identity of the K2341 (B4T6) on-lattice window quadratic, the COMPLETE integer superlevel set (133 points), and the FIRST BREAK of the lambda_min = 1 streak

Kit: `parabola-ddim-moment-curve-s0-l3-k2341-gfun-ellipsoid-1815z-20261214`
Verifier: `scripts/k2341gfun_ellipsoid.py` -- prints
`K2341GFUN_OK checks=54 failures=0`; three runs byte-identical on
stdout, stderr (empty) and the output JSON; runtime < 0.5 s.

Setting (identical to K2341 D3b): the K2341 6-ray template has
cap algebra `20m - inc = 2[(7-2b-e)m + Q]` with
`Q = (b+2)(b+2e+3)`, `m0 = 2b+e+7`, `D = 2b+e-7`, and the
window classification is governed by
`Gfun(b,e) = Q - m0*D = -3b^2-2be-e^2+5b+4e+55`
(window nonempty iff `Gfun >= 0`; K2341 proved Gfun strictly
decreasing on the wedge with the `Gfun(5,1) = -2` kill).

## THEOREM H (PROVED, S1-S2): the 2-D ellipsoid identity

```
16 * Gfun(b,e) = 946 - w^T M w,
w = (4b-1, 4e-7),   M = [[3,1],[1,1]],
```

i.e. `Gfun(v) = 473/8 - (v-c)^T M (v-c)` with the QUARTER-INTEGER
center `c = (1/4, 7/4)` (the FOURTH center type of the series:
integer K2347, half-integer K2348, tenth-integer K2349,
quarter-integer here) and M positive definite: Sylvester minors
3/2, characteristic polynomial `x^2 - 4x + 2`, eigenvalues
`{2-sqrt(2), 2+sqrt(2)}` -- the FIRST IRRATIONAL spectrum of the
series.

## TREND BREAK (S2, EXACT): lambda_min = 2-sqrt(2) is NOT 1

`p(1) = 1 - 4 + 2 = -1 != 0`, so 1 is not an eigenvalue; and
`4*p(1/2) = 1 > 0`, `p(1) = -1 < 0`, `p(2) = -2 < 0`,
`p(4) = 2 > 0` give `1/2 < lambda_min < 1 < 2 < lambda_max < 4`
exactly (all integer arithmetic).  The THREE-instance streak
`lambda_min = 1` (K2338/K2347 `M = I+J` eigenvalues {4,1,1};
K2344-OL/K2348 {1,(9+-sqrt(41))/2}; K2344-window/K2349 {1,5}) is
therefore NOT a family invariant of the B4T window quadratics:
the FOURTH instance falsifies it.  This settles K2349 next-task
(a) NEGATIVELY for the trend (the streak was observed, never
claimed; it is now a recorded counterexample).

Consequences (all machine-checked):

- the lattice maximum of Gfun is **59**, attained at the UNIQUE
  point `(0,2)` (OFF-wedge); the real maximum is 473/8 = 59.125
  at c, so the real-vs-lattice gap is **1/8 -- the TIGHTEST of
  the series** (K2347: 0, integer center; K2348: 3/2; K2349:
  9/10);
- the wedge maximum is 52 at the IMMORTAL pair (2,1) (D = -2).

## COROLLARY (COMPUTED, complete by a PROVED containment): the integer superlevel set

`S = {v in Z^2 : Gfun(v) >= 0}` is exactly
`{v : w(v)^T M w(v) <= 946}`, contained in the box
`b in [-10,11], e in [-9,12]` (`lambda_min > 1/2` gives
`||w||^2 < 2*946 = 1892`, `|w_i| <= 43` (43^2 = 1849 < 1892 <
44^2 = 1936), then the parity `w = (3,1) mod 4`).  The
enumeration is complete:

- **|S| = 133 points**, every member re-verified through the two
  independent paths `Q - m0*D` and the expanded polynomial, and
  the parity `w = (3,1) mod 4` holds on all of S;
- a strictly larger box contains NO further `Gfun >= 0` point;
- the `Gfun = 0` cap-tight shell has EXACTLY **4 points**
  `(-5,5), (-5,9), (-2,-3), (-2,11)`, all OFF-wedge, each
  cross-checked through the representation
  `946 = 2*w1^2 + (w1+w2)^2` -- a THIRD shell behaviour after
  the 3-D instances' 144-point (K2347) and 108-point (K2348)
  shells and K2349's EMPTY shell (dimension- and
  arithmetic-dependent, observed);
- `S` intersected with the K2341 census wedge
  `W = {b >= e+1, e >= 1}` is EXACTLY the six visible pairs of
  K2341: the immortals `(2,1)` (Gfun = 52, D = -2) and `(3,1)`
  (Gfun = 40, D = 0, window algebra N/A) and the four windowed
  `(3,2)` (Gfun = 35 = 35D, window length 36), `(4,1)`
  (Gfun = 22 = 11D, length 12), `(4,2)` (Gfun = 15 = 5D,
  length 6), `(4,3)` (Gfun = 6 = 1.5D, length 2 -- the series'
  SHORTEST window; the closest one-point-window candidate) --
  byte-consistent with the published b4t6_output.json theorem
  string, `r2 visible_pairs = 6`, `r3 windowed = 4 /
  immortal = 2`, `immortal_pairs = 2`, and the published stdout
  D3b claim string `(3,2) len 36, (4,1) len 12, (4,2) len 6,
  (4,3) len 2`: the window classification is decidable by
  DIRECT enumeration of the ellipse, with no monotonicity kill
  needed (the kill is re-derived as a cross-check: the integer
  difference identities `Delta_b = -6b-2e+2 < 0` and
  `Delta_e = -2b-2e+3 < 0` on the wedge, with the
  `Gfun(5,1) = -2` anchor).

## GENERAL LEMMA instantiation (S6)

`d = (5,4)`, `||d||^2 = 41`, `e_plus = 473/8`,
`lambda = 2-sqrt(2)`: `R^2 ~= 285.69`, so `Gfun >= 0` implies
`b^2+e^2 <= 285` unconditionally (the K2347 finiteness lemma,
third 2-D instantiation); the exact ellipse gives the sharper
`||v||^2 <= 139` (attained max on S: 130).

## Protocol

Zero import: the verifier re-derives everything from the K2341
cap algebra (`Q`, `m0`, `D`) published in K2341/b4t6; the two
published dependency files are sha256-pinned (S0) and provide
the tie-in records.  Exact integer arithmetic everywhere except
the two declared float comparisons (R^2 and the ellipse ball,
both with wide safety margins).  Deterministic; run twice,
byte-identical.  Final line `K2341GFUN_OK`.

Epistemic state: 11x11 empty board UNKNOWN; verdicts not
consumed; check.py/build.py not run (no repo checkout, fast-lane
convention); user's computer unreachable (scheduled task).
