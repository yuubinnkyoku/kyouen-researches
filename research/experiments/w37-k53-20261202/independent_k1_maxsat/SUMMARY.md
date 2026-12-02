# W(3,7), K(1): exact maximum independent set on the 294-vertex reduction
### MaxSAT / SAT / CP-SAT / ILP attack, and the *structural* reason the bound cannot be improved

**Status: NOT closed.**  `alpha(H')` is not determined; the certified window is unchanged

```
alpha(H') in [31, 42]      (31 = verified witness; 42 <= Tallini alpha(H) <= 43)
K(1)      in [33, 43]      (K(1) = 1 + alpha(H) = 2 + alpha(H'))
```

What *is* new and proved here is a theorem that explains — rather than merely
observes — why every earlier attempt stalled: **no clique cover of `H'`, hence no
colouring bound of the kind used by MaxCLQ-style branch and bound, and no LP with
clique rows, can ever certify `alpha(H') <= 31`**: `H'` has clique number 7 on 294
vertices, so *every* clique cover has at least `ceil(294/7) = 42` cliques (the LP
with all edge rows + 48 clique rows is 48.0 here).  The bounding function is not
weak; it is *bounded below by 42*.

---

## 1. Independent reconstruction (no code shared with the earlier experiments)

`build.py` rebuilds W(3,q) from coordinates only (points = 1-dim subspaces of
`F_q^4`, collinear iff `B(x,y) = x0y1 - x1y0 + x2y3 - x3y2 = 0`), forms the chart
`H = {p1 != 0} = {(t,1,u2,u3)}` with

```
(t,u) ~ (s,v)   <=>   t - s + w(u,v) = 0,      w(u,v) = u2 v3 - u3 v2,
```

and `H' = {t != 0} = H - N_H[(0,0,0)]` (closed neighbourhood of the chart origin).

| check | q=3 | q=5 | q=7 |
|---|---:|---:|---:|
| points = lines = (q+1)(q²+1) | 40 | 156 | 400 |
| H vertices / regular degree / edges | 27 / 8 / 108 | 125 / 24 / 1500 | **343 / 48 / 8232** |
| chart adjacency mismatches vs point graph | 0 | 0 | **0** |
| H' vertices / edges | 18 / 48 | 100 / 960 | **294 / 6048** |
| H' degree sequence | {5,8} | {19,24} | **{41 (288 v), 48 (6 v)}** |
| `build_w37.py` board file identical to my rebuild | — | — | **400/400 lines** |
| H' edge count vs sibling `independent_k1_294` instance | — | — | **6048 = 6048 ✓** |

The 6 vertices of degree 48 are the "central" chart points `(t,0,0)`, `t in F_7^*`.

### Calibration (the two values required by the task)

`calib_cpsat.py`, exact CP-SAT (status OPTIMAL, objective = bound):

| q | graph | alpha | status | time |
|---:|---|---:|---|---:|
| 3 | H (27 v, 108 e) | **6** | OPTIMAL | 0.03 s |
| 5 | H (125 v, 1500 e) | **17** | OPTIMAL | 1.01 s |

Both required calibration values are reproduced exactly by the same code path
that is applied to q = 7 (and the local search in `build.py` independently finds
6, 17 and 31).

### Lower bound for q = 7 (fresh witness, three independent verifications)

`build.py` finds, by its own destroy-and-repair local search on `H'`, a
**31-point independent set of H'** — with a *different* point set from the
sibling experiment.  `verify_witness.py` checks it at three levels that share no
code with any solver:

| level | check | result |
|---|---|---|
| graph | all 465 pairs of the 31 indices non-adjacent in `Hprime_q7.txt` | 0 edges inside |
| coordinates | all 496 pairs of the corresponding `F_7^4` points: `B != 0` (including the chart origin `p0=(1,0,0,0)`: 32-set in H) | 0 collinear |
| **board file** (32 H-points) | every one of the 400 lines of `w37_board.txt` contains **at most one** witness point | **0 bad lines**, histogram {0:144, 1:256} |
| **board file** (full 33-set, + `p0` = board label **57**) | same test | **0 bad lines**, histogram {0:136, 1:264} |

