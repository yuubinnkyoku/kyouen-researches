# w37-cyclotomic-verify-20261205

Independent verification of five claims about **W(3,7)**, the symplectic polar space of
PG(3,7).

Status: **all five claims PASS** (numbers below). The whole computation was written from
scratch for this experiment. Nothing is imported from
`research/experiments/w37-cyclotomic-incidence-20261205`; that experiment's *output JSONs*
were read only after this experiment's numbers were final, for a numerical comparison
(`output/comparison.json`, section "Comparison" below).

* `output/verify.json` — full machine-readable result (all numbers, witnesses, certificates)
* `output/witness_pointlevel.json` — point-level re-check of the claim-5 witnesses
* `output/comparison.json` — end-stage comparison with the reference experiment
* `output/run.log`, `output/compare.log`, `output/witness_pointlevel.log` — console logs

## Files

| file | content |
|---|---|
| `src/w37geom.py` | points, isotropic lines, incidence of W(3,7) (Brute force over all 2850 lines of PG(3,7)) |
| `src/gf7.py` | GF(7) matrices (inverse, nullspace, order, determinant), GF(7^4) arithmetic |
| `src/singer.py` | construction of the element of order 25 in Sp(4,7) |
| `src/exactrank.py` | exact rank over Q: Bareiss elimination, modular rank, exact integer null vectors (RREF + CRT + rational reconstruction) |
| `src/verify_w37.py` | main verification of claims 1–5 → `output/verify.json` |
| `src/witness_pointlevel.py` | re-checks the claim-5 witnesses on the raw geometry → `output/witness_pointlevel.json` |
| `src/compare_reference.py` | comparison with the reference JSONs → `output/comparison.json` |
| `src/run_bareiss.py` | helper to run the exact Bareiss rank on stored matrices |

Reproduce (Python 3.12, numpy + scipy; sympy is *not* used):

```sh
python src/verify_w37.py           # ~60 s
python src/witness_pointlevel.py   # ~2 s
python src/compare_reference.py    # ~30 s
```

## Conventions

* Field GF(7); vectors of GF(7)^4 with 0-based coordinates `x=(x0,x1,x2,x3)`.
* Form `B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2` (mod 7), matrix
  `J = [[0,1,0,0],[6,0,0,0],[0,0,0,1],[0,0,6,0]]`. This is the 0-based version of
  `x1*y2 - x2*y1 + x3*y4 - x4*y3`.
* Points = 1-spaces, stored as the normalised vector whose first non-zero entry is 1
  (the 400 points are enumerated in lexicographic order of these vectors).
* Lines = totally isotropic 2-spaces (8 points each).
* `M` = 400x400 0/1 point-vs-line incidence, `M[point][line]`. The operator
  "functions on points → functions on lines" is `M^T`, `(M^T f)(L) = sum_{P in L} f(P)`;
  `rank(M) = rank(M^T)`.

Point-orbit labels used below are fixed by the following representatives (orbit `j` is the
orbit of the listed point; orbits are ordered by their smallest point index):

```
j : representative (0-based)     j : representative (0-based)
0 : (0,0,0,1)                   8 : (0,1,1,4)
1 : (0,0,1,0)                   9 : (0,1,1,6)
2 : (0,0,1,1)                  10 : (0,1,2,1)
3 : (0,0,1,4)                  11 : (0,1,2,3)
4 : (0,0,1,6)                  12 : (0,1,3,1)
5 : (0,1,0,2)                  13 : (0,1,3,4)
6 : (0,1,0,5)                  14 : (0,1,4,2)
7 : (0,1,1,1)                  15 : (1,1,0,3)
```

## Results

### (1) Geometry — PASS

| quantity | value |
|---|---|
| number of points | **400** |
| number of totally isotropic lines | **400** |
| points per line | **8** (all 400 lines) |
| lines per point | **8** (all 400 points) |
| perpendicular pairs of distinct points | **11200** = 400·56/2 |
| pairs covered by an isotropic line | **11200**, each with multiplicity **1** |
| every covered pair perpendicular / every line totally isotropic | true / true |
| all 2-spaces of PG(3,7) (brute force) | **2850** (= Gaussian binomial [4 choose 2]_7) |
| of these, totally isotropic | **400**, and this set *equals* the 400 lines above |
| max intersection of two distinct isotropic lines | **1** |

The brute-force enumeration of all 2850 projective lines of PG(3,7) confirms that no
isotropic 2-space was missed.

### (2) rank of the incidence matrix — PASS

**rank_Q(M) = 225** (nullity 175), established exactly and independently in three ways:

* one-step fraction-free (Bareiss) elimination over Z: **225**;
* Gaussian elimination over GF(p) for p = 1000003, 999983, 2147483647: **225** each
  (a non-zero 225x225 minor mod p is a non-zero minor over Z ⇒ rank_Q ≥ 225);
* 175 exact integer null vectors (one per free column, entries bounded by 59 in absolute
  value), each verified by plain integer arithmetic to satisfy `M v = 0` ⇒ rank_Q ≤ 225;
* cross-check: floating point SVD rank = 225 (singular values 3.74 … 1.7e-14 gap).

### (3) Singer-type element of order 25 and the cyclotomic ranks — PASS

Construction: in GF(7^4) = GF(7)[t]/(t^4+t+1) take a generator g and ζ = g^96 of order 25;
its minimal polynomial is `x^4 + 5x^3 + 5x^2 + 5x + 1` (irreducible, self-reciprocal,
divides x^25−1 but not x^5−1, value at 1 is 3 ≠ 0, so it divides Φ_25). The companion
matrix C of that polynomial is conjugated into Sp(4,7) by a symplectic basis change S
carrying a non-degenerate C-invariant alternating form to J: `G = S^{-1} C S`.

```
G = [[0,0,0,6],
     [0,2,1,2],
     [1,0,0,2],
     [0,1,0,0]]        (0-based coordinates)
```

| check | value |
|---|---|
| `G^T J G = J` | **true** |
| order of G | **25** (G^5 ≠ I) |
| det G | 1 |
| orbits of ⟨G⟩ on the 400 points | **16 orbits of size 25** |
| orbits of ⟨G⟩ on the 400 lines | **16 orbits of size 25** |
| the induced line permutation is well defined (image of a line is a line) | true |
| N[k][j] = # lines of line-orbit k through a point of point-orbit j, uniform over each point orbit | true |
| row sums / column sums of N | **8 / 8** |
| **rank N** | **9** (kernel dimension 7) |

The orbit-level matrix (rows = line orbits k, columns = point orbits j):

```
   2  2  0  0  1  2  1  0  0  0  0  0  0  0  0  0
   1  1  0  1  1  0  0  1  1  0  0  1  1  0  0  0
   1  0  0  0  0  1  1  0  0  1  0  1  0  1  1  1
   1  0  1  0  0  0  0  0  2  0  0  0  0  0  2  2
   1  0  0  1  1  0  0  0  1  0  0  1  1  1  0  1
   1  1  0  1  1  0  0  1  1  0  0  1  1  0  0  0
   1  0  0  0  0  1  1  0  0  1  0  1  0  1  1  1
   0  1  1  0  0  1  1  1  0  1  1  0  0  0  1  0
   0  1  1  1  0  0  1  1  1  0  1  0  0  0  1  0
   0  1  1  1  0  0  1  1  1  0  1  0  0  0  1  0
   0  1  2  0  2  0  0  0  0  2  0  0  0  1  0  0
   0  0  2  0  0  1  0  0  1  0  0  0  2  2  0  0
   0  0  0  2  0  0  2  0  0  0  1  1  0  2  0  0
   0  0  0  1  2  0  0  0  0  1  2  0  0  0  0  2
   0  0  0  0  0  2  0  1  0  0  2  0  2  0  0  1
   0  0  0  0  0  0  0  2  0  2  0  2  1  0  1  0
```

All row sums and column sums are 8; rank = 9; Smith normal form diag = (1,...,1,0,...,0)
with nine 1's.

Component dimensions (projectors of C25 acting on the point space):
`dim V_1 = 16` (= functions constant on the 16 point orbits, and every orbit indicator is
fixed), `dim V_5 = 64`, `dim V_25 = 320`; the projectors are idempotent
(`A^2 = 25A`, `B^2 = 5B` for the integer scalings `A = Σ_{i<25} R^i`, `B = Σ_{j<5} R^{5j}`).

Ranks of `M` restricted to the components of character order 1, 5, 25
(`M^T P_1`, `M^T P_5`, `M^T P_25`, computed as the integer matrices `M^T A`,
`5 M^T B − M^T A`, `5 M^T − M^T B`):

| character order d | φ(d) | dim V_d | **rank of M restricted to V_d** |
|---|---|---|---|
| 1 | 1 | 16 | **9** |
| 5 | 4 | 64 | **36** |
| 25 | 20 | 320 | **180** |
| sum | | 400 | **225** |

Each rank is exact over Q (Bareiss) and is certified by mod-p lower bounds and by verified
integer null vectors (175 / 364 / 220 vectors respectively). The three images are
independent: the vertical stack of the three restricted maps has rank **225**, i.e. they
fill `im M^T` exactly. Note `rank(M^T P_d) = φ(d)·rank(N)` in all three cases.

