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