Verdict (machine, `verify_witness_out.json`):
`PASS: 31 independent in H', 32 in H, 33 in W(3,7) with p0; 0 board lines with >= 2`.
Hence `alpha(H') >= 31`, `alpha(H) >= 32`, `K(1) >= 33` — re-proved independently.

---

## 2. The obstruction: `omega(H') = 7` makes every cover/colouring bound >= 42

**Proposition (verified in `structure.py` and `omega.py`).**  `H'` has 294 vertices, its maximal
cliques are the sets `{(t, lambda e) : lambda in F_7}` for one of the 8 projective
directions `e` of the plane `F_7^2` and one coset `t in F_7^*`, each of size 7; an
exact bitset branch-and-bound confirms **`omega(H') = 7` exactly** (`omega.py`, max
clique e.g. `{245,253,261,269,277,285,293}`, 0 non-edges inside).

Proof sketch: within a coset `t`, adjacency is `w(u,v) = 0`, i.e. `u || v`, so the
cliques are the projective lines through `u = 0` (7 points, the `u=0` point being
common to all 8 of them).  Across cosets `t != s`, adjacency is `w(u,v) = s - t`;
three points `u1,u2,u3` with `t_i - t_j = w(u_j,u_i)` force `w(v, u1-u2) = const`
for every further member `v`, i.e. all base points lie on one affine line of
`AG(2,7)`; an affine line meets each projective line through the origin in at most
one nonzero point, and a direct check over all 7-cliques confirms `omega = 7`.

**Consequence.**  Every clique cover of `H'` has at least `ceil(294/7) = 42`
cliques; every colouring of `H'` (equivalently, every clique cover of the
complement — the bound used by *all* maximum-clique branch-and-bound), and the
LP with all clique rows, are therefore `>= 42`:

```
                  alpha(H')  <=  (clique cover number)  >=  42
```

Since the conjectured value is **31**, the whole class of bounds available to a
colouring/LP-based B&B is *provably unable* to certify it.  This is why the B&B
root bound was 48 (the natural 48-clique cover: 8 lines per coset) and why 2.7e9
nodes produced nothing: it is not a throughput problem and not an implementation
problem — the bound has a hard floor of 42 on this instance.  (Tallini's geometric
bound `alpha(H) <= 43` gives `alpha(H') <= 42`, i.e. it sits *exactly at* the
combinatorial floor of the cover family.)

The only remaining route is genuine search with learning / exhaustive branching.

### Complete structure of H' (for a future bespoke search)

* 6 cosets `C_t = {(t,u) : u in F_7^2}`, `t in F_7^*` (49 points each);
  `N` = translations by `(0,a)` acts freely (order 49) and preserves `H'`.
* within `C_t`: the point `(t,0)` is adjacent to all 48 others (degree 48), all
  other 288 vertices have degree 41.
* 49 **fibres** `F_u = {(t,u) : t in F_7^*}` are independent 6-sets (verified).
* between cosets `t != s`: `(t,u) ~ (s,v)` iff `w(u,v) = s - t` — a bipartite
  polarity graph (each non-central `u` has exactly 7 neighbours there); between
  fibres it is a (partial) perfect matching.
* 48-clique cover: `{ (t, lambda e) }`, 8 directions x 6 cosets, giving
  `alpha(H') <= 48`; the LP with the 6048 edge rows + these 48 clique rows is
  **exactly 48.0** (`lp_bound.json`, HiGHS).  The best possible cover would have
  42 cliques, and the inherited Tallini bound `alpha(H) <= 43` gives
  `alpha(H') <= 42` — i.e. it sits exactly at the combinatorial floor.

---

## 3. Exact attack log (6 parallel processes, ~330 s each)