Robustness: the independent element `G^2` (also of order 25) gives the same invariants
(16+16 orbits of size 25, rank N = 9, component ranks 9 / 36 / 180, 4 two-ovoids).

### (4) 2-ovoids among the 1820 unions of 4 point orbits — PASS

Exactly **4** of the C(16,4) = 1820 unions of 4 point orbits are 2-ovoids (each of the 400
lines meets them in exactly 2 points). Direct geometric check on the 400 lines gives
"400 lines with 2 points" for each of them.

| 2-ovoid | orbit set (this labelling) | points | lines meeting it in 2 points |
|---|---|---|---|
| A | **{0, 2, 10, 11}** | 100 | 400 / 400 |
| B | **{1, 7, 13, 15}** | 100 | 400 / 400 |
| C | **{3, 5, 8, 9}** | 100 | 400 / 400 |
| D | **{4, 6, 12, 14}** | 100 | 400 / 400 |

They **partition** the 16 point orbits: pairwise disjoint, union = all 16 orbits, each
orbit in exactly one of them.

Extra information (unions of *full* orbits that are m-ovoids), for m = 0..8:
counts are 1, 0, 4, 0, 6, 0, 4, 0, 1 (m = 0 empty set; m = 2 the four 2-ovoids; m = 4 the
six unions of two 2-ovoids; m = 6 the four complements of a 2-ovoid; m = 8 everything).
So *at the level of orbit unions* no odd m is possible.

### (5) the integer relaxation N c = 25·m·1 — PASS

`N c = 25 m 1` (16 equations), `c` integral with `0 ≤ c_j ≤ 25`, is feasible for
**every m = 0..8**, and infeasible for m = 9 (`Σ_j c_j = 50m ≤ 400` forces m ≤ 8; the
sum of the 16 equations is `8 Σ_j c_j = 16·25·m`).

Witnesses (verified exactly by integer arithmetic, `N c = 25 m 1`, `0 ≤ c_j ≤ 25`, and
re-verified a second time on the raw geometry without using N: for every one of the 400
lines `sum_{P in L} c[orbit(P)]/25 = m` in exact rational arithmetic, see
`output/witness_pointlevel.json`):

| m | c | Σ c_j |
|---|---|---|
| 0 | 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0 | 0 |
| 1 | 0,12,3,0,0,0,1,0,1,1,5,8,4,5,3,7 | 50 |
| 2 | 0,0,0,25,0,25,0,0,25,25,0,0,0,0,0,0 | 100 |
| **3** | **1,16,0,20,0,20,1,0,25,25,8,7,6,9,5,7** | **150** |
| 4 | 0,0,0,25,25,25,25,0,25,25,0,0,25,0,25,0 | 200 |
| 5 | 1,25,0,2,25,12,24,7,25,15,17,16,24,20,25,12 | 250 |
| 6 | 21,24,25,23,15,16,13,12,8,15,21,25,22,16,24,20 | 300 |
| 7 | 22,24,17,22,21,22,18,19,25,25,25,20,22,25,25,18 | 350 |
| 8 | 25,25,25,25,25,25,25,25,25,25,25,25,25,25,25,25 | 400 |

**m = 3 witness: c = (1, 16, 0, 20, 0, 20, 1, 0, 25, 25, 8, 7, 6, 9, 5, 7)**,
`Σ c = 150`, `N c = (75, 75, …, 75)` (all 16 entries 75). Explicitly:
`1·N[k][0] + 16·N[k][1] + 20·N[k][3] + 20·N[k][5] + 1·N[k][6] + 25·N[k][8] + 25·N[k][9]
+ 8·N[k][10] + 7·N[k][11] + 6·N[k][12] + 9·N[k][13] + 5·N[k][14] + 7·N[k][15] = 75`
for every line orbit k. Hence the m = 3 relaxation is feasible.

**m = 1: the aggregate system is feasible.** A witness is
`c = (0, 12, 3, 0, 0, 0, 1, 0, 1, 1, 5, 8, 4, 5, 3, 7)`, `Σ c = 50`, `N c = (25, …, 25)`.
Since m = 1 is a known impossibility for W(3,7), **the relaxation is strictly weaker than
the truth**: it cannot be used to rule out a 3-ovoid. (Consistently, no union of full
orbits — i.e. `c_j ∈ {0,25}` — is a 1-ovoid or a 3-ovoid, as recorded in (4).)

## Summary

