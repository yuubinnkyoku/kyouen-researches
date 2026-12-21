# K(1)(W(3,7)) via the fibre/level model: exact solver, verification, honest bounds

2026-12-02, independent round `independent_k1_dp3`, following
`independent_k1_fibre`, `independent_k1_dp2` (both q = 7 **not** closed) and the
clique-cover impossibility result of the parent round (LP = 48, clique cover
>= 42 > 31).

**Status: q = 7 not closed. `alpha(H') >= 31` with a verified witness, and the
value-cover ("level") bound family is proved to be exactly 48 -- the dual of the
clique-cover obstruction.**

```
alpha(H') = alpha(H(7) | t != 0)  in  [31, 44]      (31: verified witness below,
                                                    44: HiGHS B&B dual bound)
alpha(H(3))  = 6, alpha(H'(3))  = 5                 (exact here)
alpha(H(5)) = 17, alpha(H'(5)) = 16                 (exact here)
```

## 1. The formulation, verified against the committed board

`H'(q)`: points `(t,u)` with `t in F_q^*`, `u in F_q^2`; adjacency
`(t,u) ~ (s,v)  <=>  t - s + w(u,v) = 0`, `w(u,v) = u1 v2 - u2 v1`.
Fibre `F_u = {(t,u) : t != 0}` (size q-1), level `L_t = {(t,u) : u}` (size q^2).

`model.py` checks, from the fibre formula alone:

| check | q=3 | q=5 | q=7 |
|---|---|---|---|
| points / edges | 18 / 48 | 100 / 960 | **294 / 6048** |
| fibres | 9 | 25 | 49 |
| fibre sizes | 2 | 4 | 6 |
| fibres independent | yes | yes | yes |
| degrees | {5,8} | {19,24} | **{41,48}** (48 only at u=0) |
| adjacency = `s = t + w(u,v)` | yes | yes | yes |
| pencils (`w=0` pairs) | 4 | 6 | 8 |

The chart of W(3,q) is `(t,u) <-> (1,t,u3,u2)` in `PG(3,q)` -- note the swap of
the two `u` coordinates, because the board form
`B(x,y) = x0y1 - x1y0 + x2y3 - x3y2` reads `s - t + (u2 v3 - u3 v2) = 0`, i.e.
it uses `-w`; `u -> (u3,u2)` is a graph automorphism, so this is a relabelling
only. With that embedding `model.py` compares the fibre-model adjacency with
*line collinearity of the committed file*
`research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt`:
**0 mismatches on all 294 points** (`iso_to_board: true`), and likewise for the
full 343-point chart. So the fibre formulation *is* the graph, verified.

## 2. Exact solver and calibration (`mis.c`)

`mis.c` is an exact maximum-independent-set branch and bound on bitsets
(greedy clique-partition bound, branch on a maximum-colour vertex, recurse on
non-neighbours, node counting). It is generic; the *structure* enters through
the model and through the level decomposition of section 3. Validated against
SciPy/HiGHS MILP on every instance below; both agree exactly.

| instance | points | exact alpha | nodes | time | known value |
|---|---:|---:|---:|---:|---|
| `H'(3)` | 18 | **5** | 34 | 0.01 s | 5 (= 6 - 1) |
| `H(3)` (full chart) | 27 | **6** | 118 | 0.00 s | 6 |
| `H'(5)` | 100 | **16** | 321,675 | 0.54 s | 16 |
| `H(5)` (full chart) | 125 | **17** | 2,618,475 | 3.6 s | 17 |
| `H'(7)` | 294 | >= 31 | (see below) | -- | in [31,44] |

Both calibrations demanded by the task pass: **q = 3 -> 6, q = 5 -> 17** on the
full chart, **5 and 16** on the `t != 0` layer. (`h.py`/HiGHS reproduces all
four values; no disagreement.)

## 3. A non-clique-cover bound family: value-levels -- and it is 48

Decompose by the six levels `L_t` (`t in F_7^*`), each of size 49:
`S = union_t (S cap L_t)` and, for any family of level-subsets `A` with weights
`lambda_A >= 0` covering every level (`sum_{A ni t} lambda_A >= 1`),

```
alpha(H') <= sum_A lambda_A f(A),     f(A) = alpha(H'[ union_{t in A} L_t ]).
```

This is a *covering/counting* argument over the cosets of the parent's
structure -- it uses no clique cover and no LP over the 6048 edges.

Computed exactly (`run_levels.py`, `levels_out_3.json`; level-subsets modulo the
automorphism `(t,u) -> (sigma t, A u)`, `det A = sigma`, which is transitive on
the six levels, so only 8 orbits of subsets were needed):