| # | method / formulation | tool | result | incumbent | dual bound | nodes / time |
|---|---|---|---|---|---:|---|
| 1 | max-IS MILP, 6048 edge rows + 48 clique rows | HiGHS via `scipy.optimize.milp` | time limit | **31** | **44** | 10,677 nodes, 330 s |
| 2 | max-IS CP-SAT (edge clauses + 48 clique constraints) | OR-Tools CP-SAT, 4 workers | feasible | **31** | **43** | 330 s |
| 3 | `IS >= 32` CNF + totalizer | CaDiCaL195 (PySAT) | did not terminate in 330 s | — | — | killed |
| 4 | `IS >= 32` CNF + sequential counter | CaDiCaL300 (PySAT) | did not terminate in 330 s | — | — | killed |
| 5 | MaxSAT, soft `x_v`, hard edge clauses | RC2 (core-guided) | tool error: CaDiCaL has no incremental mode; non-incremental retry did not finish | — | — | killed at 150 s |
| 6 | `IS >= 32` CNF + totalizer | Kissat404 (PySAT) | crashed inside the wrapper (access violation) | — | — | — |

Honest reading:

* **Nothing closed.**  The two exact solvers that ran to completion agree on
  `alpha(H') >= 31` (both independently found 31-point sets, 0 edges inside) and
  only produce the *weak* upper bounds 43 (CP-SAT) and 44 (HiGHS).  These are
  weaker than the inherited Tallini bound 42 and are therefore **not** improvements.
* The cardinality-SAT/MaxSAT route is not competitive *on this instance family*:
  the identical encoding also failed to close the much smaller **q = 5 control**
  (125 vertices, alpha = 17) within 200 s, although CP-SAT closes that control in
  1.0 s.  So the totalizer/CDCL encoding is the bottleneck, not the q = 7 size.
* Consequently the reported bounds do not change `alpha(H') in [31, 42]`.

---

## 4. What is missing, concretely

1. An **UNSAT certificate for "independent set of size 32"** in `H'`.  Given §2,
   this cannot come from any clique-cover/colouring/LP/theta-type bound; it must be
   a search proof.  The natural candidates are
   (a) a proof-logging CDCL run (DRAT + `drat-trim`) with a *better* cardinality
       encoding than the totalizer (e.g. a "product"/ladder encoding, or a native
       cardinality solver such as `minicard`/`gluecard`, which were not tried here);
   (b) a MaxCLQ-style B&B whose bound is *not* a clique cover — e.g. branch on the
       6 cosets with a DP over the 49 fibres (state = subset of the 6-point fibre
       chosen, 64 values), using the polarity structure `w(u,v) = s - t`;
   (c) an exact-cover/CP model on the 42-block decomposition.
2. If instead a 32-point independent set of `H'` exists, `alpha(H') >= 32` and
   `K(1) >= 34`; nothing in this experiment excludes that.

## 5. Files

| file | content |
|---|---|
| `build.py` | coordinate rebuild of W(3,q), chart H, H', fibres; board & sibling cross-checks; own local-search witness; writes `H_q7.txt`, `Hprime_q7.txt`, `witness_*.txt`, `build_check.json` |
| `structure.py` | clique structure of H' (omega = 7), 48-clique cover, 42-floor, fibres; writes `cliques.json`, `fibres.json` |
| `sat_mis.py` | `IS >= k` decision, totalizer/sequential-counter/card-net/… encodings, PySAT CDCL backends, witness + independent edge check |
| `maxsat_rc2.py` | RC2 core-guided MaxSAT on the same instance |
| `cpsat_mis.py` | OR-Tools CP-SAT exact max-IS |
| `milp_mis.py` | HiGHS MILP (edge + clique rows), incumbent and dual bound |
| `calib.py`, `calib_cpsat.py` | calibration (alpha = 6 at q=3, 17 at q=5); `calibration_cpsat.json` |
| `verify_witness.py` | three-level witness verification (graph, coordinates, **board file**); `verify_witness_out.json` |
| `run_*.json` | raw solver outputs of §3 |
| `H_q7.txt`, `Hprime_q7.txt` | instances (343/8232 and 294/6048) |
| `witness_Hprime.txt`, `witness_H32_board_labels.txt` | the fresh 31-set (H' indices) and the 32/33-set (board labels) |

Environment: Python 3.12.13, PySAT 1.9.dev25 (installed in `%TEMP%\pspkgs`, outside
the repo), OR-Tools CP-SAT (temp venv), SciPy 1.18.0 / HiGHS.  No `.exe`, no
`__pycache__`, no commit.  At most 6 solver processes.
