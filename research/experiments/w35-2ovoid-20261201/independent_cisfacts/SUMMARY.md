# Independent constant-intersection spectrum of W(3,5) = GQ(5,5)

Parent experiment: `research/experiments/cis-constant-intersection-20261201/`
This directory: `research/experiments/w35-2ovoid-20261201/independent_cisfacts/`
Date: 2026-12-01

## 0. Scope / rules honoured

* The board, the linear algebra and every search were implemented from scratch in this
  directory. Nothing outside this directory was created, modified or deleted, and no
  `git` command was run.
* The parent's `output/w35_ovoid.json` was only **read**, as a cross-check (never imported
  as code, never trusted as input to the construction).
* Compute of the final pipeline (`stage1_board.py` + `stage2b_validate.py` +
  `stage3_result.py`): about **10 s** total, far below the 8 minute timebox.

## 1. Board

Points = the 156 one-dimensional subspaces of F_5^4, represented by the canonical vector
whose first non-zero coordinate is 1. Form `B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 (mod 5)`.
Lines = the 156 totally isotropic 2-spaces, found by taking every spanning pair `{p,q}` with
`B(p,q)=0`, forming its 6-point span, and checking total isotropy of all 15 pairs.

Verified (all `true` in `result.json`):

| property | value |
|---|---|
| v | 156 |
| b | 156 |
| k (points per line) | 6 |
| r (lines per point) | 6 |
| all 156 lines have exactly 6 points | true |
| every point on exactly 6 lines | true |
| any 2 points on at most one line | true |
| collinear pairs / all pairs | 2340 / 12090 |
| incidences | 936 = 156*6 |

Exact integer identities (computed, not assumed):

* `N N^T = A + 6I` (N = 156x156 point-line incidence matrix, A = collinearity adjacency) — true.
* `A^2 = 30 I + 4 A + 6 (J - I - A)` — true, so the collinearity graph is exactly srg(156,30,4,6),
  which pins the board down as the symplectic graph W(3,5).

## 2. Ranks over Q and spectrum

Spectrum of the collinearity graph: **30 (multiplicity 1), 4 (multiplicity 90), -6 (multiplicity 65)**.
Cross-checks: trace A = 0, trace A^2 = 4680 = 2*2340 edges; the exact srg identity above
forces this spectrum (minimal polynomial divides (x-30)(x-4)(x+6)).

Exact rank over Q by fraction-free Bareiss elimination with full pivoting (the routine was
validated against sympy on 500 random matrices; each rank also re-checked modulo 2^31-1):

| matrix | rank over Q |
|---|---|
| A (collinearity adjacency) | **156** |
| A + 6I | **91** |
| N (incidence) | **91** |

**Reading of the "rank = 91" claim.** `rank(A) = 156`: A is nonsingular because none of its
eigenvalues is 0. The 91 in the task statement is `rank(N) = rank(A + 6I) = v - 65`, where 65
is the multiplicity of the eigenvalue -6 (and `N N^T = A + 6I` holds exactly). This is the same
convention the parent used for W(3,3) (their `cis_ranks.json`: rank 25 = 40 - 15, corank 15 =
multiplicity of -4). So the requested verification holds in the precise form
**rank(N) = rank(A+6I) = 91 = 156 - 65**, while rank(A) itself is 156.

## 3. Double counting

For a set S with `|S n L| = m` on every line L:
`m * 156 = sum_L |S n L| = 6 * |S|`, hence **|S| = 26 m**.
So m = 0,1,2,3,4,5,6 correspond to sizes 0,26,52,78,104,130,156.

## 4. Results per m

| m | exists | size | evidence | nodes / time |
|---|---|---|---|---|
| 0 | yes | 0 | empty set (trivial) | 0 / 0.00 s |
| 1 | **no** | (26 required) | exhaustive DFS with propagation, 0 solutions; independently MILP infeasible | **2506 nodes / 0.12 s** |
| 2 | yes | 52 | MILP feasibility (HiGHS) under 120 s cap; set verified on all 156 lines (`m2_ovoid.json`) | 1 node / 0.02 s |
| 3 | yes | 78 | MILP feasibility (HiGHS) under 180 s cap; set verified on all 156 lines (`m3_ovoid.json`) | 1 node / 0.02 s |
| 4 | yes | 104 | complement of the verified 2-ovoid (complement symmetry), re-verified | derived / 0.00 s |
| 5 | **no** | (130 required) | complement of an m=1 set would be a 1-ovoid; none exists. Independently MILP infeasible | 2506 / 0.00 s |
| 6 | yes | 156 | full point set (trivial) | 0 / 0.00 s |