| claim | verdict | key numbers |
|---|---|---|
| 1 | **PASS** | 400 points, 400 isotropic lines, 8 points/line, 8 lines/point, all 11200 perpendicular pairs on exactly one line (brute force over all 2850 lines of PG(3,7)) |
| 2 | **PASS** | rank_Q(M) = 225 |
| 3 | **PASS** | G ∈ Sp(4,7) of order 25, 16 + 16 orbits of size 25 on points/lines, rank N = 9, component ranks 9 / 36 / 180 (dims 16 / 64 / 320), sum 225 |
| 4 | **PASS** | exactly 4 two-ovoids: {0,2,10,11}, {1,7,13,15}, {3,5,8,9}, {4,6,12,14}; they partition the 16 orbits |
| 5 | **PASS** | feasible for every m = 0..8 (m = 3 witness above); m = 1 feasible too ⇒ relaxation strictly weaker than the truth |

## How the ranks are certified

Every rank over Q quoted above is exact and comes with two independent certificates:

1. **Lower bound** — Gaussian elimination over GF(p) for three primes
   (1000003, 999983, 2147483647) gives rank_p ≤ rank_Q; a non-zero r×r minor mod p is a
   non-zero integer minor.
2. **Upper bound** — the RREF over two primes is combined by CRT, rational
   reconstruction yields candidate integer null vectors (one per free column, hence
   automatically independent), and each vector is **re-verified** by plain integer
   arithmetic (`A v = 0`). nullity ≥ n − r gives rank_Q ≤ r.
3. **Independent algorithm** — one-step fraction-free (Bareiss) elimination over Z gives
   the rank directly, with exact-division assertions.

Rows 1–3 always agreed. (sympy's `Matrix.rank` was tried first and did not finish in
120 s on the 400x400 matrix, so it was not used.)

## Comparison with the reference experiment

Reference: `research/experiments/w37-cyclotomic-incidence-20261205/output/`
(`cyclotomic_rank.json`, `orbit_counts.json`, `cyclotomic_rank_fmx.json`,
`orbit_counts_fmx.json`, `validate_three_cover_fmx.json`). Details in
`output/comparison.json`. All label-invariant quantities agree:

| invariant | this experiment (exact over Q) | reference |
|---|---|---|
| rank M | 225 | 225 (mod p) |
| component ranks (order 1/5/25) | 9 / 36 / 180 | 9 / 36 / 180 (mod p) |
| component dimensions | 16 / 64 / 320 | 16 / 64 / 320 |
| point and line orbits | 16 × 25 and 16 × 25 | 16 × 25 and 16 × 25 |
| rank N, kernel dim | 9, 7 | 9, 7 |
| Smith normal form of N | nine 1's | nine 1's (`invariant_factors_nonzero`) |
| two-ovoids | 4, partitioning | 4, partitioning |
| integer solvability m = 0..8 | all true | all true |

Beyond that, an exact replay was possible: the reference stores its Singer matrix and its
form normalisation. Its matrix is symplectic for the form with index pairing (0,2),(1,3)
(`B'(x,y) = x0y2 − x2y0 + x1y3 − x3y1`), not for the pairing (0,1),(2,3) used here, which is
why the orbit numbers differ. Rebuilding the geometry with that normalisation and that
matrix (still with this experiment's own code):

* reproduces the reference's two-ovoid orbit sets **exactly**
  `{0,4,12,13}, {1,3,14,15}, {2,6,8,11}, {5,7,9,10}`;
* re-verifies **all** of the reference's stored witnesses for m = 0..8 (including m = 1
  and m = 3) exactly against the independently computed N;
* gives rank N = 9 again.

Two small discrepancies, neither affecting any claim:

* the reference reports ranks only modulo p = 2147483647 and infers equality with the
  rational rank from "the three modular ranks sum to rank(M) = 225" (valid, since
  rank_p ≤ rank_Q always); this experiment establishes all four ranks exactly over Q and
  finds the same values;
* `orbit_counts.json` also stores `diagonal_of_N`, which is not the diagonal of the raw
  16x16 orbit-incidence matrix (that diagonal is non-negative; in the reference's own
  convention it is `[1,1,1,0,0,1,0,1,0,0,0,0,0,1,1,1]`). It plays no role in the claims and
  could not be reproduced; the m-solvability data in the same file does match exactly.

## Notes / limitations

* The labelling of the 16 point orbits is convention dependent (it depends on the
  enumeration order of the points and on the chosen order-25 element). The orbit *sets* in
  (4) are therefore stated relative to the representatives listed above; the counts, the
  partition property and all ranks are labelling-independent.
* Claim (5) is about the **aggregate** system: a solution `c` with entries such as 12 or 3
  is a genuinely fractional relaxation, not the count vector of a point set. This is
  exactly why m = 1 is feasible while no 1-ovoid exists.
* No file outside this directory was created or modified; nothing was committed.
  (The working tree already contained an unrelated modification to
  `research/experiments/w37-even-q-census-20261205/census_even.py` before this experiment
  started; it was not touched.)
