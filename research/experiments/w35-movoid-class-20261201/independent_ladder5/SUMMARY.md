# W(3,5) = GQ(5,5): the K(s) ladder — s = 1 and s = 5 (partial / honest status)

`K(s) = max{|S| : |S ∩ L| <= s for every line L}`, board = 156 points, 156 lines,
6 points per line, 6 lines per point = `GQ(5,5)`.

Counting ceiling: `(q+1)|S| = Σ_L |S∩L| <= s(q+1)(q²+1)` gives `K(s) <= s(q²+1) = 26s`,
with equality **iff every line carries exactly `s` points**. So the ceiling is attained
exactly when an `s`-ovoid exists:

| s | ceiling 26s | K(s) | attained | count | evidence |
|---:|---:|---:|---|---:|---|
| 0 | 0 | **0** | ✓ | 1 | empty set; a single point already meets 6 lines |
| 1 | 26 | **18 … 25** | ✗ | — | **open**: verified 18-point partial ovoid; Hoffman bound 26, and 26 = ovoid, so ≤ 25 |
| 2 | 52 | **52** | ✓ | 4,950,000 | 2-ovoids (K1473 / K1476 complete census) |
| 3 | 78 | **78** | ✓ | 605,800,000 | 3-ovoids / hemisystem (K1470, K1476) |
| 4 | 104 | **104** | ✓ | 605,800,000 | 4-ovoids = complements of the 3-ovoids |
| 5 | 130 | **127 … 129** | ✗ | — | **open**: `K(5) = 156 - tau`, `27 <= tau <= 29` |
| 6 | 156 | **156** | ✓ | 1 | all points |

Exact answers produced here: **s = 0, 2, 3, 4, 6** (all the ceiling cases) and the
**negative** answers s = 1, 5 (neither ceiling is attained — both would need a 26-point
ovoid, and `W(3,5)` has none). The two exact *values* K(1) and K(5) are **not closed**;
the brackets below are what this run certified.

## Board (verified from scratch)

`points = 1-dim subspaces of F_5^4`, `lines = totally isotropic 2-spaces` for
`B(x,y) = x0y1 - x1y0 + x2y3 - x3y2`. Checks that passed, all in exact integer arithmetic:

* 156 points, 156 lines, exactly 6 points on every line, exactly 6 lines through every point;
* collinearity graph is `srg(156,30,4,6)`: 2340 adjacent pairs with 4 common neighbours,
  9750 non-adjacent pairs with 6 common neighbours;
* `B(p,q) = 0  <=>  p, q collinear`, 0 mismatches over all 24,180 ordered pairs.

Eigenvalues of the collinearity graph are `30, 4, -6`, so the Hoffman ratio bound for a set
of pairwise non-collinear points is `156·6/(30+6) = 26` — exactly the ceiling.

## s = 1 (partial ovoid = clique of the non-collinearity graph)

* **Upper bound 25.** Hoffman gives 26; equality forces every line to carry exactly one
  point, i.e. a 26-point ovoid. `W(3,5)` has none (m = 1 count is 0, K1476; classical
  Thas result for odd `q`). Hence `K(1) <= 25`.
* **Lower bound 18.** Explicit witness (indices into the sorted point list), re-verified:
  every one of the 156 lines carries **≤ 1** point, and exactly `6·18 = 108` lines carry one.

  ```
  0 1 3 12 17 23 40 43 53 67 74 89 99 102 114 130 139 155
  ```
* **What failed.** Exact branch and bound (Tomita-style MCS with greedy-colouring bound,
  3-word bitsets, canonical decreasing-order enumeration) on the 156-vertex
  non-collinearity graph did not terminate: phase 1 alone ran > 4 min. Diagnosis: the
  colouring bound on the dense graph (degree 125) and the geometric bound
  `|T| <= #lines meeting the candidate set / 6` both sit at 26 while the answer is ≈ 18,
  so the bound gap kills the pruning. 300 free local-search iterations (min-degree greedy,
  plus 2-swap refinement) plateaued at 18, so 18 is a strong candidate for the true value,
  but it is not proved here.
