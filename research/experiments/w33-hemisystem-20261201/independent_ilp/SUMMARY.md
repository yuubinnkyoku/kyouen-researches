# W(3,3) = GQ(3,3): exact maximum of |S| with |S ∩ L| ≤ 2, and all maximum sets

Experiment directory: `research/experiments/w33-hemisystem-20261201/independent_ilp/`
(independent re-computation; no git command was run and no pre-existing file was modified).

## Result

| quantity | value |
|---|---|
| `K` = max \|S\| with \|S ∩ L\| ≤ 2 for every line L | **20** |
| `count_maximum` = number of sets attaining K | **432** |
| `linear_algebra_dimension` = dim of the affine solution space of `A x = 2·1` over Q | **15** |
| rank of the 40×40 incidence matrix A over Q | 25 (augmented system consistent) |
| confidence | three independent complete enumerations agree on 432 |

Explicit maximum set (point indices `0..39`, see the board below):

```
S0 = [0, 1, 2, 3, 5, 7, 8, 9, 15, 16, 17, 20, 24, 26, 27, 28, 33, 34, 36, 39]
```

Every one of the 40 lines contains exactly 2 points of `S0` (verified exactly).
The full list of all 432 maximum sets, as sorted point-index lists, is in
[`result.json`](result.json) under `maximum_sets`.

## 1. Board: W(3,3) = GQ(3,3)

Points are the 40 one-dimensional subspaces of `F_3^4`, normalised so the first
nonzero coordinate is 1, sorted lexicographically; lines are the 40 totally
isotropic 2-spaces for

```
B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2  (mod 3).
```

Build: all 130 two-spaces of `F_3^4` were enumerated from pairs of points
(each two-space occurs for exactly 6 point pairs, the Gaussian binomial
`[4 choose 2]_3 = 130`); the 40 with `B(u,v) = 0` on a basis are the lines.

Verified exactly (all assertions in `hemisystem_ilp.py`):

- 40 points, 40 lines;
- 4 points on every line, 4 lines through every point;
- any two points lie on at most one line (240 collinear pairs, multiplicity 1);
- `B(p,q) = 0` ⇔ p and q are collinear (0 mismatches over all 780 pairs).

## 2. Counting bound

Each point lies on 4 lines, so

```
4|S| = Σ_L |S ∩ L| ≤ 2·40 = 80   ⇒   |S| ≤ 20.
```

Hence `K ≤ 20`. If `|S| = 20`, then `Σ_L |S ∩ L| = 80` with all 40 terms ≤ 2, so
**every line must contain exactly 2 points of S**. Such a set is a *hemisystem*
(2-ovoid, `m = (q+1)/2 = 2` for `q = 3`) of W(3,3).

## 3(a). Exact rational linear algebra

`A` is the 40×40 line×point incidence matrix. Because every point is on 4 lines,
`A·1 = 4·1`, so `x = (1/2,…,1/2)` is a rational solution of `A x = 2·1`; the
system is consistent.

Exact `Fraction`-based Gaussian elimination on the augmented 40×41 system
`[A | 2·1]`:

- `rank(A) = 25`, `rank([A|2·1]) = 25` → consistent;
- affine solution space `x = (1/2)·1 + ker(A)`, **dimension 40 − 25 = 15** over Q;
- RREF parametrisation has 15 free coordinates and integer coefficients
  (common denominator `den = 1`).

Complete enumeration of the 0/1 points of this affine space: run through all
`2^15 = 32768` free assignments and keep those whose 25 pivot coordinates are
0 or 1. This finds exactly **432** solutions; each was checked to satisfy
`A x = 2·1` and `|x| = 20`.

## 3(b). Independent ILP (HiGHS via `scipy.optimize.milp`)

`highspy` and `pulp` are not installed; `scipy 1.18.0` (HiGHS) is available.

