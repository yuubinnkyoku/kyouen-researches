# Independent re-derivation (2026-12-18)

All numbers below come from `w_ab.py`, `w_c.py`, `w_d.py` in this directory, written from
scratch; no repository module was imported.

## CLAIM A - the 25 classes of W(E6)

Lattice model checks: 27 distinct line classes, all of square -1, meet graph with
degrees [10], lambda [1], mu [5] (i.e. srg(27,10,1,5)); 72 roots found in the provably
complete box; every root's reflection permutes the 27 lines (0 failures) and the 72 roots
(0 failures); group order 51840 from 6 generators; 36 distinct reflections.

Trace engine cross-checks: two different 7-line bases agree on all 51840 elements
(0 mismatches); the explicit 7x7 matrix U maps all 27 lines correctly (sampled 60
elements, 0 failures); explicit matrix powers reproduce tr(U^k) for all 25 classes (0
mismatches); all 36 reflections have trace [5].

| # | order | cycle type on the 27 lines | tr | class size | t1 t2 t3 t4 |
|---|-------|----------------------------|----|-----------|-------------|
| 1 | 1 | 1^27 | 7 | 1 | 7 7 7 7 |
| 2 | 2 | 2^12 1^3 | -1 | 45 | -1 7 -1 7 |
| 3 | 2 | 2^12 1^3 | 1 | 540 | 1 7 1 7 |
| 4 | 2 | 2^10 1^7 | 3 | 270 | 3 7 3 7 |
| 5 | 2 | 2^6 1^15 | 5 | 36 | 5 7 5 7 |
| 6 | 3 | 3^9 | -2 | 80 | -2 -2 7 -2 |
| 7 | 3 | 3^9 | 1 | 480 | 1 1 7 1 |
| 8 | 3 | 3^6 1^9 | 4 | 240 | 4 4 7 4 |
| 9 | 4 | 4^5 2^3 1 | -1 | 540 | -1 3 -1 7 |
| 10 | 4 | 4^5 2^3 1 | 1 | 3240 | 1 3 1 7 |
| 11 | 4 | 4^5 2 1^5 | 3 | 1620 | 3 3 3 7 |
| 12 | 4 | 4^6 1^3 | 3 | 540 | 3 -1 3 7 |
| 13 | 5 | 5^5 1^2 | 2 | 5184 | 2 2 2 2 |
| 14 | 6 | 6^2 3^5 | -1 | 1440 | -1 1 5 1 |
| 15 | 6 | 6^4 3 | -1 | 1440 | -1 1 -1 1 |
| 16 | 6 | 6^2 3^2 2^4 1 | 0 | 2160 | 0 4 3 4 |
| 17 | 6 | 6^4 3 | 1 | 4320 | 1 1 1 1 |
| 18 | 6 | 6 3^4 2^3 1^3 | 2 | 1440 | 2 4 5 4 |
| 19 | 6 | 6^3 2^3 1^3 | 2 | 1440 | 2 4 -1 4 |
| 20 | 6 | 6^4 3 | 2 | 720 | 2 -2 -1 -2 |
| 21 | 8 | 8^3 2 1 | 1 | 6480 | 1 3 1 -1 |
| 22 | 9 | 9^3 | 1 | 5760 | 1 1 -2 1 |
| 23 | 10 | 10 5^3 2 | 0 | 5184 | 0 2 0 2 |
| 24 | 12 | 12^2 3 | 0 | 4320 | 0 2 3 -2 |
| 25 | 12 | 12 6 4^2 1 | 2 | 4320 | 2 0 -1 4 |

classes = 25, sum of class sizes = 51840.

Trace multiset over all 51840 elements:

| trace | -2 | -1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|-------|----|----|---|---|---|---|---|---|---|---|
| computed | 80 | 3465 | 11664 | 20820 | 13104 | 2430 | 240 | 36 | 0 | 1 |
| claimed  | 80 | 3465 | 11664 | 20820 | 13104 | 2430 | 240 | 36 | 0 | 1 |

total 51840, values [-2, -1, 0, 1, 2, 3, 4, 5, 7], trace 6 present: False, multiset matches the claim: True.

Character moments of chi_NS (from the histogram): sum tr = 51840 = |G| (trivial mult 1),
sum tr^2 = 103680 = 2|G| -> chi_NS = 1 + an irreducible of degree 6 (the E6 reflection
representation), as it must be.

## CLAIM B - how many power sums determine the class

| k | distinct prefixes (t1..tk) | claimed |
|---|----------------------------|---------|
| 1 | 9 | 9 |
| 2 | 19 | 19 |
| 3 | 24 | 24 |
| 4 | 25 | 25 |
| 5 | 25 | 25 |

