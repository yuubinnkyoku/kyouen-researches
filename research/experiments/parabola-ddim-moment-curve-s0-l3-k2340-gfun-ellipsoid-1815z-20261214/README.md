# L3 K2340-GFUN-ELLIPSOID: the exact 2-D ellipsoid identity of the K2340 (B4T7) on-lattice window quadratic, the COMPLETE integer superlevel set (114 points), and the SECOND consecutive break of the lambda_min = 1 streak

Kit: `parabola-ddim-moment-curve-s0-l3-k2340-gfun-ellipsoid-1815z-20261214`
Verifier: `scripts/k2340gfun_ellipsoid.py` -- prints
`K2340GFUN_OK checks=62 failures=0`; three runs byte-identical on
stdout, stderr (empty) and the output JSON; runtime < 0.5 s.

Setting (identical to K2340/B4T7 D3b): the K2340 7-ray template has
cap algebra with `Q = 3(d+1)(b+d+4)`, `m0 = b+3d+9`, `D = b+3d-6`,
and the window classification is governed by
`G(b,d) = Q - m0*D = -b^2-3bd-6d^2+6d+66`
(window nonempty iff `G >= 0`; B4T7 proved G strictly decreasing
on the wedge with the `G(7,d) = -6d^2-15d+17 < 0` kill for
`b >= 7` and the corner kill `G(d+1,d) = -10d^2+d+65 < 0` for
`d >= 3`).

## THEOREM I (PROVED, S1-S2): the 2-D ellipsoid identity

```
25 * G(b,d) = 1710 - w^T M w,
w = (5b+6, 5d-4),   M = [[1,3/2],[3/2,6]],
```

i.e. `G(v) = 342/5 - (v-c)^T M (v-c)` with the FIFTH-INTEGER
center `c = (-6/5, 4/5)` (the FIFTH center type of the series:
integer K2347, half-integer K2348, tenth-integer K2349,
quarter-integer K2350, fifth-integer here) and M positive
definite: Sylvester on the INTEGER matrix `2M = [[2,3],[3,12]]`
(minors 2, det 15), so `det M = 15/4`, `trace M = 7`,
characteristic polynomial `x^2-7x+15/4`, eigenvalues
`{(7-sqrt(34))/2, (7+sqrt(34))/2}` -- the SECOND consecutive
irrational spectrum.  Note `M` is the series' FIRST HALF-INTEGER
form matrix (the w-form coefficients 1, 3, 6 stay integer).

## TREND BREAK, SECOND (S2, EXACT): lambda_min = (7-sqrt(34))/2 is NOT 1

`4*p(1) = -9 != 0`, so 1 is not an eigenvalue; and
`4*p(1/2) = 2 > 0`, `4*p(1) = -9 < 0`, `4*p(2) = -25 < 0`,
`4*p(7) = 15 > 0` give `1/2 < lambda_min < 1 < 2 < lambda_max < 7`
exactly (all integer arithmetic on `4p(x) = 4x^2-28x+15`).  After
K2350's first break (`lambda_min = 2-sqrt(2)`), the SECOND
consecutive instance breaks the streak: `lambda_min = 1` is now
2 counterexamples deep (K2349 `{1,5}` was the last hit).  This
settles the K2340 row of K2351 next-task (a) NEGATIVELY for the
trend; the K2351 parametric law `N = alpha^2` gains its fifth row
(`alpha = 5, N = 25`) with `alpha^2*e+ = 25*342/5 = 1710` an
integer, as the law predicts.

Consequences (all machine-checked):

- the lattice maximum of G is **68**, attained at the TWO points
  `(-2,1), (-1,1)` -- the series' first TWO-POINT maximizer set
  (K2349 also had max 68, at 3 points: the COINCIDENCE 68 = 68
  across the two templates is recorded, not explained); the real
  maximum is 342/5 = 68.4 at c, so the real-vs-lattice gap is
  **2/5** (K2347: 0, integer center; K2348: 3/2; K2349: 9/10;
  K2350: 1/8);
