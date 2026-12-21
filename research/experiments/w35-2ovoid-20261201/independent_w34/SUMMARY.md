# W(3,4) = GQ(4,4): constant-intersection spectrum (m-ovoids)

Date: 2026-12-01
Directory: `research/experiments/w35-2ovoid-20261201/independent_w34/`

## Model

`GF(4) = GF(2)[a]/(a^2+a+1)`, elements encoded as `0, 1, a, a+1 -> 0, 1, 2, 3`,
addition is XOR (characteristic 2, so `-1 = +1`).

* Points: the 85 one-dimensional subspaces of `GF(4)^4`.
* Form: `B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 = x0*y1 + x1*y0 + x2*y3 + x3*y2`
  (alternating and non-degenerate; two hyperbolic blocks).
* Lines: the 85 totally isotropic 2-spaces (5 points each).
* Adjacency: two distinct points are collinear iff `B(x,y) = 0`.

Point indexing is deterministic: iterate all nonzero vectors in
`itertools.product(range(4), repeat=4)` order, normalise each so its first
nonzero coordinate is 1, deduplicate, sort lexicographically.  The full point
list and the 85 lines (as point-index lists) are stored in `result.json`
under `board.point_representatives` and `board.lines`.

## Headline results

| m | found | count (exact) | set size | example size | line-intersection histogram |
|---|-------|---------------|----------|--------------|------------------------------|
| 0 | yes | 1             | 0        | 0            | [85,0,0,0,0,0]               |
| 1 | yes | 120           | 17       | 17           | [0,85,0,0,0,0]               |
| 2 | yes | 28800         | 34       | 34           | [0,0,85,0,0,0]               |
| 3 | yes | 28800         | 51       | 51           | [0,0,0,85,0,0]               |
| 4 | yes | 120           | 68       | 68           | [0,0,0,0,85,0]               |
| 5 | yes | 1             | 85       | 85           | [0,0,0,0,0,85]               |

All six searches completed inside their 120 s caps (largest: m=2 and m=3,
about 11.7 s and 11.9 s), so **all counts are exact, not lower bounds**.
In particular **m = 1, 2, 3, 4 are all non-empty**, matching the
Cossidente–Culbert–Ebert–Marino result for even q.

The size `17m` is forced: summing line intersections gives
`sum_L |S cap L| = 85m = 5|S|`, hence `|S| = 17m`.

## Board verification

* 85 points, 85 lines, 425 incidences.
* Every line has 5 points, every point lies on 5 lines.
* Any two points lie on at most one line; exactly 850 pairs are collinear
  (= 85*20/2).
* Any two lines meet in at most one point (max intersection 1).
* Every line is totally isotropic and is a 5-clique of the collinearity graph.
* `PG(3,4)` has 357 two-spaces in total; exactly 85 of them are totally
  isotropic (the other 272 are not), confirming the line set is exactly the
  set of generators of W(3,4).
* Collinearity graph: `srg(85,20,3,5)` (every point has 20 neighbours, every
  adjacent pair has 3 common neighbours, every non-adjacent pair has 5).

## Exact linear algebra

Let `N` be the 85x85 point-line incidence matrix and `A` the adjacency matrix
of the collinearity graph.

* `rank_Q(N) = 51`, `corank(N) = 34`.
* Exact characteristic-free check: `N N^T = A + 5I`.
* `rank_Q(A - 3I) = 35` (nullity 50), `rank_Q(A + 5I) = 51` (nullity 34),
  `rank_Q(A - 20I) = 84` (nullity 1).
* `(A - 20I)(A - 3I)(A + 5I) = 0` exactly, `A * 1 = 20 * 1`, and the
  collinearity graph is connected.
* Hence the adjacency spectrum is exactly `20^1, 3^50, (-5)^34`
  (the `-5` eigenspace has dimension 34, matching `corank(N)`).
  Numerical (`numpy.linalg.eigvalsh`) agrees.
* Rank cross-checks: exact fraction-free Bareiss elimination, `sympy`
  (for `N` and `A-3I`), and rank modulo `10^9+7` and `998244353` all agree.
  `sympy.Matrix(A+5I).rank()` is pathologically slow (> 180 s), so the exact
  rank 51 of `A+5I` is certified by the chain
  `rank_Q(A+5I) = rank_Q(N N^T) <= rank_Q(N) = 51` together with the
  modular lower bound 51.  The Bareiss routine was itself validated against
  `sympy` on 300 random integer matrices (0 mismatches).

## Search method

DFS with unit propagation on the 85 line-count constraints
`sum_{P in L} x_P = m`:

* Propagation: for a line with `o` chosen and `f` still-free points,
  `o > m` or `o + f < m` is a conflict; `o = m` forces all free points to 0;
  `o + f = m` forces all free points to 1.
* Branching: pick the line minimising `C(f, m - o)`, then try every
  `m - o`-subset of its free points (setting the rest of the line to 0).
* Global bound: `|S| = 17m` (from double counting incidences).
* The branching partitions the solution space, so each set is counted exactly
  once and complete DFS gives the exact number of sets.

Per-m caps were 120 s (30 s for the trivial m=0 and m=5); none was hit.

## Examples (sorted point indices)

```text
m=0: []
m=1: [0, 1, 12, 15, 18, 28, 31, 34, 42, 48, 51, 60, 63, 66, 74, 80, 83]
m=2: [0, 5, 13, 16, 19, 20, 21, 25, 27, 30, 36, 37, 41, 43, 47, 51, 54, 57,
      58, 62, 63, 64, 65, 66, 67, 70, 75, 76, 77, 78, 79, 81, 82, 84]
m=3: [0, 2, 3, 4, 5, 6, 9, 13, 16, 19, 20, 22, 23, 25, 27, 29, 30, 31, 32, 33,
      35, 36, 38, 40, 41, 43, 45, 46, 47, 49, 50, 51, 52, 55, 56, 57, 61, 62,
      63, 64, 65, 66, 67, 68, 69, 70, 73, 75, 76, 79, 81]
m=4: complement of the displayed m=1 example (68 points)
m=5: [0, 1, ..., 84]
```

Every example was re-verified against the stored lines: all 85 line
intersections equal `m`.  `result.json` contains the full sorted lists,
including the m=4 list.

## Complement symmetry (m <-> 5-m)

Complementing a point set maps constant-m sets bijectively to
constant-(5-m) sets.  The computed counts match exactly:

* m=0 and m=5: 1 = 1
* m=1 and m=4: 120 = 120
* m=2 and m=3: 28800 = 28800

The complement of each displayed example was verified to meet every line in
`5-m` points.  As a further check, the DFS search trees for m and 5-m have
identical node counts (242 for m=1/m=4, 73900 for m=2/m=3), as expected from
the chosen/excluded symmetry of the propagation rules.

## Fix-point cross-checks (point transitivity)

For m=1, exactly 24 of the 120 ovoids contain point 0, and `24 * 5 = 120`
(point-transitivity of the collinearity group).  For m=2, exactly 11520 of the
28800 2-ovoids contain point 0, and `85 * 11520 / 34 = 28800`.  Both relations
hold exactly, independently confirming the counts.

## Methodology sanity check on W(3,2)

The same DFS logic was run on W(3,2) = GQ(2,2), modelled as the complement of
the triangular graph T(6): points are the 15 two-subsets of a 6-set, lines are
the 15 partitions of the 6-set into 3 pairs, and ovoids are exactly the six
stars.  The DFS returned the exact expected counts `m=0:1, 1:6, 2:6, 3:1`
(with `6 = 6` complement symmetry), confirming the search/counting logic on a
case with a hand-provable answer (`sanity_doily.py`).

## Runtime

Total compute time: **41.36 s** (well under the 8-minute timebox).

| stage | seconds |
|-------|---------|
| board build + verify | 0.14 |
| exact ranks (Bareiss) | 0.33 |
| modular rank cross-checks | 0.27 |
| sympy rank cross-checks (N, A-3I) | 8.05 |
| structural identities | 0.34 |
| numpy spectrum | 0.003 |
| DFS for m=0..5 | 26.12 |
| fix-point cross-checks | 6.11 |

## Reaction to known theory

For even q, W(3,q) is known to have m-ovoids for every `1 <= m <= q`
(Cossidente, Culbert, Ebert, Marino, 2008).  For q=4 this predicts non-empty
m-ovoids for m = 1, 2, 3, 4, which is confirmed; the computation additionally
gives the exact number of sets in each case.

## Files

* `result.json` — machine-readable results (board, ranks, spectrum, per-m
  counts, examples, histograms, complement symmetry, timings).  Keys include
  `board`, `rank_A`, `corank`, `eigenvalue_minus5_multiplicity`, `per_m`,
  `seconds`.
* `w34lib.py` — board construction, exact rank (Bareiss), modular rank,
  structural verification, DFS.
* `compute.py` — full production pipeline (writes `result.json`).
* `verify_result.py` — independent re-verification from the stored point/line
  data with a separately implemented GF(4) (64/64 checks pass).
* `sanity_doily.py` — W(3,2) methodology sanity check (counts 1, 6, 6, 1).
* `stage_probe.py`, `stage_probe2.py`, `stage_search_test.py` — development
  probes kept for traceability.