- `max Σ x_p` s.t. `A x ≤ 2`, `x ∈ {0,1}^40`: **K = 20** (0.03 s).
- equality system `A x = 2·1`: feasible; its solution is one of the 432.
- iterative no-good-cut enumeration (`Σ_{p∈S} x_p ≤ 19` after each find, with
  `A x ≤ 2`): **432** maximum sets, exactly equal to the rational-algebra list
  (complete, 84 s).

## 3(c). Third, solver-free DFS cross-check

`verify_dfs.py` enumerates all 0/1 solutions of `A x = 2·1` by depth-first
search with incremental line-count propagation (prune when a line would exceed
2 or can no longer reach 2): **432 solutions, 32039 nodes, 0.3 s**; the set of
solutions is identical to `result.json`.

## 4. Structure (brute-force-free sanity and interpretation)

- Every maximum set meets each line in exactly 2 points; by the counting bound
  this is forced, and the complement of a maximum set is again a maximum set.
- The collinearity graph induced on a maximum set is 4-regular with 40 edges,
  triangle-free, and **not bipartite** (so it does not split into two 10-point
  ovoids).
- Exhaustive DFS also gives `α(W(3,3)) = 7` (maximum partial ovoid): W(3,3) has
  no ovoid, so the "two disjoint ovoids" shortcut is unavailable and the
  existence proof is the explicit exhibited set.
- `Sp(4,3)` acts on the 40 points through `PSp(4,3)` (order 25920, checked by
  closure from random symplectic generators). The 432 maximum sets form a
  **single orbit**, so the stabiliser has order `25920/432 = 60`.
- The counting identity also gives the linear-algebra cross-check
  `A Aᵀ = 4I + Adj`, whose spectrum is `16^1, 6^24, 0^15`, confirming rank 25.

## 5. Brute-force-free existence argument (exhibit one)

The 0/1 system is feasible: the set

```
indices: 0 1 2 3 5 7 8 9 15 16 17 20 24 26 27 28 33 34 36 39
vectors: (0,0,0,1) (0,0,1,0) (0,0,1,1) (0,0,1,2) (0,1,0,1) (0,1,1,0)
         (0,1,1,1) (0,1,1,2) (1,0,0,2) (1,0,1,0) (1,0,1,1) (1,0,2,1)
         (1,1,0,2) (1,1,1,1) (1,1,1,2) (1,1,2,0) (1,2,0,2) (1,2,1,0)
         (1,2,1,2) (1,2,2,2)
```

has exactly 20 points and meets each of the 40 lines in exactly 2 points
(direct exact check, no search involved). Therefore `K = 20`, and together with
the counting bound `K ≤ 20` this pins the value. The remaining 431 sets were
then obtained by complete enumeration.

## Files

| file | purpose |
|---|---|
| `hemisystem_ilp.py` | main exact computation (board, rational RREF, 0/1 enumeration, ILP, orbits) → `result.json` |
| `verify_dfs.py` | third complete enumeration by DFS + maximum partial-ovoid check |
| `explore_structure.py` | induced-graph bipartiteness, ovoid ILP |
| `probe_example.py`, `probe_f9.py`, `probe_f9b.py`, `dbg.py` | exploratory probes (coordinates, Desarguesian spread, debugging) |
| `patch_result.py` | adds `cross_checks` metadata to `result.json` |
| `result.json` | machine-readable result (all required keys + cross-checks) |
| `SUMMARY.md` | this report |

`result.json` keys: `board`, `counting_bound`, `K`, `count_maximum`,
`linear_algebra_dimension`, `method`, `maximum_sets`, `seconds`, plus
`linear_algebra`, `ilp`, `structure`, `symmetry`, `cross_checks`.

## Reproduction

```powershell
cd research/experiments/w33-hemisystem-20261201/independent_ilp
python hemisystem_ilp.py     # ~85 s (most of it the 432-step ILP enumeration)
python verify_dfs.py         # <1 s, reproduces 432 and alpha=7
```

Note: HiGHS prints a few `HighsMipSolverData::transformNewIntegerFeasibleSolution`
lines to stderr; they are harmless solver chatter. No git command was used.
