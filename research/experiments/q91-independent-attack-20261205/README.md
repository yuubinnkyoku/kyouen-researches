# Q9.1: an independent computational attack on the 3-ovoid of W(3,7)

**Question.** `W(3,7)` is the symplectic generalised quadrangle of order (7,7): 400 points,
400 lines, 8 points per line, 8 lines per point. A **3-ovoid** is a set `S` of 150 points
meeting every line in exactly 3 points. Does one exist? (BLP Q9.1, open.)

**Total cost of the experiment: 15 120 core-seconds = 4.2 CPU-hours** (per-run breakdown in
`RUNS.md`, machine-readable in `results.json`).

**結論（先に）**: この実験は Q9.1 を決着しない。決定的なのは、**(i) 45 個の相異なる巡回部分群の
それぞれについて「その群で不変な 3-ovoid は存在しない」ことを網羅的に示した**（44 個は完走、
1 個は打ち切り）、**(ii) 完全探索のコストを実測して外挿した**（≥ 3.8×10^16 ノード ≈ 10^5 コア年、16 コアで
6 500 年）。一方、既知の 2-ovoid / 4-ovoid は Singer 周期からの構成で発見・独立検証済み。
「見つからなかった」ことは存在しないことの証拠にはならない（理由は §6）。

---

## 1. What was built (all from scratch, no borrowed code)

| file | role |
|---|---|
| `w37.py` | GF(7), `B(x,y)=x0y2−x2y0+x1y3−x3y1`, points = 1-dim subspaces, lines = isotropic 2-spaces; asserts 400/400/8/8 and "two points on at most one line". Writes `data/w3_{3,5,7}.json` / `.inc`. |
| `verify_solution.py` | **Independent** verifier. Reads *only* point coordinates + a candidate point list; rebuilds every 2-dim subspace from the 79 800 point pairs, keeps the isotropic ones (must be exactly 400), rebuilds the incidence, and asserts the histogram `{m: 400}`. Shares no code with `w37.py`. |
| `pyref.py` | Reference enumerator with a **different search tree** (branch on lowest-indexed point, full-rescan propagation, plain Python). |
| `search.c` | Reference exact engine: variables = points, constraints = "exactly M per line", propagation (line full ⇒ rest out; line needs all its free points ⇒ force in), branch on the line with the fewest completions `C(#free, M−#in)`, children = all `(M−#in)`-subsets (a partition of the models, so exhaustive with no duplicates). |
| `search_fast.c` | Same tree, bitmask propagation + unsatisfied-line list. **Reproduces the node counts of `search.c` exactly** on every calibration instance (§3), which is the cross-check. |
| `ls.c` | Local search (size-preserving swaps, min-conflicts with full best-partner scan, greedy start, noise). |
| `orbsearch.c` | Exhaustive 0/1 solver for `Σ_{chosen orbits} |O ∩ L| = M` — i.e. m-ovoids invariant under a cyclic group, with forced-move pruning; reports node counts. |
| `invariance.py` | Random elements of `Sp(4,7)` by transvection words, their orders and orbit partitions, and the per-subgroup exhaustive search. |
| `singer.py` | Deterministic order-50 Singer element; writes the verified 2-/4-ovoid objects. |
| `structure_probe.py` | The structural facts in §5. |
| `fan_sample.py` | The cost model in §5. |
| `collect_results.py`, `verify_all.py` | `results.json` assembly; re-verification of every claimed object. |

Reproduce everything:

```sh
python w37.py                       # geometry
python singer.py                    # 2- and 4-ovoids from the Singer cycle
python invariance.py --search --ms 1,2,3,4,5,6,7 --samples 4000 --types 45
bash run_calibration.sh             # §3
bash run_attack.sh                  # §5 (cost model ladder)
bash run_portfolio.sh               # §4.3 (16 DFS runs + 16 local-search runs)
python rank_probe.py                # §3 note on the linear relaxations
python verify_all.py                # independent re-verification of every object
python collect_results.py           # results.json
```

## 2. Geometry

