# W(3,7): K(1), the maximum partial ovoid — independent MILP attempt

**Status: NOT closed.** The exact value was not determined; certified bounds are

```
33 <= K(1) <= 43
```

* lower bound 33: an explicit 33-point partial ovoid, verified two independent ways;
* upper bound 43: the unchanged literature bound `q^2 - q + 1` (Tallini) — the MILP
  bound obtained here (K(1) <= 46) is *weaker*, and every spectral/LP bound is
  weaker still (50 / 49).

The method is the one that settled `K(1) = 18` for W(3,5)
(`research/experiments/w35-close-k1-tau-20261201/independent_k1`, K1477); the code
there was not reused, this is a fresh implementation (`w37.py`, `solver.py`).
Everything below is machine-checked in this directory (`results.json` aggregates
all JSON outputs).

## 0. Board

`research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt` is the
point/line incidence of W(3,7). It was rebuilt independently from coordinates
(`w37.py`: canonical representatives of the isotropic 1-spaces of `F_7^4` for
`B(x,y) = x0y1 - x1y0 + x2y3 - x3y2`):

| check | result |
|---|---|
| points / lines | 400 / 400 = `(q+1)(q^2+1)` |
| points per line / lines per point | 8 / 8 = `q+1`; 3200 incidences |
| collinearity graph | `srg(400,56,6,8)` (full pairwise lambda/mu scan) |
| board file vs coordinates | identical line list and identical graph |
| spectrum | `56^1, 6^224, (-8)^175`, Hoffman `alpha <= 50` |

## 1. Reduction to a point stabiliser (transitivity)

`Sp(4,7)` is transitive on points, verified with the symplectic transvections
`tau_v(x) = x + B(x,v) v`: every `tau_v` is symplectic (`M^T J M = J`; checked for
all 400 isotropic `v` and all 2401 nonzero vectors of `F_7^4`), hence preserves
collinearity, and the orbit of `p0 = (1,0,0,0)` under the 400 transvections is
**400/400 in 3 BFS passes**. Label-free second witness: all 400 base points have
the same local-graph degree sequence (1 distinct signature).

So every partial ovoid can be moved to contain `p0`, and

```
K(1) = 1 + alpha(H),
```

`H` = induced graph on the 400 - 57 = **343** points not collinear with `p0`
(`|perp(p0)| = 1 + 8*7 = 57`). `H` is **48-regular, 8232 edges**: each point of `H`
has 56 collinear points of which exactly `mu = 8` lie in `perp(p0)` (all 343
checked). Each of the 8 lines through `p0` meets `H` in 0 points; each of the other
392 lines meets `H` in exactly 7 points (`{0:8, 7:392}`) — used as 392 clique rows.

### 1b. Structure of H (new, and the basis of a cross-check)

`H` is exactly the chart `x1 != 0`, i.e. the 343 triples `(t,u) in F_7 x F_7^2`;
two chart points are collinear iff `t - s + w(u,v) = 0` with `w(u,v) = u2v3 - u3v2`.
With the Heisenberg law `(t,u)(s,v) = (t+s-w(u,v), u+v)` one has
`g h^{-1} = (t-s+w(u,v), u-v)`, hence

```
H = Cay(H_3(F_7), S),  S = {(0,w) : w in F_7^2 \ {0}},  |S| = 48,
```

with **0 mismatches over all 58,653 pairs** (`cayley_check.json`). Right
translations are graph automorphisms (checked on the edge set), so `H` is
vertex-transitive and `alpha(H) = 1 + alpha(H - N[v])` for any `v`; spectrum
`48^1, 6^168, (-1)^48, (-8)^126`, Hoffman `alpha(H) <= 49`.

## 2. Relaxations are useless (exactly as at q = 5)

| relaxation | value |
|---|---|
| LP over all 400 lines (`x(L) <= 1`) | **50** |
| Lovasz theta = Hoffman (vertex-transitive averaging) | **50** |
| LP on H, edge constraints only | 171.5 |
| LP on H, edges + 392 line-clique rows | **49** |
| Hoffman on H | 49 |

No spectral or LP argument can decide K(1) here; the whole gap has to be closed by
branch and bound. (At q = 5 the same phenomenon was recorded in K1477.)

## 3. Exact MILP on H (343 binaries; 8232 edge rows + 392 clique rows)

`max sum x_v` subject to `x_u + x_v <= 1` on the 8232 edges, `x(C) <= 1` on the 392
line cliques, `x` binary; HiGHS through `scipy.optimize.milp`, `mip_rel_gap = 0`,
`time_limit = 1100 s`.

```
status 1 (HiGHS Status 13: time limit), 1100.05 s, 68,609 B&B nodes
incumbent      alpha(H) >= 32   (verified independent in H; 33 points on the board)
dual bound     alpha(H) <= 45   (mip_gap 0.406)
=> K(1) >= 33 and K(1) <= 46
```

The per-k infeasibility checks (k = 33 and k = 45 in H) were launched but aborted
after 60 s: with a 45-vs-32 gap neither can close, and each carried a 300 s cap.
They are therefore not reported as evidence.

## 4. 400-variable formulation (all points, max partial ovoid directly)

Same HiGHS settings, 400 binaries, 11,200 collinear-pair rows + 400 line rows,
`time_limit = 210 s` per variant:

| variant | rows | nodes | incumbent | dual bound | time |
|---|---|---|---|---|---|
| A: free, max `sum x_p` | 11,600 | 3,620 | **33** (valid) | 49 | 210 s |
| B: `x_p0 = 1` fixed | 11,600 | 9,369 | **33** (valid) | **46** | 210 s |
| (reference) H with 343 binaries | 8,624 | 68,609 | 32 (+p0 = 33) | **45** | 1100 s |

Verdict: the reduced 343-variable formulation is the better one (bound 45 vs 46 vs
49, i.e. roughly 0.0067 bound-units/s versus 0.0014 bound-units/s at equal setup);
the free 400-variable formulation is the worst, because the board is
vertex-transitive and the formulation is maximally symmetric. Fixing `x_p0 = 1` in
the 400-variable form recovers most of the reduction's strength (46 vs 45) but at
3.4x the node count for the same time.

## 5. Witnesses (lower bound)

`K(1) >= 33` from a 33-point partial ovoid: randomised greedy + (1,2)-swap local
search on `H` (1,472 restarts) and then ARW iterated local search
(2,990,100 iterations, seeded with the best set); both plateau at
`alpha(H) = 32`, i.e. 33 points on the board. Both MILP formulations independently
returned incumbents of the same size 33, so four independent searches agree that
33 is reachable and none finds 34.

Verification of the witness is done twice, independently of the search code:

1. **from coordinates**: all 33 vectors are nonzero and isotropic and
   `B(x,y) != 0` for all 495 pairs (standalone snippet, no shared module);
2. **from the board file alone**: all 400 lines contain at most one witness point;
   line histogram `{0: 136, 1: 264}` (`witness_verify.json`).

## 6. Controls on the same code path

| q | board | H | alpha(H) | K(1) | expected |
|---|---|---|---|---|---|
| 2 | 15 points (doily) | 8 v, 3-regular | 4 | **5** | `2q+1 = 5` |
| 3 | 40 points | 27 v, 8-regular | 6 | **7** | `q^2-q+1 = 7` |
| 5 | 156 points | 125 v, 24-regular | 17 | **18** | 18 (K1477) |
| 7 | 400 points | 343 v, 48-regular | >= 32 | **>= 33** | target |

The q = 5 control reproduces K1477 (alpha(H) = 17, K(1) = 18) in 30.5 s with the
identical pipeline, so the pipeline is validated; at q = 7 the same pipeline is
two orders of magnitude away from closing.

Known sequence: `K(1) = 5, 7, 18, ?` for `q = 2, 3, 5, 7`; the density
`alpha(H)/|H|` falls `0.50, 0.22, 0.136, <= 0.093 (witness: 0.093)`, which is
consistent with a q = 7 value near 33-35 rather than near the Tallini ceiling 43.

## 7. What would be needed to close it

The instance has a 45-vs-32 gap after 68,609 nodes and 1100 s, and the root
relaxations are 49-50, so the honest statement is that plain MILP on this
formulation does not close q = 7 in a 30-minute budget. Feasible next steps:

* exploit the verified Heisenberg structure: fix the identity element (294
  variables, `milp_h2.py`, prepared but not run to completion) and/or break the
  343-element translation symmetry with a lexicographic constraint chain;
* add the `T_u` fibre formulation: a partial ovoid meets a fibre `{u} x F_7` in a
  set `T_u`, and for `u != v` one needs `|T_u| + |T_v| <= 7` (pigeonhole on
  `T_u - T_v = F_7`), which suggests a smaller pattern-based ILP;
* a dedicated maximum-clique branch and bound on the complement of `H` (dense,
  0.86) with clique-cover colouring bounds, warm-started from the 33-point witness.

## 8. Files

| file | content |
|---|---|
| `w37.py` | board builder, srg check, local graph `H`, transvections, orbit |
| `board_check.py` / `board_check.json` | board verification, transitivity, `H` parameters, LP/Hoffman/spectrum |
| `cayley_check.py` / `cayley_check.json` | Heisenberg Cayley model of `H`, spectrum, Hoffman |
| `solver.py` | MILP helpers (edge/clique rows, per-k feasibility, independence check) |
| `milp_h.py` / `milp_h.json` | exact MILP on `H` (343 vars), per-k hooks |
| `milp_h2.py` | 294-variable cross-check via vertex-transitivity of `H` (prepared, not run) |
| `milp_full.py` / `milp_full.json` | 400-variable formulation, variants A and B |
| `witness.py` / `witness.json`, `arw.py` / `witness_arw.json` | witness searches (33 points) |
| `verify_witness.py` / `witness_verify.json` | board-file-only verification of the witnesses |
| `sanity_q5.py` / `sanity_q5.json` | q = 5 control (reproduces K(1) = 18) |
| `controls_q2_q3.py` / `controls_q2_q3.json` | q = 2 (5) and q = 3 (7) controls |
| `reconstruct.py` | rebuilds `milp_h.json` from the log after the per-k phase was aborted |
| `finalize.py` / `results.json` | aggregation of every JSON |

Environment: Python 3.12.13, numpy 2.5.1, scipy 1.18.0 (HiGHS). Runs were
single-threaded and shared a 16-core host with other agents' jobs.