Classes colliding on (t1,t2,t3) - exactly 1 group(s):

* prefix (1, 3, 1)
  * order 4, cycle type 4^5 2^3 1, (t1,t2,t3,t4) = (1, 3, 1, 7), class size 3240
  * order 8, cycle type 8^3 2 1, (t1,t2,t3,t4) = (1, 3, 1, -1), class size 6480

(For information: 19 distinct prefixes already at k=2, 5 collisions.)

## CLAIM C - Galois-stable 6-point sets in PG(2, F_2bar), char 2

| orbit type | ambient | orbit counts | sets | claimed | in general position | claimed |
|------------|---------|--------------|------|---------|---------------------|---------|
| (6,) | F_64 | 1:7, 2:7, 3:22, 6:679 | 679 | 679 | 224 | 224 |
| (5, 1) | F_32 | 1:7, 5:210 | 1470 | 1470 | 672 | 672 |
| (4, 2) | F_16 | 1:7, 2:7, 4:63 | 441 | 441 | 0 | 0 |
| (4, 1, 1) | F_16 | 1:7, 2:7, 4:63 | 1323 | 1323 | 378 | 378 |
| (3, 3) | F_8 | 1:7, 3:22 | 231 | 231 | 0 | 0 |
| (3, 2, 1) | F_64 | 1:7, 2:7, 3:22, 6:679 | 1078 | 1078 | 56 | 56 |
| (3, 1, 1, 1) | F_8 | 1:7, 3:22 | 770 | 770 | 168 | 168 |
| (2, 2, 2) | F_4 | 1:7, 2:7 | 35 | 35 | 7 | 7 |
| (2, 2, 1, 1) | F_4 | 1:7, 2:7 | 441 | 441 | 0 | 0 |
| (2, 1, 1, 1, 1) | F_4 | 1:7, 2:7 | 245 | 245 | 7 | 7 |
| (1, 1, 1, 1, 1, 1) | F_2 | 1:7 | 7 | 7 | 0 | 0 |

All set counts match: True.  All general-position counts match: True.

## CLAIM D - the explicit cubic surface

F = x^3 + x^2 y + x^2 z + x^2 w + x y z + x w^2 + y^2 z + y^2 w + y z^2 + y z w + y w^2
  + z^3 + z w^2   over F_2

dF/dx = x^2 + yz + w^2;  dF/dy = x^2 + xz + z^2 + zw + w^2;
dF/dz = x^2 + xy + y^2 + yw + z^2 + w^2;  dF/dw = x^2 + y^2 + yz.

| q | #X(F_q) | claimed | singular F_q-points |
|---|---------|---------|---------------------|
| 2 | 7 | 7 | 0 |
| 4 | 29 | 29 | 0 |
| 8 | 73 | 73 | 0 |
| 16 | 241 | 241 | 0 |
| 32 | 1057 | 1057 | n/a |

counts match: True; no singular point over F_2, F_4, F_8, F_16: True (and also none over
F_32, a bonus check).  Note that in characteristic 2 Euler's identity gives
sum x_i dF/dx_i = 3F = F, so a common zero of the four partials is automatically on the
surface: the test is exactly the singular-point test.

The implied power sums t_1..t_5 = [1, 3, 1, -1, 1], i.e. the class (8,8,8,2,1), the unique class of
order 8 in the CLAIM A table, with (t1,t2,t3,t4) = (1,3,1,-1) - the second member of the
CLAIM B k=3 collision.  This is consistent with the two tables above.

## Robustness checks (separate scripts)

* `selftest.py`: GF(2^m) axioms for m = 1..6 (commutativity, associativity,
  distributivity, inverses) all pass; |PG(2,F_2^m)| = 7, 21, 73, 273, 1057, 4161 as
  expected; PG(2,F_4) Frobenius orbits 7 of size 1 and 7 of size 2 covering all 21
  points; the PG(3,F_q) enumerator gives 15/85/585 points and the linear form
  x+y+z+w vanishes on 7/21/73 points, as it must.
* `variant.py`: every CLAIM C type whose field needs m >= 3 was recomputed with a
  different irreducible modulus (x^3+x^2+1, x^4+x^3+1, x^5+x^3+1, x^6+x^3+1) - all
  set counts and general-position counts agree with the claim.
* `variant_d.py`: CLAIM D recounted over x^3+x^2+1 (q=8) and x^4+x^3+1 (q=16): same
  counts 73 and 241 and still no singular point.  F_4 has a unique irreducible
  quadratic, so there is no alternative model for q = 4.