`q=7`: 400 points, 400 lines, 8 points/line, 8 lines/point, any two points on at most one
line — all asserted during construction (`w37.py`, 1.4 s including the pair checks), and
re-derived from the coordinates alone by `verify_solution.py` for every object claimed here.

## 3. Calibration: known cases (this is what makes the negative results meaningful)

| instance | result | nodes | wall | complete? |
|---|---|---|---|---|
| W(3,3), m=0/1/2/3/4 | 1 / **0** / 432 / **0** / 1 | 1 / 17 / 805 / 17 / 2 | ms | yes |
| W(3,3) via `pyref.py` (different tree) | 1 / **0** / — / **0** / 1 | 1 / 59 / — / 59 / 1 | ms | yes |
| W(3,5), m=0/1/5/6 | 1 / **0** / **0** / 1 | 1 / 517 / 517 / 2 | ms | yes |
| W(3,5), m=2 | found | 13 385 | 0.18 s | — (`--first`) |
| W(3,5), m=3 | **found, 78 points** | 8 055 | 0.12 s | — (`--first`) |
| W(3,5), m=4 | **found, 52 points** | 1 830 | 0.02 s | — (`--first`) |
| W(3,7), m=1 | **0 — Thas's theorem, machine-checked** | 29 610 | 0.84 s | yes |
| W(3,7), m=7 | **0** (complement of m=1) | 29 610 | 0.86 s | yes |
| W(3,7), m=0/8 | 1 / 1 (trivial) | 1 / 2 | ms | yes |
| W(3,7), m=2 (`--first`, 20 min) | not found | 31 457 280 | 1207 s | no |
| W(3,7), m=4 (`--first`, 20 min) | not found | 21 495 808 | 1217 s | no |

Notes.
* `m` and `8−m` give *identical* node counts (17/17, 29 610/29 610): the tree is symmetric
  under complementation, as it must be. A free structural check.
* `search.c` and `search_fast.c` agree **exactly** on all of these node counts
  (`logs/calib_summary.txt`).
* `rank_probe.py`: the incidence matrix has rank 225 over F₂ *and* over F₇, so
  `{x : A x = 3·1}` is a 175-dimensional affine subspace and the fractional point
  `(3/8)·1` satisfies every line equation. Linear algebra alone cannot decide Q9.1, and no
  LP/Farkas certificate can exist.
* **The last two rows are the honest caveat**: the engine cannot even find the *known*
  2-ovoids and 4-ovoids of W(3,7) from a cold start. Blind search is very weak here.

## 4. Results

### 4.1 Existence: 2-ovoids and 4-ovoids (found, verified)

Singer cycle `g` of order 50 (`singer.py`, matrix in `output/singer.json`) has **16 orbits of
25 points**. Enumerating all 2^16 orbit subsets is exhaustive for `<g>`-invariant sets:

| m | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| `<g>`-invariant m-ovoids | **0** | **4** | **0** | **6** | **0** | **4** | **0** |
| nodes | 10 | 144 | 141 | 347 | 141 | 153 | 10 |

The 4 two-ovoids (100 points) and 6 four-ovoids (200 points) were written out and
**re-verified by `verify_solution.py`**, which rebuilds the 400 lines from the coordinates
alone: histogram `{2: 400}` and `{4: 400}` respectively (`output/verifications.json`).
17 objects in total (including one 4-ovoid from the order-24 subgroup with 176 of them) were
re-verified this way; **17/17 pass**.

### 4.2 Nonexistence inside cyclic subgroups (the rigorous part)

`invariance.py --search --types 45 --maxnodes 30000000` covers **45 distinct orbit
partitions** of cyclic subgroups of `Sp(4,7)` (orders 6,7,8,12,14,16,21,24,25,28,42,48,50,56;
K = 16…100 orbits). For each subgroup the orbit problem is solved exhaustively.

| m | subgroups with ≥1 invariant m-ovoid | total invariant m-ovoids found | searches complete |
|---|---|---|---|
| 1 | 0 / 45 | 0 | 45 |
| 2 | 8 / 45 | 32 | 44 |
| **3** | **0 / 45** | **0** | **44** |
| 4 | 10 / 45 | 237 | 43 |
| 5 | 0 / 45 | 0 | 44 |
| 6 | 8 / 45 | 32 | 44 |
| 7 | 0 / 45 | 0 | 45 |

