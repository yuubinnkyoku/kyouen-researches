# L3 K1-VISIBILITY-ELLIPSOID: the k=1 instantiation of the parametric ellipsoid framework on the three published 1-D visibility functions of the quasi families (F1 hole h, F1 prefix g, F3 prefix f), completing K2351 next-task (a) and extending the N = alpha^2, M = A and integrality laws to a NEW dimension

Kit: `parabola-ddim-moment-curve-s0-l3-k1-visibility-ellipsoid-1815z-20261214`
Verifier: `scripts/k1vis_ellipsoid.py` -- prints
`K1VIS_OK checks=92 failures=0`; three runs byte-identical on
stdout, stderr (empty) and the output JSON; runtime < 0.5 s.

Setting: the quasi/clean dichotomy of the K2331-decomposed
quasi rays is governed, on the F1 and F3 families, by 1-D
visibility functions published in K2342/K2343:

```
F1 hole margin:    h(e) = -6e^2 + 4e + 10
                        = -2(e+1)(3e-5)
F1 prefix margin:  g(e) = -6e^2 + 10e - 2
                        = 2 - (e-1)(6e-4)
F3 prefix margin:  f(b) = -6b^2 - 14b + 54
```

## THEOREM J (PROVED, S1-S2): the three 1-D ellipsoid identities

```
9  * h(e) =   96 - 6 w^2,   w = 3e - 1   (c =  1/3, alpha = 3)
36 * g(e) =   78 - 6 w^2,   w = 6e - 5   (c =  5/6, alpha = 6)
36 * f(b) = 2238 - 6 w^2,   w = 6b + 7   (c = -7/6, alpha = 6)
```

i.e. `phi(x) = e+ - (x-c)^2 A` with `A = [6]` -- the SAME
quadratic coefficient in all three -- the THIRD-INTEGER
center `c = 1/3` and the two SIXTH-INTEGER centers `5/6`,
`-7/6` (new center denominators of the series), and the k=1
spectrum `{6}`: `lambda_min = 6 != 1`, a THIRD distinct
spectral value after 1 and the two irrational breaks
(2-sqrt2, (7-sqrt34)/2) -- the streak break extends to a NEW
dimension.

## The K2351 laws extend to k=1 (all machine-checked)

- **L1 (canonical scaling N = alpha^2, M = A)**: 9 = 3^2,
  36 = 6^2, 36 = 6^2, and the w-form coefficient is A = 6
  itself in every instance.
- **L2 (integrality law)**: `alpha^2 * e+` in Z: 96, 78,
  2238.
- **L4 (parity law)**: `w = -alpha*c (mod alpha)`: (2 mod 3),
  (1 mod 6), (1 mod 6) on ALL of S in every instance.
- **L5 (gap table)**: `e+ - max_S phi` = 2/3, 1/6, 1/6.
- alpha minimality machine-checked per instance (Fractions,
  exact): no smaller alpha has alpha*c in Z.

## COROLLARY (COMPUTED, complete by PROVED interval containments): the three integer superlevel sets

```
S_h = {-1, 0, 1}    (|S| = 3)
S_g = {1}           (|S| = 1)
S_f = {-4,-3,-2,-1,0,1,2}   (|S| = 7)
```

via the interval bounds `w^2 <= e+/6` (16, 13, 373, so
`|w| <= 4 / 3 / 19`), two membership paths per instance
(expanded polynomial + factored form for h, g; expanded +
w-form for f), no further `phi >= 0` point in +-30, and the
parity law on all of S.  The shells: `S_h`'s `phi = 0` shell
is the SINGLE point `{-1}` -- exactly the INTEGER ROOT of
the factored form `-2(e+1)(3e-5)`; `S_g`'s shell is EMPTY
(discriminant 52 not a perfect square); `S_f`'s shell is
EMPTY (discriminant 1492 = 4*373, 373 not a perfect square).
In k=1 the shell is precisely the set of integer roots, so
the shell-size dichotomy is the discriminant: the table
extends 144/108/EMPTY/4/4 with **1/EMPTY/EMPTY**.

## DOMAIN TIE-IN (S5): the dichotomy by DIRECT enumeration

`S_h ∩ {e >= 1} = {1}` and `S_g ∩ {e >= 1} = {1}` -- the F1
census footprint is exactly {e = 1}; `S_f ∩ [2,8] = {2}` --
the F3 prefix is visible ONLY at b = 2.  The quasi/clean
dichotomy is decidable by DIRECT enumeration of the
interval, with no monotonicity kill needed (the published
kills are re-derived as cross-checks: `Delta g = -12e+4 < 0`,
`Delta h = -12e-2 < 0`, `Delta f = -(12b+20) < 0` on the
domains, with the `g(1)=2/g(2)=-6`, `h(1)=8/h(2)=-6`,
`f(2)=2/f(3)=-42` anchors) -- byte-consistent with the
published `f1_stdout.txt` D3b claim strings and the
published `quasi_uniform_stdout.txt` B6 claim string, and
with the published `f1_output.json` epistemic record
("visibility margins g/h strictly decreasing with single
nonneg point e=1").

## GENERAL LEMMA instantiation (S6, k=1 rows)

`d = l` (the linear coefficient), `lambda = 6`, `e+` as
above: `R^2 ~= 2.92 / 3.46 / 21.07`, so `phi >= 0` implies
`x^2 <= 2 / 3 / 21` unconditionally; the exact intervals
give the sharper `x^2 <= 2 / 2 / 19` (h's exact ball^2 =
25/9 is RATIONAL, since `e+/6 = 16/9` is a perfect square
ratio); attained maxima on S: 1 / 1 / 16.

## Protocol

Zero import: the verifier re-derives everything from the
three published visibility functions; the four published
dependency files (f1_stdout.txt, f1_output.json,
quasi_uniform_stdout.txt, quasi_uniform_output.json) are
sha256-pinned (S0) and provide the tie-in records.  Exact
integer/Fraction arithmetic except the declared float
comparisons (the three R^2 values and the two exact-interval
balls, all with wide safety margins).  Deterministic; run
three times, byte-identical.  Final line `K1VIS_OK`.

Epistemic state: 11x11 empty board UNKNOWN; verdicts not
consumed; check.py/build.py not run (no repo checkout,
fast-lane convention); user's computer unreachable
(scheduled task).