### m = 1: exhaustive proof

A 26-point set meeting every line exactly once has pairwise non-collinear points. The DFS
branches on the unsatisfied line with the fewest still-available points, and after choosing a
point p forbids all 30 points collinear with p and satisfies the 6 lines through p (exact
cover). This is complete: any hypothetical solution has its unique point on the branch line
still available, so it would be followed. The search explores the complete tree
(**2506 nodes**, 0.12 s, no time-out) and finds **no solution**. Independently, the 0/1 MILP
`N x = 1`, `x in {0,1}^156` is certified infeasible by HiGHS (status 2).

### Validation of the m=1 search machinery (`validation.json`)

Because a negative result is only as good as its code, the same search was run where the
answer is known independently:

* **W(3,2)** (doily, v=b=15): brute force over all C(15,5)=3003 five-point subsets finds
  **6 ovoids**; the DFS finds exactly those same 6 sets (28 nodes), and its board builder
  reproduces v=b=15, k=r=3, pairs at most one line.
* **W(3,3)** (v=b=40): the DFS finds **0** ovoids of size 10 (65 nodes, exhaustive) and the
  MILP is infeasible — matching the parent's W(3,3) count of 0 for m=1. The MILP also finds a
  valid 20-point 2-ovoid, matching the parent's 432-solution m=2 family for W(3,3).

### m = 2 and m = 3: explicit sets

Both were produced by the 0/1 MILP feasibility problem `N x = m * 1`, `x in {0,1}^156`
(156 line equalities) solved with scipy's HiGHS interface under the requested time caps
(120 s for m=2, 180 s for m=3); both were solved at the root node and the returned 0/1 vectors
were **re-verified point by point**: every one of the 156 lines contains exactly 2 (resp. 3)
points, and the sizes are exactly 52 and 78. Point lists (index = position in the
lexicographically ordered list of normalized 4-tuples, the order used by `board.py`) are in
`m2_ovoid.json` and `m3_ovoid.json`.

Honest methodological note: the same DPLL/unit-propagation search used for m=1 was validated
on small boards, but on W(3,5) with m=2,3 the early propagation is weak (no line becomes tight)
and it did not terminate quickly; swap-based simulated annealing also failed to reach zero cost
within 40 s. The task permits MILP for m=3 and "e.g. DFS" for m=2, so MILP was used as the
finder for existence. Existence is therefore established by the fully verified explicit sets,
not by a DFS.

### m = 4 and m = 5: complement symmetry

A line has `k = 6` points, so for any set S, `|S^c n L| = 6 - |S n L|`. Hence the complement
of a constant-intersection-m set is a constant-intersection-(6-m) set:

* **m = 4** exists: the complement of the verified 52-point 2-ovoid is a 104-point set with
  exactly 4 points on every line (verified directly).
* **m = 5** does not exist: its complement would be a 1-ovoid, and the exhaustive m=1 search
  proves none exists. Independently the m=5 MILP is infeasible.

### Cross-check against the parent's stored ovoid

Reading the parent's 52 indices in the lexicographic point order used here, their set is a
**genuine 2-ovoid** (all 156 lines contain exactly 2 points) — this confirms their
`w35_ovoid.json` (whose histogram `{2: 156}` is therefore accurate). Our independently found
2-ovoid is a *different* set: symmetric difference 60 (they share 22 points), so the
construction here is not a copy.

## 5. Verdict

**CIS(W(3,5)) = {0, 2, 3, 4, 6}; m = 1 and m = 5 are impossible.**
The claimed answer is confirmed.

## 6. Files

| file | content |
|---|---|
| `board.py` | W(3,5) construction, structural checks, adjacency/incidence |
| `gq_generic.py` | generic W(3,q) builder used for validation on q=2,3 |
| `stage1_board.py` | board checks, exact ranks over Q, spectrum → `stage1.json` |
| `stage2_search.py` | exhaustive m=1 DFS, CP/unit-propagation search, simulated annealing, parent-file check |
| `milp_search.py` | HiGHS MILP feasibility finder for m-ovoids |
| `stage2b_validate.py` | validation on W(3,2)/W(3,3) → `validation.json` |
| `stage3_result.py` | full pipeline → `result.json`, `m2_ovoid.json`, `m3_ovoid.json` |
| `stage1.json`, `validation.json`, `result.json` | machine-readable outputs |
| `m2_ovoid.json`, `m3_ovoid.json` | the explicit 52- and 78-point sets |

Environment: Python 3.12.13, numpy 2.5.1, scipy 1.18.0 (HiGHS).

Reproduce:

```
python stage1_board.py
python stage2b_validate.py
python stage3_result.py
```
