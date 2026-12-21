# Independent counts of partial spreads of GQ(2,2) (doily)

Experiment: `gq22-spread-blocking-20261201`, sub-task `independent_counts`.
Everything here is a self-contained recomputation; no other file in the repo was
modified.

## Model

* points = the 15 two-element subsets (edges) of `{1..6}`;
* lines = the 15 partitions of `{1..6}` into three pairs;
* incidence = containment; two points are **collinear iff the 2-subsets are
  disjoint** (a `<` pairs with the remaining two pairs `>` is then the unique
  line through them).

Each point lies on 3 lines and is collinear with exactly 6 of the other 14
points, so `s = t = 2`: this is GQ(2,2), the doily. (Checked in `compute.py`.)

Under the task's definition, a **partial spread** is a set of pairwise
non-collinear points, i.e. a set of **pairwise intersecting edges of K6**. A
**spread** is a partial spread of size 5.

## Method 1 — brute force

Enumerate all `C(15,k)` point subsets and keep those that are pairwise
intersecting (`compute.py`, method 1). Counts:

| k | C(15,k) | intersecting |
|---|---------|--------------|
| 0 | 1 | 1 |
| 1 | 15 | 15 |
| 2 | 105 | 60 |
| 3 | 455 | 80 |
| 4 | 1365 | 30 |
| 5 | 3003 | 6 |

Maximal size found: **5**.

## Method 2 — classification and closed forms

### Classification (EKR / Hilton–Milner for 2-subsets of a 6-set)

Every pairwise-intersecting family `F ⊆ C({1..6},2)` is either a **star**
(all edges through one vertex) or a **triangle** (the three edges of some
`K3`); moreover a family that is not a star is *exactly* the edge set of one
triangle.

*Proof of the non-star case.* Suppose `F` is pairwise intersecting and not a
star. Take two edges of `F` sharing a vertex, say `{1,2}` and `{1,3}` (they must
share one, and if all edges shared one vertex `F` would be a star). Since `F`
is not a star, some `f ∈ F` misses vertex 1. For `f` to meet both `{1,2}` and
`{1,3}` it must be `{2,3}`. Now any `g ∈ F` must meet each of the three edges
`{1,2}`, `{1,3}`, `{2,3}`: a 2-subset meeting all three is one of them.
(If `g = {1,x}` with `x ∉ {1,2,3}` it misses `{2,3}`; if `g = {x,y}` with both
outside `{1,2,3}` it misses all three.) Hence `F = {{1,2},{1,3},{2,3}}`. ∎

Equivalently: this is the `n = 2k = 6`, `k = 2` case of Erdős–Ko–Rado, where
`C(5,1) = 5` is the maximum and the extremal families are the stars; the
Hilton–Milner "non-trivial" maximum for `n > 2k` degenerates here to the
triangles, which have only 3 edges. Note that for `n = 2k` the EKR bound is
attained by stars only, and a non-star family has size ≤ 3.

The script verifies the classification on every one of the 192 families found
by brute force: each family is either contained in a star or is a full
triangle (0 exceptions).

### Counting

Let `N(k)` be the number of partial spreads of size `k`.

* **k = 0**: the empty family, `N(0) = 1`.
* **k = 1**: one edge, `N(1) = C(6,2) = 15`. Via stars: `6·C(5,1) = 30`, but
  every edge lies in the two stars at its endpoints, so divide by 2:
  `6·C(5,1)/2 = 15`.
* **k = 2**: two distinct intersecting edges share **exactly one** vertex, so
  the family is a subset of exactly one star. Inclusion–exclusion is trivial:
  `N(2) = 6·C(5,2) = 6·10 = 60`. (A 2-edge family can never be a subset of two
  different stars, whose intersection is the single edge joining their
  centres.)
* **k = 3**: star triples `6·C(5,3) = 60`, and these are pairwise disjoint as
  families (a 3-edge family cannot lie in two stars). Triangle-only families:
  every 3-edge subset of a triangle is the whole triangle, and no triangle is
  contained in a star; there are `C(6,3) = 20` of them. So
  `N(3) = 60 + 20 = 80`.
* **k = 4**: non-star families have at most 3 edges, so all are star subsets,
  each in a unique star: `N(4) = 6·C(5,4) = 30`.
* **k = 5**: `N(5) = 6·C(5,5) = 6`; a pairwise-intersecting 5-edge family must
  be a full star (the triangle case caps at 3, so the EKR bound 5 is attained
  only by stars).

Uniform form:

```
N(0) = 1
N(1) = C(6,2) = 15
N(k) = 6·C(5,k) + C(6,3)·[k = 3]      for k >= 2
```

i.e. `N(k) = 6·C(5,k)` except that `k = 3` gains the 20 triangles:
`1, 15, 60, 80, 30, 6` (sum 192).

## Reconciliation

Method 1 and Method 2 agree for every `k = 0..5` (see `result.json`,
`"match": true`). Sum over all sizes is `192`, which matches the count of
pairwise-intersecting edge families of `K6` obtained by brute force.

## Maximal partial spreads and extendability

A partial spread is **maximal** when no further point can be added while
keeping pairwise non-collinearity.

| k | maximal | why |
|---|---------|-----|
| 0 | 0 | add any point |
| 1 | 0 | add another edge through the same vertex |
| 2 | 0 | add a third edge through the common vertex |
| 3 | **20** | exactly the triangles: any edge meeting all three sides of a triangle is one of its sides |
| 4 | 0 | a 4-edge family is a star subset, extend it to the full star |
| 5 | **6** | the six stars = the six spreads |

So the expectation "only size 5 is maximal" is **false under the stated
definition**: the `C(6,3) = 20` triangles are maximal partial spreads of size 3
(e.g. `{(1,2),(1,3),(2,3)}`). This is the point where partial *ovoids* of the
doily differ from the naive intuition: the doily has maximal partial ovoids of
size 3 as well as ovoids of size 5.

Likewise "every partial spread of size < 5 extends" is false, and the failure
is exactly the 20 triangles. For each `k`, the number of partial spreads that
do extend to a spread of size 5 is

| k | extend to a spread | total |
|---|--------------------|-------|
| 0 | 1 | 1 |
| 1 | 15 | 15 |
| 2 | 60 | 60 |
| 3 | 60 | 80 |
| 4 | 30 | 30 |
| 5 | 6 | 6 |

Thus every partial spread of size ≤ 2 extends, of size 3 exactly the 60 star
triples extend (the 20 triangles do not), and of size 4 all extend. Equivalently
the only maximal partial spreads are the 20 triangles and the 6 spreads.

## Spread count: 6, not 15

The brief suggested verifying "15 spreads". Under the stated definition the
spreads are the six full stars `star(v) = {{v,u} : u ≠ v}`, so

```
spreads_count = 6
```

and 15 is the number of **points** (and of lines), not of spreads. Cross-check
on the dual side: a spread of *lines* is 5 pairwise disjoint lines covering the
15 points, i.e. a 1-factorization of `K6`; brute force over `C(15,5)` line sets
also gives **6**, matching the known count of 1-factorizations of `K6`. Both the
point-side and the line-side spread counts are 6, consistent with the doily
being self-dual; nothing in this model produces 15 spreads.

## Files

* `compute.py` — both methods, maximality, extendability, dual cross-check.
* `result.json` — machine-readable result (written by `compute.py`).

Reproduce with:

```powershell
python research/experiments/gq22-spread-blocking-20261201/independent_counts/compute.py
```