* **m=3: zero for all 45 subgroups.** 44 of the 45 searches were *complete*; the remaining one
  (order 8, K=100 orbits of size 4, 30 M-node cap) is reported as incomplete, so its 0 is a
  lower bound. Hence: **no 3-ovoid of W(3,7) is invariant under any of these 44 cyclic
  subgroups** — the single subgroup of order 8 with 100 orbits of size 4 is the only gap.
* Internal consistency: `count(m) = count(8−m)` for every complete entry (complement
  symmetry), and `m=1,7` give 0 everywhere — Thas's theorem reappearing 45 times.
* Some subgroups have many 4-ovoids (e.g. order 24, K=36: **176** invariant 4-ovoids), which
  shows the machinery does find the known objects when they are symmetric enough.

### 4.3 The m=3 problem itself: no answer

Two 200-second portfolios on all 16 cores (2026-12-05):

| method | runs | work | result |
|---|---|---|---|
| randomised exact DFS (`--random $seed`) | 16 × 200 s | 39 059 456 branch nodes, 11.6 k nodes/s/run, deepest node 255/400 points | **0 solutions**, none complete |
| local search (min-conflicts + noise) | 16 × 200 s | 4.9×10^8 moves | **0 solutions**, best cost 354 (median 421; target 0) |

The local search's best state has 1 line with 0 points, 21 with 1, 87 with 2, 177 with 3,
99 with 4, 12 with 5, 3 with 6 — i.e. it is nowhere near a 3-ovoid, and (see §6) it also
fails on the known m=2/m=4 cases.

In short: **no 3-ovoid was found, and no search that could exclude one was completed.**
§5 explains why, with measurements.

## 5. Why a complete search is out of reach here (measured)

`structure_probe.py` (verified for P0 = 0,1,17,123):

1. The 8 lines through a point P0 cover exactly 57 points = the plane `P0⊥`.
2. **Every one of the other 392 lines meets that plane in exactly one point.**
3. Hence a 3-ovoid containing P0 (`WLOG`, by transitivity of `Sp(4,7)` on points) has
   17 points in the plane (P0 + 2 on each of the 8 lines) and 133 outside, and once a whole
   *fan* (2 of 7 on each of the 8 lines) is fixed, **not one of the 392 remaining lines is
   determined: zero propagation** (measured: 0 determined lines for 300 random fans × 4
   different P0).
4. The residual problem is exactly: 343 points, 392 lines of 7 points, of which 112 must
   receive exactly 2 more points and 280 exactly 3 (`112·2+280·3 = 8·133 = 1064`).

So the natural decomposition (which is what the min-`C(f,k)` branching does automatically)
gives no leverage, and

```
cost(complete search) = Σ over the 21^8 = 37 822 859 361 fans  of  cost(inner DFS)
```

`fan_sample.py` samples fans uniformly and measures the inner cost:

| node cap per fan | fans sampled | censored (hit the cap) | rate per core | ⇒ total ≥ | ⇒ 16 cores |
|---|---|---|---|---|---|
| 20 000 | 24 | 24 (100 %) | 9.8 k nodes/s | 7.6e14 nodes | ≥ 153 y |
| 50 000 | 56 | 56 (100 %) | 9.7 k nodes/s | 1.9e15 nodes | ≥ 388 y |
| 200 000 | 56 | 56 (100 %) | 9.4 k nodes/s | 7.6e15 nodes | ≥ 1 591 y |
| 1 000 000 | 40 | 40 (100 %) | 11.5 k nodes/s | 3.8e16 nodes | ≥ 6 549 y |

(`output/fan_ladder.json`; the rate is per search process, i.e. aggregate throughput divided
by the 14 workers.)

**Not one of 176 sampled fans is refuted within 10^6 nodes.** Therefore

