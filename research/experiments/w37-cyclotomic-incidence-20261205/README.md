# Cyclotomic decomposition of the W(3,7) m-ovoid system

Where does the 175-dimensional kernel of the W(3,7) point/line incidence matrix
actually live, and can any counting argument on Singer orbits decide Q9.1?

Both questions are answered here by exact linear algebra.

## What is computed

1. `geom.py` builds W(3,7): 400 points, 400 totally isotropic lines, 8 points per
   line, 8 lines per point, 11200 perpendicular pairs each on a unique isotropic
   line (= 400·C(8,2)). The symplectic form is switchable (`form_std`, pairing
   coordinates (0,2)/(1,3); `form_fmx`, pairing (0,1)/(2,3), the basis used by the
   K1692 coordinates). Since all non-degenerate alternating forms on GF(7)^4 are
   equivalent, the two bases describe isomorphic geometries; running both is a
   consistency check on every reported invariant.

2. `singer_fourier.py` finds g ∈ Sp(4,7) of order exactly 25 with 16 orbits of 25
   points and 16 orbits of 25 lines, verifies g commutes with the incidence matrix
   M, and splits the rank of M over the three irreducible rational representations
   of C25 = Z/25, using the Ramanujan-sum idempotents

       P_d = (1/25) * sum_{a=0}^{24} c_d(a) g^a ,      d in {1, 5, 25}.

   Because M is g-equivariant and the components are independent g-stable
   summands, rank(M) = sum_d rank(M P_d), and rank(M P_d) = phi(d) * r_d where r_d
   is the rank of a 16x16 matrix over Q(zeta_d).

3. `orbit_counts.py` sums the 400 equations over each Singer line orbit. Every
   point of a fixed point orbit j lies on N[k][j] lines of line orbit k, so the
   count vector c_j = |S ∩ orbit j| of any m-ovoid must satisfy the exact
   necessary condition

       sum_j N[k][j] c_j = 25 m      for every line orbit k.            (*)

   Integer solvability of (*) is decided exactly (unimodular diagonalisation; all
   nonzero invariant factors turn out to be 1), and the bounded version
   0 <= c_j <= 25 is solved by ILP with every witness re-verified exactly as an
   integer vector.

4. `validate_three_cover.py` checks the aggregation on a real object: the 150
   totally isotropic lines of the published 3-cover (K1692, which is *not* Singer
   invariant) must satisfy the transposed system with m = 3.

## Results

* rank(M) = 225 splits as **9 + 36 + 180** over character orders 1, 5, 25. Since
  characters of equal order are Galois conjugate, the 16x16 Fourier block has rank
  **9 for every one of the 25 characters**, so the nullity is 7 per character and
  175 = 25 x 7. The ghost is uniformly spread; no character is tight.
* The trivial-character block is exactly N: rank 9, and all its nonzero invariant
  factors are 1. Hence N c = b is integrally solvable exactly when b lies in the
  real row space, and 1 does (N·1 = 8·1). So (*) has an integer solution for
  **every** m, and with the 0 <= c <= 25 bounds for every m in 0..8.
* Control: m = 1 is a proven impossibility (Thas), and (*) is feasible there too.
  The relaxation is therefore strictly weaker than the truth, quantified.
* Exactly 4 of the C(16,4) = 1820 orbit unions are 2-ovoids, and they partition
  the 16 orbits. This reproduces K1653/K1697 with a different Singer element.
* The real 3-cover has all 16 line-orbit counts strictly between 0 and 25
  (7,8,5,10,13,12,10,12,10,7,10,9,13,6,6,12) and satisfies the aggregate exactly
  (every entry 75). A genuine solution can be maximally non-invariant.

## What this does not do

It does not decide Q9.1. What it does is close the entire counting/parameter
family of arguments with a certificate, and locate the 175-dimensional obstruction
exactly. Q9.1 remains open.

## Reproduce

```sh
python singer_fourier.py
python orbit_counts.py
W37_FORM=fmx python singer_fourier.py
W37_FORM=fmx python orbit_counts.py
W37_FORM=fmx python validate_three_cover.py
```
