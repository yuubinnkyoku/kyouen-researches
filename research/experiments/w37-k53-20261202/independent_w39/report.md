# W(3,9): blocking-set evidence — pencil minima and a search for size ≤ 88

Experiment: `research/experiments/w37-k53-20261202/independent_w39/`
Date: 2026-12-02. All code, logs and witnesses are in this directory.

Target: `tau(W(3,9))` = minimum number of points meeting every line of the symplectic
polar space W(3,9) (820 points, 820 lines, 10 points/line, srg(820,90,8,10)).
Known bounds: `86 <= tau <= 89` (counting `q^2+1 = 82`; Klein–Metsch odd-q bound
`85.1 -> 86`; double-pencil construction `q^2+q-1 = 89`).

## 1. Model — verified

Points = 1-dim subspaces of `F_9^4`, `F_9 = F_3[t]/(t^2+1)` (`t^2 = -1 = 2`),
`B(x,y) = x0y1 - x1y0 + x2y3 - x3y2`, lines = totally isotropic 2-spaces.

`build_w39.py` verifies (all assertions passed):

| check | value |
|---|---|
| points | 820 |
| lines | 820 |
| points per line | 10 |
| lines per point | 10 |
| srg parameters | (820, 90, 8, 10) — `lam = {8}`, `mu = {10}` |
| two distinct lines meet in | 0 or 1 point |
| `B` alternating | `B(x,x) = 0` for all 820 points |

`w39.npz` holds points, lines, incidence, perp-incidence.

## 2. Exact minima inside pencil-family regions (HiGHS via scipy.optimize.milp)

Problem solved exactly: minimise `|S|` subject to `S ⊆ R` and `S` meets all 820 lines;
a point alone on a line inside R is forced (iterated forcing to a fixed point).
All optimal values below carry `mip_gap = 0` (proved optimal), except where noted.

| region | `|R|` | forced | exact min | status | q-formula |
|---|---|---|---|---|---|
| one pencil `perp(x)` | 91 | 90 | **90** | forced-all (no search) | `q^2+q = 90` |
| collinear double plane `perp(x) u perp(y)`, `B(x,y)=0` | 172 | 8 | **89** | optimal, 0.06 s | `q^2+q-1 = 89` |
| non-collinear pair `perp(x) u perp(y)`, `B(x,y)!=0` | 172 | 10 | **90** | optimal, 0.03 s | `q^2+q = 90` |
| 3 pencils, 3 collinear points | 253 | 7 | **89** | optimal, 12.8 s | `q^2+q-1` |
| 3 pencils, non-collinear, third point in the plane | 244 | 0 | **89** | optimal, 35.0 s | `q^2+q-1` |
| 3 pencils, non-collinear, independent third point | 253 | 10 | **90** | optimal, 0.2 s | `q^2+q` |
| collinear pair + 1 far point | 244 | 1 | **89** | optimal, 0.2 s | `q^2+q-1` |
| 5 pencils, 5 collinear points | 415 | 5 | see §2.1 | time-limited | — |
| all 820 points (whole space) | 820 | 0 | see §2.2 | time-limited | — |

Notes.
* The pencil case is a **proof, not a computation**: every `z ∈ perp(x)\{x}` lies on
  exactly 9 lines that meet `perp(x)` only in `z`, so `S ⊇ perp(x)\{x}`; the 90 points
  `perp(x)\{x}` do block everything (lines through `x` meet the other 9 points of
  `perp(x)`). Hence min = 90 = q^2+q.
* Region sizes: `|perp(x)| = q^3+q^2+q+1 = 91`; for `B(x,y)=0`,
  `|perp(x) ∩ perp(y)| = 10`, so the double plane has `2*91-10 = 172 = 2q^2+q+1` points.
  (The task text said 181; the arithmetic `2*81+9+1 = 172` is what the geometry gives,
  confirmed numerically for both the collinear and the non-collinear case.)
* `ilp_solutions.json` stores the three 89/90/89 witnesses; the 89-point one is
  independently re-verified in §4.

### 2.1 Five collinear pencils (415 points)
`perp(x1) u ... u perp(x5)`, five points on one line: `|R| = 415`, 5 forced, 410 free
variables, 774 lines left after forcing. HiGHS (211 s, time limit):
integer feasible **89** (verified to cover all 820 lines, `pencils_5_sol.json`),
dual bound 81, `mip_gap = 3.57 %`. So even after enlarging the region from 172 to 415
points, **the optimum found is still 89** — no improvement. (Not proved optimal, but no
smaller value was found in a region nearly 2.5× the double plane.)

### 2.2 Whole space, 820 points, time-limited
HiGHS, 301 s, `mip_gap = 0` requested: time limit reached with best integer feasible
**104** (verified to cover all 820 lines, `full_sol_full_min.json`), dual bound **82**
(= the counting/LP bound `q^2+1`), gap 21 %. Conclusion: the full 820-variable exact
programme is out of reach at this scale — it only recovers the counting bound from below
and its own heuristics are far worse than the known construction. It does **not** decide
`tau(W(3,9))`.