```
total ≥ 3.78e10 × 1e6 = 3.8e16 nodes ≥ 3.8e16 / 1.15e4 = 3.3e12 s ≈ 1.0e5 core-years
                                                                 ≈ 6 500 years on 16 cores
```

and this is only a lower bound, since 100 % of the samples were censored. (Node rates measured
elsewhere on this machine are 2–3×10^4 nodes/s/core, so the order of magnitude is robust to a
factor of a few.)

## 6. What this establishes and what it does not

**Establishes.**
1. A self-contained verified model of W(3,7) (400/400/8/8, two points on ≤1 line).
2. Machine-checked proofs of: no 1-ovoid (Thas, q=7) / no 7-ovoid (29 610 nodes each,
   complement-symmetric); no 3-ovoid in W(3,3) (17 nodes, and independently 59 nodes in
   `pyref.py`); the 432 two-ovoids of W(3,3); existence of 2-ovoids and 4-ovoids in W(3,7)
   (10 explicit objects, each re-verified from coordinates only).
3. **New rigorous partial result**: no 3-ovoid of W(3,7) is invariant under any of 44
   explicitly given cyclic subgroups of `Sp(4,7)` (and a 45th is inconclusive); in particular
   none is Singer-invariant, and the Singer-invariant m-spectrum is exactly {2,4,6}.
4. A measured cost model showing a complete fan-based search needs ≥ 3.8e16 nodes, i.e.
   ≳ 10^5 core-years (≳ 6 500 years on 16 cores at the measured ~10^4 nodes/s/core).

**Does not establish.**
1. **It does not answer Q9.1.** No 3-ovoid was found and no exhaustive search over all
   3-ovoids was completed, so neither existence nor nonexistence is decided. The problem may
   be decided either way; this experiment says nothing conclusive.
2. The failure to find a 3-ovoid is **not** evidence of nonexistence, for a concrete reason:
   the same engines and the same budget also fail to find the *known* 2-ovoids and 4-ovoids
   of W(3,7) from a cold start (31.5 M and 21.5 M nodes, no hit). Only the symmetry-reduced
   route finds those. A blind search that cannot find a 200-point object in a space with
   thousands of them has no power to exclude a 150-point object.
3. The local search is weak here (best cost found for m=3 is far from 0 and it also fails on
   the known m=2/m=4 cases); its output is recorded in `results.json` but carries no weight.
4. The subgroup results are rigorous but conditional: they exclude *symmetric* 3-ovoids only.
   A 3-ovoid with trivial symmetry would not be touched.

## 7. What would turn this into a proof

* **Positive**: exhibit one set of 150 points; `verify_solution.py` alone settles it (it reads
  only coordinates). This is cheap and would be conclusive. Nothing here found one.
* **Negative**: complete the enumeration of all 21^8 fan configurations (or any complete
  cover of the 400-point space), with a recorded node count and a checked completeness
  argument. At the measured rate that is ≥ 10^5 core-years for the fan decomposition; a
  complete proof would need either a decomposition with genuine propagation (the fan has
  none) or a solver with clause learning + symmetry breaking that cuts the tree by ≥ 10
  orders of magnitude. A certified SAT/ILP refutation (DRAT/LRAT or exact-rational Farkas
  plus branch-and-bound certificate) would also do, but the LP relaxation is feasible
  (3/8·1 is a fractional 3-ovoid) so no purely linear certificate exists.
* Additional symmetry would help: if one assumes a 3-ovoid invariant under a group `G`, the
  orbit problem is small and this code decides it in milliseconds. Every `G` we tried gives 0.

## 8. Files

```
w37.py verify_solution.py pyref.py search.c search_fast.c ls.c orbsearch.c
invariance.py singer.py structure_probe.py fan_sample.py rank_probe.py
make_solution.py verify_all.py collect_results.py
run_calibration.sh run_attack.sh run_portfolio.sh
data/w3_{3,5,7}.json data/w3_{3,5,7}.inc
output/  (solutions, invariance.json, fan_*.json, verifications.json, singer.json)
logs/    (raw stdout of every run)
results.json  RUNS.md
```
