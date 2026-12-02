# W(3,7), K(1): exact maximum independent set on the 294-vertex reduction

**Status: NOT closed. The bounds 33 <= K(1) <= 43 are unchanged.**

```
K(1)(W(3,7)) in [33, 43]          alpha(H) in [32, 42]
alpha(H')  in [31, 41]            (H' = 294 vertices, the reduction of this task)
alpha(H'') in [30, 40]            (H'' = 252 vertices, the second-level reduction)
```

The upper bounds are **inherited** (Tallini's bound `alpha(H) <= 42`, taken from
the task premise / the previous experiments); nothing here improves them.  The
lower bounds are re-proved here from scratch.  The exact value was **not**
determined.

* **lower bound 33** is here re-proved from scratch, twice, with two *different*
  witnesses, verified three ways each (graph, coordinates, board file);
* the **294-vertex reduction** given in the task (`alpha(H) = 1 + alpha(H')`) is
  re-derived and verified numerically — it is correct;
* the exact value of `alpha(H')` on the 294-vertex graph was **not** determined:
  798 million branch-and-bound nodes in 13 minutes on six processes (plus the
  1.9e9 nodes of `independent_k1_clique/`) produced no certificate.  The reason
  is measured below: the root colouring/LP bound is **48** against a true value
  of **31**.

Directory: `research/experiments/w37-k53-20261202/independent_k1_294/`.
No git commit/push.  Everything reproducible from the files here
(`python build.py 3 5 7`, `gcc -O2 -o mcq294 mcq294.c`).

## 1. Construction and the reduction, verified

`build.py` rebuilds W(3,q) from coordinates: points = the 1-dimensional
subspaces of `F_q^4`, collinear iff `B(x,y) = x0y1 - x1y0 + x2y3 - x3y2 = 0`.

| check | q=3 | q=5 | q=7 |
|---|---|---|---|
| points = lines = (q+1)(q^2+1) | 40 | 156 | 400 |
| collinearity graph | 12-reg | 30-reg | 56-reg `srg(400,56,6,8)` |
| board point 0 = (0,0,0,1) | yes | yes | **yes (p0 = board label 0)** |
| `perp(p0)` (with p0) | 13 | 31 | 57 |
| H = chart x2 != 0, vertices | 27 | 125 | **343** |
| H regular of degree q^2-1 | 8 | 24 | **48**, 8232 edges |
| chart adjacency `B = s - t + w(u,v)` mismatches | 0 | 0 | **0** (all 343 vertices) |
| 343 left translations are automorphisms (`P_g A = A P_g`) | fails=0 | fails=0 | **fails=0** |

The translations are `(t,u) -> (t + c + w(u,a), u + a)`; for every one of the
343 maps the induced vertex permutation satisfies `P_g A = A P_g` at *every*
vertex (0 failures).  They act transitively (each sends the chart origin to a
prescribed point), so for **every** vertex `P` of H

```
alpha(H) = 1 + alpha(H - N_H[P]) = 1 + alpha(H')
```

with `H' = {t != 0}` (`P` = chart origin `(t,u) = (0,0)`) on
`q^3 - 1 - (q^2-1) = q^2(q-1) = **294**` points.  *Numerical confirmation of the
equality* (exact values, this experiment, two independent solvers):