| A | f(A) exact | why exact |
|---|---:|---|
| one level | **8** | one point per pencil at most (8 pencils); 8 attained |
| any two levels (3 orbits) | **16** | `<= 2*8`; 16 attained (both levels full) |
| any three levels (4 orbits) | **24** | `<= 3*8`; 24 attained (all three full) |

(For triples the B&B was stopped at 14.3M nodes with 24 already found; since
each level contributes at most 8 the value is exactly 24. Same style of
argument for pairs: 1.39M nodes, 16 found, 16 is the cap.)

Hence `f(A) = 8|A|` for `|A| <= 3`, and `f(A) <= 8|A|` always, so **every** bound
of this family equals `8 * 6 = 48`: the level/cover bound is exactly the trivial
`sum_t |S cap L_t| <= 48`. Thus the coset-decomposition family is *provably
unable* to reach 31 -- the exact dual of the parent's clique-cover obstruction
(clique cover >= 42, LP = 48). Both decompositions of `H'` saturate at 48.

## 4. What the search actually did at q = 7

* `mis.c` on the full 294-vertex graph: **89,227,733 nodes in 151 s** (≈5.9e5
  nodes/s), best found **31**, tree **not** exhausted (see `dp3_q7.log`).
* HiGHS MILP on the same graph (`milp_check.py`): 200 s / 90 s -> incumbent
  **31**, dual bound **44-45**, "time limit reached" (`g_full_q7.txt.milp.json`,
  `milp_witness.json`). So the *relaxation* is at 44-45 while the truth is
  between 31 and 44.
* Honest statement: **no bound family used here (edge+clique LP 48, level cover
  48, MILP root+cuts 44) comes near 31, and the bespoke B&B did not exhaust the
  tree in the budget.** The gap [31, 44] is where a genuinely stronger
  relaxation or a much longer search has to work.

## 5. Witnesses, verified twice (`verify_witness.py`)

`witness_q7_prime.txt` -- **31 points, all with t != 0**, i.e. inside `H'`:

1. coordinates: all 465 pairs satisfy `t - s + w(u,v) != 0` (`bad_pairs: 0`);
2. board file: embedding `(t,u2,u3) -> (1,t,u3,u2)`, every one of the 400 lines
   of `w37_board.txt` contains at most one witness point
   (histogram `{0: 152, 1: 248}`, 248 = 8*31), `lines_with_two_or_more: 0`.

So `alpha(H') >= 31`, and `alpha(H(7)) >= 1 + 31 = 32` (add the chart point
`p0 = (1,0,0,0)`, whose chart-neighbourhood is exactly the 49-point `t = 0`
layer, all of it outside `H'`).

The sibling's 32-point witness (`independent_k1_dp2/witness_q7_32.txt`) is
re-verified here independently: independent in the fibre model, and every board
line holds at most one of its points (`{0:144, 1:256}`) -- matching the sibling's
claim, but note its `t`-histogram is `{0:4, 1:1, 2:6, 3:1, 4:8, 5:4, 6:8}`, so
only 28 of its points lie in `H'` and it does not give 31 directly.

**Consequence for the target.** `alpha(H') >= 31`, so the parent's ceiling
`alpha(H') <= 31` is attainable only if `alpha(H') = 31` exactly; a single
32-point independent set in `H'` would give `K(1) >= 34` and break it. The
verified bound is

```
alpha(H') in [31, 44]     =>   K(1) = 1 + alpha(H(7)) in [33, 45],  with
alpha(H(7)) >= 32 and alpha(H(7)) <= 1 + 44 = 45 from the level/MILP bounds.
```

(`alpha(H(7)) >= 1 + alpha(H')` is immediate; the reverse inequality is *not*
established here, so 33 remains a lower bound for `K(1)` only through the
transitivity argument of the parent round.)

## 6. Files

| file | content |
|---|---|
| `model.py` | fibre/level model, structure checks, board isomorphism test (`model_checks.json`) |
| `mis.c` | exact bitset MIS branch and bound (node counts, witnesses) |
| `levels.py`, `run_levels.py` | level-subset maxima and the cover LP (`levels_out_*.json`) |
| `milp_check.py`, `milp_witness.py` | HiGHS cross-checks, incumbent witness (`*.milp.json`, `milp_witness.json`) |
| `verify_witness.py` | two-path witness verifier (coordinates + board lines) |
| `witness_q7_prime.txt` | 31 points of `H'`, alpha(H') >= 31 |
| `g_*.txt` | graph files used (columns "n m" + edges) |

No git commit, no PDF/HTML; `.exe`, `__pycache__` and the temporary graph dumps
removed.