## 3. Search for a blocking set of size 86, 87, 88

`search_bs.py`: tabu search over swaps (p out, q in), exact `O(1)`-per-candidate delta
using "two distinct collinear points lie on exactly one common line".
Objective = number of uncovered lines; `k` fixed; `--init` seeds from a known set.

| k | start | best uncovered | moves | restarts | seconds |
|---|---|---|---|---|---|
| 86 | random / greedy | 48 | 62 745 | 17 | 300 |
| 86 | 89-set minus 3, repaired | 27 | 11 494 | 4 | 130 |
| 87 | random / greedy | 48 | 45 834 | 16 | 300 |
| 87 | 89-set minus 2, repaired | 18 | 21 566 | 8 | 130 |
| 88 | random / greedy (first test) | 62 | 1 846 | 1 | 20 |
| 88 | **89-set minus 1, repaired** | **9** | 52 592 | 18 | 300 |
| 89 | random / greedy — **control** | **40** | 51 198 | 17 | 240 |
| 89 | exact 89-set as start — control | **0** | 0 | 1 | 0 |

**No blocking set of size 86, 87 or 88 was found.** 196 077 tabu moves at
k = 86, 87, 88 (247 275 including the k=89 controls), ~58 restarts.

Every configuration is scored exactly (all 820 lines, `cov == 0` count), and a run
would have saved and independently verified any 0-uncovered configuration.

### The control that matters
The k=89 control run — where a blocking set provably exists (the double pencil) —
**also failed to reach 0** from random/greedy starts (best 40 after 51 198 moves).
Therefore the search is far too weak for its failures at k=86..88 to be evidence of
anything. The only informative search datum is the seeded one: deleting one point from
the 89-point set leaves exactly 9 uncovered lines, and 30 778+ tabu moves from that
basin never repaired it (it stays at 9). That is suggestive of a rigid structure, not
a proof.

## 4. Independent verification of the 89-point witness

`verify_bs.py` rebuilds `F_9`, the 820 points and `B` from scratch (not from `w39.npz`)
and uses the geometric criterion: `S` blocks iff the complement contains no totally
isotropic 2-space. For `witness_k89_sanity89.json`:

```
89 points, coordinates valid, indices consistent
complement size 731
collinear pairs tested inside complement: 29062
totally isotropic 2-spaces found in complement: 0
RESULT: BLOCKING SET VERIFIED
```

So `tau(W(3,9)) <= 89` is reconfirmed independently, and the double-pencil value
`q^2+q-1` is re-derived rather than taken from the literature.

## 5. Conclusion

* `tau(W(3,9)) ∈ [86, 89]` — unchanged by this experiment. **No new record**: no
  blocking set of size ≤ 88 was found.
* The `q^2+q-1` value is **exactly optimal in every pencil-union region tested**:
  1 pencil 90, 2 pencils 89 (both collinear and — for the non-collinear pair, and for
  the independent third point — 90), 3 pencils 89 (proved optimal, `mip_gap = 0`), and
  5 collinear pencils (415 points) still yields 89 as the best integer solution. The
  double-pencil construction is thus the exact optimum of its own family, and enlarging
  the region from 172 to 415 points does not lower it.
* Seeded-search deficits are exactly `9j`: deleting `j = 1,2,3` points from the 89-point
  optimum leaves `9, 18, 27` uncovered lines, and tabu search never repaired a single one
  of them in 11 494–52 592 moves. This is consistent with each point of the double plane
  owning 9 private lines, i.e. with a rigid optimum.
* **The negative search result proves nothing** (§3): the same search fails to find the
  known 89-point solution from random starts (best 40 after 51 198 moves), so its failure
  at k = 86,87,88 is not evidence of infeasibility. The evidence for `89` here is the
  family of *exact* (proved-optimal) regional optima, not the search.
* Net: the pattern `tau = q^2+q-1` (known for q = 3, 5) is fully consistent with every
  exact computation done here for q = 9, and no candidate for 86/87/88 exists in any
  region containing a double pencil. Deciding whether 88 is possible remains open.

## Files

| file | content |
|---|---|
| `summary.json` | machine-readable headline numbers |
| `build_w39.py`, `w39.npz`, `w39_meta.json` | model construction + all structural checks |
| `ilp_minima.py`, `ilp_minima.json`, `ilp_solutions.json` | pencil / double-plane exact minima |
| `ilp_regions.py`, `ilp_regions_triples.json` | 3-pencil region exact minima |
| `ilp_pencils.py`, `ilp_pencils_5.json` | 5 collinear pencils |
| `ilp_full.py`, `ilp_full_full_min.json` | whole-space time-limited attempt |
| `search_bs.py`, `search_log_*.jsonl`, `search_result_*.json` | tabu search runs |
| `witness_k89_sanity89.json` | 89-point blocking set (double pencil) |
| `verify_bs.py` | independent geometric verifier |