- the wedge maximum is 56 at the IMMORTAL pair (2,1) (D = -1).

## COROLLARY (COMPUTED, complete by a PROVED containment): the integer superlevel set

`S = {v in Z^2 : G(v) >= 0}` is exactly
`{v : w(v)^T M w(v) <= 1710}`, contained in the box
`b in [-12,10], d in [-10,12]` (`lambda_min > 1/2` gives
`||w||^2 < 2*1710 = 3420`, `|w_i| <= 58` (58^2 = 3364 < 3420 <
59^2 = 3481), then the parity `w = (1,1) mod 5`).  The
enumeration is complete:

- **|S| = 114 points**, every member re-verified through the two
  independent paths `Q - m0*D` and the expanded polynomial, and
  the parity `w = (1,1) mod 5` holds on all of S;
- a strictly larger box ([-20,20]^2) contains NO further
  `G >= 0` point;
- the `G = 0` cap-tight shell has EXACTLY **4 points**
  `(-9,5), (-6,-1), (-6,5), (9,-1)`, all OFF-wedge, each
  cross-checked through the representation `w^T M w = 1710`
  (the 4-point shell size REPEATS K2350's 4-point shell, a second
  consecutive 4-point shell after the 3-D instances' 144/108 and
  K2349's empty shell);
- `S` intersected with the K2340 census wedge
  `W = {b >= d+1, d >= 1}` is EXACTLY the seven visible pairs of
  K2340: the immortals `(2,1)` (G = 56, D = -1) and `(3,1)`
  (G = 48, D = 0, window algebra N/A) and the five windowed
  `(4,1)` (G = 38 = 38D, window length 39), `(5,1)` (G = 26 =
  13D, length 14), `(6,1)` (G = 12 = 4D, length 5), `(3,2)`
  (G = 27 = 9D, length 10), `(4,2)` (G = 14 = 3.5D, length 4 --
  the closest one-point-window candidate) -- byte-consistent
  with the published b4t7_output.json theorem string,
  `r2 visible_pairs = 7`, `r3 windowed = 5 / immortal = 2`,
  `immortal_pairs = 2`, and the published stdout D3b claim string
  `(4,1) len 39, (5,1) len 14, (6,1) len 5, (3,2) len 10,
  (4,2) len 4`: the window classification is decidable by
  DIRECT enumeration of the ellipse, with no monotonicity kill
  needed (the kills are re-derived as cross-checks: the integer
  difference identities `Delta_b = -2b-3d-1 < 0` and
  `Delta_d = -3b-12d < 0` on the wedge, with the `G(7,d) < 0`
  and corner `G(d+1,d) < 0` anchors).

## GENERAL LEMMA instantiation (S6)

`d = (0,6)`, `||d||^2 = 36`, `e_plus = 342/5`,
`lambda = (7-sqrt(34))/2`: `R^2 ~= 292.60`, so `G >= 0` implies
`b^2+d^2 <= 292` unconditionally (the K2347 finiteness lemma,
fourth 2-D instantiation); the exact ellipse gives the sharper
`||v||^2 <= 150` (attained max on S: 137).

## Protocol

Zero import: the verifier re-derives everything from the K2340
cap algebra (`Q`, `m0`, `D`) published in K2340/b4t7; the two
published dependency files are sha256-pinned (S0) and provide
the tie-in records.  Exact integer arithmetic everywhere except
the two declared float comparisons (R^2 and the ellipse ball,
both with wide safety margins).  Deterministic; run three
times, byte-identical.  Final line `K2340GFUN_OK`.

Epistemic state: 11x11 empty board UNKNOWN; verdicts not
consumed; check.py/build.py not run (no repo checkout, fast-lane
convention); user's computer unreachable (scheduled task).