* **Count**: not determined (enumerating maximum cliques needs the maximum first).

## s = 5 (K(5) = 156 - tau, blocking number)

A set `S` has `|S ∩ L| <= 5` on every line iff its complement meets every line, so
`K(5) = 156 - tau` where `tau` is the minimum blocking set size.

* **tau >= 27.** `6·|C| = Σ_L |C∩L| >= 156` gives `tau >= 26`; `tau = 26` forces exactly one
  point of `C` on every line = a 26-point ovoid, which does not exist (K1476).
* **tau <= 29.** Explicit 29-point blocking set, re-verified: all 156 lines are met.
  Line-intersection histogram `{1: 145, 2: 5, 3: 5, 4: 1}`, total incidences
  `145 + 10 + 15 + 4 = 174 = 6·29` (surplus over 156 is therefore 18, i.e. 18 collinear pairs).
* So `K(5) ∈ {127, 128, 129}`, i.e. `tau ∈ {27, 28, 29}`.
* **Refined 27-structure obstruction (proof, not used for the answer).** For `|C| = 27` the
  surplus is `6·27 - 156 = 6`, so `Σ_L (|C∩L| - 1) = 6` and the number of collinear pairs of
  `C` is `Σ_L C(|C∩L|,2) >= 6`, with equality iff no three points of `C` are collinear and
  exactly 6 lines carry 2 points. Deleting one endpoint of each of those 6 pairs leaves a
  partial ovoid of size `>= 21`. So a 27-point blocking set would imply `K(1) >= 21`;
  since every construction here stalls at 18, `tau = 27` is the least likely of the three.
  (This is a consistency remark, not a proof that `tau >= 28`.)
* **What failed.** The exhaustive hitting-set search (prune `uncovered > 6·budget`, branch on
  the uncovered line with the fewest allowed points, partitioned branching on the first
  included point of that line, point-transitivity reduction `p ∈ C`) did not finish budget 27
  within the timebox. Local search over 27-, 28-, 29-subsets minimising uncovered lines
  bottomed out at `9`, `5`, `0` uncovered lines respectively — so 29 is reachable by local
  search, 27 and 28 are not (not a proof of infeasibility).
* **Count**: not determined.

## "Strictly between best m-ovoid value and the ceiling?"

Yes, necessarily, for `s = 1` and `s = 5` — but only as an interval statement.
The best m-ovoid based value is the ceiling itself for `s ∈ {0,2,3,4,6}`, so those have
nothing in between. For `s = 1` the ceiling 26 is unattainable, so `K(1) <= 25 < 26`; for
`s = 5` the ceiling 130 is unattainable, so `K(5) <= 129 < 130`. Both are strictly below the
ceiling, and the question "is `K(s)` also strictly below the best *partial* ovoid / partial
spread value" cannot be answered without the exact values.

## Files

* `scripts/build_board.py` — builds `W(3,5)`, writes `scripts/board.txt`, verifies
  GQ(5,5) + `srg(156,30,4,6)` + the polarity/collinearity equivalence.
* `scripts/ladder5.c` — exact max-clique (two-phase Tomita/MCS with counting layer) and
  exact minimum-hitting-set (iterative deepening, partitioned branching). Ran but did not
  terminate for the two open values.
* `scripts/mpo_ls.c`, `scripts/mpo_greedy.py` — randomised search for large partial ovoids
  (both plateau at 18).
* `scripts/blocking_ls.py` — local search for small blocking sets (29 found; 27, 28 not).
* `scripts/make_result.py` — re-verifies every witness from scratch and writes `result.json`.

## Status

`computed` for s = 0,2,3,4,6 and for the non-attainment of s = 1,5;
`open (bounded)` for the exact values `K(1) ∈ [18,25]`, `K(5) ∈ [127,129]` and for both
counts. The timebox (9 min) was exceeded without closing them; the solvers are exact and
resumable, what is missing is a stronger bound (an LP/ILP bound or a spectral bound on the
induced subgraphs), not correctness.
