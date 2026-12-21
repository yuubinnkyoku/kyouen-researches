# Odd-order symmetry census for a 3-ovoid of W(3,7)

## Question

Q9.1 asks whether `W(3,7)` has a 3-ovoid: a set of 150 points meeting every
isotropic line in exactly 3 points.  The symmetry route is the sharpest known
reduction at `q = 7`, and it splits in two by parity of the stabiliser order:

* **even order** — closed by K1714 (and the earlier K1610 (9)): for `q = 3 mod 4`
  a non-trivial m-ovoid has odd-order stabiliser, so no 2- or 4-group stabilises
  a 3-ovoid at `q = 7`.
* **odd order** — `K1695` ran an orbit-subset census on **45 cyclic subgroups
  obtained by random sampling** of `Sp(4,7)`.  Their orders were
  6, 7, 8, 12, 14, 16, 21, 24, 25, 28, 42, 48, 50, 56.  Orders 3, 5, 9, 15, 35,
  45, 49 never appear, so elements of order 3 and 5 had **never been tested**,
  and order 7 was tested only on sampled representatives rather than on
  conjugacy classes.

This experiment replaces the sampling by a **class-complete** classification and
census.

## Method

1. `sp47.py` enumerates every `GL(4,7)` similarity class by rational canonical
   form: a multiset of monic polynomials of total degree 4, restricted to those
   with non-zero constant term (`x` itself gives a nilpotent, non-invertible
   companion).  The enumeration yields **2394 classes** (cross-checked: the
   numbers of monic irreducibles of degree 1 to 4 are 7, 21, 112, 588).
2. A class meets `Sp(4,7)` iff some non-degenerate **alternating** form `J`
   satisfies `C^T J C = J`; the code solves that linear system and tests every
   element of the solution space for non-degeneracy.  This filter is not a
   formality: 13 of the 19 similarity classes of prime order 3, 5, 7 are
   excluded by it.
3. For each surviving class a representative `g` is conjugated into the standard
   symplectic basis and verified: `g^T J g = J`, the matrix order, and
   `B(gx,gy) = B(x,y)` on all 400 points.
4. Orbits of `<g>` on the 400 points and on the 400 lines give two orbit-subset
   problems: a union of point orbits meeting every line in `m` points (point
   side), and a union of line orbits meeting every point in `m` lines (line
   side).  Both are decided exactly by `orbsearch2.exe`.
5. `ilp.py` re-decides selected instances with HiGHS (`scipy.optimize.milp`) as
   an algorithmically independent check.

`orbsearch2.c` is `orbsearch.c` from `q91-independent-attack-20261205` extended
with an optional total-size constraint.  The constraint is logically implied by
the line constraints (summing them gives `8|S| = 400m`), so it prunes without
changing the solution set; every run reports whether it completed.

## Calibration

* `m = 0` and `m = 8` must have exactly one solution each (the empty set and the
  whole point/line set).  Both hold for all 12 instances.
* `m = 1` on the point side must have **zero** solutions: `W(3,q)` has no ovoid
  for odd `q` (Thas).  It returns 0 for all six classes; this was the test that
  exposed a swapped-incidence bug in the first version of this code.
* `m = 1` on the line side is a spread of `W(3,7)`, which does exist, and the
  solutions were verified directly: 50 pairwise disjoint lines covering all 400
  points.
* The orbit sizes derived inside `orbsearch2` (`sum_l c[i][l] / 8`) are asserted
  against the sizes recorded by `census.py` for all 12 instances.

## Files

| file | role |
| --- | --- |
| `sp47.py` | field/vector/polynomial arithmetic, similarity classes, invariant-form test, symplectic conjugation |
| `census.py` | geometry, class representatives, orbit incidence, `output/classes.json` |
| `orbsearch2.c` | exhaustive orbit-subset solver with optional size bound |
| `orbsearch.c` | original solver from `q91-independent-attack-20261205`, kept for provenance |
| `ilp.py` | HiGHS cross-check |
| `run_census.py` | driver, writes `output/census_orbits.json` |
| `output/classes.json` | the six classes, matrices, orbit profiles |
| `output/orbinc_*.txt` | orbit-incidence data, `K NL` then `K` rows of `NL` integers |

## Reproduction

```sh
gcc -O2 -o orbsearch2.exe orbsearch2.c
python census.py            # writes output/classes.json and the orbinc files
python run_census.py        # writes output/census_orbits.json
python ilp.py output/orbinc_p3_00_lines.txt
```

## Results (K1734)

Odd element orders in `Sp(4,7)` are exactly `{1, 3, 5, 7, 21, 25}`; of the 19
`GL(4,7)` similarity classes of prime order 3, 5, 7 exactly 9 meet `Sp(4,7)`:
**2 of order 3, 1 of order 5, 6 of order 7**.  The six order-7 classes are two
inside each unipotent Jordan type (2,1,1), (2,2), (4); that the splitting is real
is visible inside this experiment, since the two type-(2,2) classes have 58 and
70 line orbits respectively and so are not conjugate.  Type (3,1) is excluded by
the invariant-form test, as it must be (a size-3 Jordan chain plus a fixed vector
would need an odd-dimensional non-degenerate symplectic subspace).

`m = 3`, both sides, 9 covering classes:

| class | point side (3-ovoid of W(3,7)) | line side (3-ovoid of Q(4,7)) |
| --- | --- | --- |
| order 3, (0,2,2) | **0, by proof** | **1, constructed and verified** |
| order 3, (2,1,1) | 0, ILP only | 0, ILP only |
| order 5 | 0, ILP only | **1, constructed and verified** |
| order 7 (2,1,1)a | 0, ILP only | 0, complete DFS, 3 nodes |
| order 7 (2,1,1)b | 0, ILP only | 0, complete DFS, 3 nodes |
| order 7 (2,2)a | 0, ILP only | 0, complete DFS, 7 nodes |
| order 7 (2,2)b | 0, complete DFS, 56 nodes | 0, complete DFS, 7 nodes |
| order 7 (4)a | 0, complete DFS, 321 nodes | 0, complete DFS, 3 nodes |
| order 7 (4)b | 0, complete DFS, 321 nodes | 0, complete DFS, 3 nodes |

The two feasible line-side cells are not a curiosity: they are the control that
shows the ILP is not returning "infeasible" systematically.  Both were built into
explicit sets of 150 lines, checked to meet every point exactly 3 times, and
checked to be invariant under the corresponding element
(`output/three_covers.json`).  By the duality verified in K1733 they are 3-ovoids
of `Q(4,7)` with non-trivial odd-order stabilisers.

The point side therefore has no invariant 3-ovoid in any of the 9 classes, but
only 4 of the 9 are certified (1 proof, 3 complete searches); the other 5 rest on
HiGHS infeasibility and are recorded as evidence, not proof.

## Bugs found by these controls

1. `orbit_incidence` was called with the line list where the point-to-lines map
   belongs and vice versa.  The orbit sizes derived from the incidence data are
   `8|O|` in both readings, so the size check could not see it; it surfaced
   because `m = 1` on the point side returned 3 solutions although no ovoid of
   `W(3,q)` exists for odd `q`.
2. The order of a Jordan block was taken to be `ord(p)·q` for `e >= 2` instead of
   `ord(p)·q^ceil(log_q e)`.  This is only wrong when `e > q`, so it was harmless
   at `q = 7` and wrong at `q = 3`; the `q = 3` brute-force calibration caught it.
3. The alternating-form basis was hard-coded modulo 7, which silently degenerates
   over `F_3`.
