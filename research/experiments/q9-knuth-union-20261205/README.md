# q9-knuth-union-20261205

Four pairwise disjoint spreads of `W(3,9)`, and the consequence for `Q(4,9)`.
The knowledge is K1685; this directory is the primary source.

## Result

`W(3,9)` has 820 points and 820 totally isotropic lines, 10 points per line and
10 lines per point. A spread is 82 pairwise disjoint lines covering all points.
By the Klein correspondence a spread of `W(3,q)` is an ovoid of `Q(4,q)`, and an
m-cover (each point on exactly m chosen lines) is an m-ovoid of `Q(4,q)`.

Four pairwise disjoint spreads were built by a MILP chain. Because disjoint
spreads are point-disjoint, their union is an m-cover, so:

```
m = 1,2,3,4        union of m of the spreads
m = 9,8,7,6        complement in the full set of 820 lines
m = 5              NOT obtained: needs 5 disjoint spreads (a pentac)
m = 0,10           trivial
```

Every claim above was re-verified from the point coordinates by
`verify_union.py`, which imports none of the files in this directory.

## The chain

```
stage 1: limit    (150.1 s, nodes  73, weight 82, feasible)
stage 2: limit    (151.0 s, nodes 101, weight 82, feasible)
stage 3: limit    (150.1 s, nodes   2, weight 82, feasible)
stage 4: optimal  (114.3 s, nodes  47, weight 82)
stage 5: infeasible (59.2 s)
```

Weight 82 = `q^2+1`, so each stage produced a genuine spread. Stage 5 says no
spread is disjoint from all four of these particular spreads; that does not
exclude a 5-clique elsewhere, and a greedy chain is expected to get stuck.

## verify_union.py

Independent of this directory's modules. It uses the pickle only to decode point
coordinates (GF(9) elements packed as `a + 3b`) and line memberships, then
recomputes:

- `GF(9) = F_3[x]/(x^2+1)` from scratch, self-tested on associativity,
  commutativity, distributivity, units, inverses, and `x^2 = -1`;
- the lane's matrix `A` is alternating and non-degenerate (own 4x4 determinant),
  so their model really is `W(3,9)`;
- all 820 lines are 10-point, totally isotropic, and equal the projective span of
  any two of their points;
- each spread partitions the 820 points with no overlap;
- the four spreads are pairwise disjoint as line sets;
- each union is a `j`-cover with degree histogram `{j: 820}` and each complement
  is a `(10-j)`-cover.

The spread/disjointness/cover checks do not depend on the form at all; only the
totality claim does.

## What this does not establish

- `m = 5` for `Q(4,9)` is not constructed here. Its existence rests on the
  literature statement quoted by K1663 section 7 (five disjoint Knuth ovoids).
- Stage 5's `infeasible` was not reproduced by `verify_union.py`.
- Nothing is claimed about the **point** side of `W(3,9)`.

## Re-running

Plain `python` is needed; the locked `uv` environment has no numpy.

```sh
python research/experiments/q9-knuth-union-20261205/verify_union.py
python research/experiments/q9-knuth-union-20261205/milp_spreads.py    # ~10 min
```