| graph | q=3 | q=5 | chain check |
|---|---|---|---|
| alpha(H) (MCQ / HiGHS) | **6** / 6 | **17** / 17 | task calibration: 6 and 17 ✓ |
| alpha(H') (MCQ / HiGHS) | **5** / 5 | **16** / 16 | 1 + alpha(H') = alpha(H) ✓ |
| alpha(H'') (MCQ / HiGHS) | — | **15** / 15 | alpha(H') = max(q-1, 1+alpha(H'')) ✓ |

For q = 7 the same pipeline gives `alpha(H') >= 31`, `alpha(H) >= 32`, i.e.
`K(1) >= 33` (witnesses in §3).

Structure of H' that the solver inputs use: the `q^2 = 49` fibres
`F_u = {(t,u) : t in F_q^*}` are **independent 6-sets**, and any two fibres are
joined by a perfect matching `t -> t - w(u,v)` (all 1176 fibre pairs checked in
`build.py`: every vertex has exactly one neighbour in each other fibre).

## 2. Exact MIS on the 294-vertex graph: what was done and what it cost

### 2a. Calibration of the solver (`mcq294.c`, 190 lines, own implementation)

Tomita-style MCQ: 64-bit bitset adjacency, greedy sequential colouring of the
candidate set as the bound, branching in decreasing colour order, decision mode
`--k K` (stop at a K-clique; `completed && !found` certifies `omega < K`),
`--fix v` (valid on a vertex-transitive graph), node counter, CPU-time limit.
Run on the **complement** of H, so its maximum clique = `alpha(H)`.

| control | expected | `mcq294` | nodes | time | HiGHS `scipy.optimize.milp` |
|---|---|---|---|---|---|
| alpha(H), q=3, 27 v | 6 | **6** (complete) | 160 | 0.00 s | 6 |
| alpha(H), q=5, 125 v | 17 | **17** (complete) | 3,773,905 | 5.2 s | 17 |
| alpha(H'), q=5, 100 v | (16) | **16** (complete) | 419,264 | 0.5 s | 16 |
| alpha(H''), q=5, 80 v | (15) | **15** (complete) | 57,746 | 0.1 s | 15 |

All four calibration values are reproduced, by *two* independent methods.

### 2b. q = 7: six 780-second runs (one process each, six in parallel)

| run | graph | mode | k | best found | certificate | nodes |
|---|---|---|---|---|---|---|
| A | G294q7 (294 v) | exact | – | **31** | no (time) | 138,878,976 |
| B | G294q7, fibre order | decision | 32 | 31 | no (time) | 134,156,288 |
| E | G294q7, random order | decision | 32 | 31 | no (time) | 123,211,776 |
| C | G252q7 (252 v) | exact | – | **30** | no (time) | 142,135,296 |
| D | G252q7, fibre order | decision | 31 | 30 | no (time) | 139,679,744 |
| F | G252q7, random order | decision | 31 | 30 | no (time) | 120,086,528 |

**Total 798,148,608 nodes in 13 minutes; no run finished its tree.**
Throughput 160k-180k nodes/s per process at n = 294 (six processes on a shared
16-core host).

Two local searches (bitmask greedy + destroy-and-repair, `local_search.py`,
calibrated on the q = 5 controls where it reproduces 16 and 15 and never
overshoots) reached, in 0.02 s, exactly the same values and no more:

* best independent set of **H' (294 v) = 31**,
* best independent set of **H'' (252 v) = 30**.

So both the exact and the heuristic side agree: `alpha(H') >= 31` and no 32-set
was found by any method; `alpha(H'') >= 30` and no 31-set was found.

### 2c. Why it does not close: the measured integrality/colouring gap

| graph | n | root greedy colouring bound of the B&B | LP/Hoffman (sibling, 343 v) | target |
|---|---|---|---|---|
| G294q7 | 294 | **48** (natural and fibre order) | 49 (Tallini 43 for alpha(H)) | 31 |
| G252q7 | 252 | **47** | 47 | 30 |

The colouring bound at the root is ~1.5x the true value, so the tree is
astronomically large; this matches `independent_k1_clique/` (1.06e9 nodes on the
343-vertex form, 8.3e8 on the 252-vertex form, no certificate) and the MILP
attempt in `independent_k1/` (dual bound 45 vs incumbent 32 after 1100 s).
Combined evidence: **~2.7e9 B&B nodes across two experiments and five
formulations, no certificate.**  Any closing method must beat the colouring
bound, not the node throughput.

## 3. Witness (lower bound): two independent 33-point partial ovoids

Both are 32 independent points of H plus board point 0 = 33 points of W(3,7),
no two collinear.  Verification (`verify_witness.py`) is threefold and shares no
code with the solver:

1. **graph level** — 0 edges of `Hq7.txt` (343 v, 8232 edges) inside the 32
   H-points;
2. **coordinates** — rebuilt `F_7^4`: all 528 pairs have `B(x,y) != 0`;
3. **board file alone** — `tau-q7-and-w35-census-20261202/w37_board.txt`: all
   400 lines contain at most one witness point (histogram `{0: 136, 1: 264}`,
   0 bad lines, 0 point-pairs sharing a line).

| witness | derived from | independent check |
|---|---|---|
| `w252_quick.txt` (30-set of H'' -> +v1 -> +P -> +p0) | B&B on the 252-vertex complement | `witness_verify.json`, verdict **33-point partial ovoid, verified** |
| `w294_ls31.txt` (31-set of H' -> +P -> +p0) | local search on the 294-vertex graph | `python verify_witness.py w294_ls31.txt --g294`, same verdict |

The two witnesses are different sets, so `K(1) >= 33` does not depend on one
search path.  `K(1) = 33` would follow from `alpha(H') <= 31`, which is exactly
what none of the runs certified.

## 4. Files

| file | content |
|---|---|
| `build.py` | independent construction of W(3,q), H, H', H''; srg, chart, fibre, translation-automorphism checks; writes all graph inputs |
| `Hq{3,5,7}.txt`, `Gq{3,5,7}.txt` | H edge lists and their complements |
| `G294q{3,5,7}.txt`, `G252q{3,5,7}.txt` | complements of H' and H'' (solver input) |
| `G294q7_fib.txt`, `G294q7_r{11,23}.txt`, `G252q7_*` | relabellings (search order only), maps in `perms_q7.json` |
| `chart_q{3,5,7}.json` | chart coordinates, board labels, and the label maps H/H'/H'' |
| `mcq294.c` | the maximum-clique B&B solver (build: `gcc -O2 -o mcq294 mcq294.c`) |
| `run_A..F_*.log` | the six 780 s runs (one JSON line each) |
| `local_search.py`, `ls_294.log`, `ls_252.log` | destroy-and-repair local search |
| `controls.py`, `controls.json` | HiGHS MILP controls (6, 17, 16, 15) and the root colouring bounds (48, 47) |
| `verify_witness.py`, `witness_verify.json` | the three-way witness verification |
| `collect.py`, `results.json` | run table + node totals |
| `info_q{3,5,7}.json` | full parameter/structure record per q |

Every `*.txt` graph file is regenerated by `python build.py 3 5 7` (and the
relabelled copies by `python make_perms.py`); nothing here depends on the
compiled solver being kept.  The `*.exe` is deleted as required — rebuild it
with `gcc -O2 -o mcq294 mcq294.c` before re-running.

## 5. Honest bottom line

* The reduction is right and the subproblem is exactly the one stated:
  `alpha(H) = 1 + alpha(H')`, `|H'| = 294`, and every method here agrees on
  `alpha(H') >= 31`, `alpha(H) >= 32`, i.e. **K(1) >= 33, re-proved twice**.
* `alpha(H') = 31` (hence `K(1) = 33`, `K(1)` settled) was **not** proved:
  798M nodes here plus 1.9e9 in the sibling experiment are short of a
  certificate, and the root bound (48) is 1.5x the answer, so more of the same
  will not do it.
* What would close it: a bound stronger than greedy colouring on H' — e.g.
  LP + odd-hole/clique cuts with a proper separation loop, MaxSAT/MaxCL
  reasoning with learning, or the fibre DP sketched in
  `independent_k1_clique/SUMMARY.md` §5.
