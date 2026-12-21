# Level-cover bound for alpha(H') — f(A) for |A| = 4, 5 and the exact fractional LP

Experiment `independent_k1_lvl4` (W(3,7), q = 7). Date 2026-12-03.
Everything below is finite computation on an explicitly built graph; nothing is quoted.

**Label key.** **[VERIFIED]** machine-checked in this directory. **[PROVED]** exact
result with a proof that does not depend on a solver heuristic (analytic bound, or a
solver's *infeasibility* certificate). **[EXACT-CLOSED]** 0/1 ILP solved to proven
optimality (HiGHS status "optimal", primal = dual). **[OPEN]** budget exhausted; only a
witness lower bound and a dual upper bound are known. **[CONJECTURE]** pattern supported
by the three computed q values, not proved.

---

## 0. Headline

1. **The key question has answer YES: for every 4-set A of levels, `f(A) < 8|A| = 32`.**
   More precisely, `f(A) <= 31` for all 15 quadruples **[PROVED]** (the cap 32 is
   infeasible, ILP infeasibility certificate for all three level-orbits), and
   `f(A) = 29` **exactly** for 9 of the 15 quadruples **[EXACT-CLOSED]**.
2. The exact fractional level-cover LP (rational arithmetic, exact simplex, primal and
   dual certificate both verified) is

   | subsets used | LP optimum | bound on alpha(H') |
   |---|---|---|
   | \|A\| = 1,2,3 (all 41) | **48** | 48 |
   | \|A\| <= 4 (all 56) | **87/2 = 43.5** | **43** |
   | \|A\| <= 5 (all 62) | **87/2 = 43.5** | **43** |

   So the level-cover route moves the bound from 48 to **43.5**, i.e. alpha(H') <= 43
   (one better than 44), and **stops there**. It cannot reach 31: see §5 for the
   structural reason (not a budget limitation).
3. **Calibration** (§6) shows the same collapse at q = 3 and q = 5, and lets one
   quantify the loss: at q = 5 the level-cover LP over proper subsets gives 20 while
   alpha is 16.

---

## 1. The graph, verified [VERIFIED]

`lvl4lib.HGraph(7)` builds `H' = {(t,u) : t in F_7^*, u in F_7^2}` with
`(t,u) ~ (s,v) <=> t - s + w(u,v) = 0`, `w(u,v) = u1 v2 - u2 v1` (`step1_build_verify.py`).

| invariant | computed | matches the definition |
|---|---|---|
| vertices | 294 | yes |
| edges | 6048 | yes |
| degrees | 41 (288 vertices, u != 0), 48 (6 vertices, u = 0) | yes |
| levels L_t | 6 of size 49 | yes |
| fibres {(t,u) : t} | 49 of size 6, **independent** | yes |
| within one level | 168 edges = 8 cliques of 6 (the 8 directions, `w = 0`) plus the 0-vertex joined to all 48 | yes |

Two structural facts used throughout (both elementary):

* `alpha(L_t) = q + 1 = 8`: an independent set inside a level takes at most one point per
  1-dimensional subspace of `F_7^2` (same direction => `w = 0` => adjacent), and the
  0-vector is adjacent to all 48 other points of its level. Hence **`f(A) <= 8|A|` for
  every A** — the "cap".
* The symmetries `(t,u) -> (sigma t, A u)` with `det A = sigma` are graph automorphisms
  (`verify_symmetry`, 12 sampled elements of the group, all pass; the identity is a
  two-line computation: `w(Au,Av) = det(A) w(u,v)` and `det A = sigma`). They act on the
  levels by `t -> sigma t`, so **f(A) depends only on the `F_7^*`-orbit of A**.

**Level-subset orbits** (`step1_build_verify.py`, `build_and_orbits.json`):

| \|A\| | #orbits | orbit sizes | orbit representatives |
|---|---|---|---|
| 1 | 1 | 6 | 1 |
| 2 | 3 | 6, 6, 3 | 12, 13, 16 |
| 3 | 4 | 6, 2, 6, 6 | 123, 124, 125, 126 |
| 4 | **3** | 6, 6, 3 | **1234, 1235, 1256** |
| 5 | 1 | 6 | 12345 |
| 6 | 1 | 1 | 123456 |

(The `|A| = 3` orbit of size 2 is `{1,2,4}`, a multiplicative coset of the subgroup
`{1,2,4}` of index 2 — it is the unique 3-set invariant under a nontrivial multiplier.)

## 2. The CSP behind the cap (why |A| = 4 is the critical size) [PROVED as a reformulation]

`f(A) = 8|A|` is attainable **iff** the following finite CSP over `F_7^*` is satisfiable.
Writing the chosen point of cell `(t,d)` (level `t`, direction `d`, `d` in the 8 points of
`PG(1,7)`, representative `e_d`) as `c_t(d) e_d`:

```
        c_t(d) * c_s(d') != (s - t) / w(e_d, e_d')      for all t != s,  d != d'.
```

(8|A| variables, domain size 6, `C(|A|,2)*8*7` "product != forbidden" constraints; each
pair of cells carries a *perfect matching* of forbidden value pairs.)
`cap_ls.py` is a min-conflicts solver for it and was validated on the cases where the cap
is known to be attained:

| A | CSP size | cap | result |
|---|---|---|---|
| 12 | 16 vars, 56 cons | 16 | attained in 0.0 s |
| 123 | 24 vars, 168 cons | 24 | attained in 0.0 s |
| **1234 / 1235 / 1256** | 32 vars, 336 cons | 32 | **no solution found** (min-conflicts; then proved infeasible by ILP, §3) |
| 12345 | 40 vars, 560 cons | 40 | no solution found (then proved infeasible by ILP, §3) |

`f(A) = 8|A|` holds for `|A| <= 3` and fails for `|A| = 4, 5` at q = 7; see §6 for the
pattern `cap attained <=> |A| <= (q-1)/2` **[CONJECTURE]**.

## 3. f(A) for the 15 quadruples [PROVED cap-infeasible; 29 EXACT-CLOSED on 9 of 15]

Cap check (`step_capcheck.py`, ILP with `sum(x) = 32` added to the edge rows, the 32
"cell" clique rows and the 4 level-cap rows of 8):

| A | vertices | cap 32 attained? | proof |
|---|---|---|---|
| 1234 | 196 | **NO** | HiGHS status 2 (infeasible), 42 s |
| 1235 | 196 | **NO** | HiGHS status 2 (infeasible), 37 s |
| 1256 | 196 | **NO** | HiGHS status 2 (infeasible), 43 s |

=> `f(A) <= 31` for **all** 15 quadruples. Exact values (ILP, primal = dual):

| orbit rep | orbit size | f | deficit 32 - f | status |
|---|---|---|---|---|
| 1234 | 6 | **29** | 3 | exact (dual 29.0000, primal 29, witness verified independent) |
| 1256 | 3 | **29** | 3 | exact (same) |
| 1235 | 6 | 27 <= f <= 31 | 1..5 | **[OPEN]** witness 27, dual bound 32 (time limit) |

Witness shapes: `1234 -> (6,7,8,8)` points on levels `(1,2,3,4)`; `1256 -> (8,7,8,6)`.
So the deficit is real: one level loses 2 points in the best known configuration.

Exact orbit membership (`build_and_orbits.json`), with the f-values:

| orbit | members | f |
|---|---|---|
| size 6 | 1234, 1245, 1246, 1356, 2356, 3456 | **29 exact** |
| size 3 | 1256, 1346, 2345 | **29 exact** |
| size 6 | 1235, 1236, 1345, 1456, 2346, 2456 | 27 <= f <= 31 **[OPEN]** |

Full table on the 15 quadruples (`29` = exact, `<=31` = proven upper bound only):

```
1234:29   1235:<=31  1236:<=31  1245:29   1246:29   1256:29
1345:<=31 1346:29   1356:29    1456:<=31  2345:29   2346:<=31
2356:29   2456:<=31  3456:29
```

## 4. Quintuples [PROVED cap-infeasible; value OPEN]

* One orbit (all 6 five-subsets are equivalent under `t -> sigma t`).
* Cap 40 **infeasible** (ILP certificate, 31 s) => `f(5-set) <= 39` **[PROVED]**.
* Best witness found: **30** (per-level `(7,7,6,6,4)`) => `30 <= f(5-set)` **[OPEN]**.
  The gap is due to the MILP time limit, not to the mathematics: with a better primal
  heuristic this should close (the q = 5 analogue suggests f(5)/cap ~ 0.85, i.e. ~34).

## 5. The exact fractional LP [EXACT-CLOSED — rational simplex, both certificates checked]

```
minimise  sum_A lam_A f(A)   s.t.  sum_{A ni t} lam_A >= 1 (t = 1..6),  lam_A >= 0
```
solved with `lp_exact.level_cover_lp` (Fraction arithmetic, Bland's rule; the primal
solution is read from the shadow prices and then *verified exactly*: `lam >= 0`,
coverage >= 1 per level, `sum lam f = value`; the dual `y` is verified feasible too).

| family | optimum | floor | active `lam` |
|---|---|---|---|
| `\|A\| <= 3` | 48 | 48 | `lam_{L_t} = 1` (or any 5-subsets at 1/5), value 48 |
| `\|A\| <= 4` (f = 29 on 9, UB 31 on 6) | **87/2 = 43.5** | **43** | `lam = 1/6` on the 9 quadruples with f = 29 (each level is in exactly 6 of them) |
| `\|A\| <= 5` (5-sets at UB 39) | **87/2 = 43.5** | **43** | same (5-subsets do not help: `6*(1/5)*39 = 46.8 > 43.5`) |

Using an *upper* bound for an unknown `f(A)` keeps the bound valid (monotone in `f`), so
the 43.5 row is a rigorous statement even though 6 quadruples and 6 quintuples are only
bounded.

**-> With the whole level-cover machinery the best possible statement is alpha(H') <= 43.**
If the open quadruple orbit also has f = 29 (likely: the MILP dual bound is still at the
trivial 32 and the q = 5 analogue has all triples equal), then the LP is exactly
`15*(1/10)*29 = 43.5` and nothing changes.

### Why 31 is out of reach for this method (this is the important negative result)

* `f` is monotone (`f(A) >= f(B)` for `B subset A`) and `f(A) >= 24` for every `|A| >= 3`.
* A cover using only quadruples costs `15/10 = 1.5` units of `lam`-mass per unit of level
  coverage, so it gives `alpha <= 1.5 * f_4 >= 1.5*24 = 36` — **36 is a hard floor** for
  the quadruple-only LP, and 43.5 with the measured `f_4 = 29`.
* Covers using 5-subsets cost `6/5 = 1.2` per unit, so the absolute floor of the method
  is `1.2 * 24 = 28.8`, reached only if `f(5-set) = 24`, i.e. if a 5th level adds
  *nothing* — wildly false in practice (`f(5) >= f(4) = 29` by monotonicity, hence
  `alpha <= 1.2*f(5)` and `f(5) >= 29` gives >= 34.8; with the mildest realistic value
  `f(5) ~ 34` one gets 40.8).
* Hence: **the fractional level-cover LP cannot reach 31.** It cannot even reach the
  known bound 42 unless `f(5-set) <= 35`, and it cannot go below ~35 under any
  assumptions compatible with monotonicity and the values computed here.

## 6. Calibration: q = 3 and q = 5 [EXACT-CLOSED]

Same construction, same code (`step5_calib.py`), `H'(q)` on `(q-1) * q^2` vertices.

| q | levels | cap/level | f values | alpha(H'(q)) | LP over proper subsets |
|---|---|---|---|---|---|
| 3 | 2 | 4 | f(1)=f(2)=4 (cap), f(12)=**5** (cap 8) | **5** | 8 (singletons) |
| 5 | 4 | 6 | f(single)=6, f(pair)=12 (cap), f(triple)=**15** (cap 18, all four triples), f(1234)=**16** | **16** | **20** (`lam = 1/3` on the four triples) |
| 7 | 6 | 8 | f(1..3 levels)=8,16,24 (cap), f(4-set)=29 (cap 32) | in [31,42] | **43.5** (this work) |

Reading:

* The cap `8|A|` is attained exactly for `|A| <= (q-1)/2` (q=3: 1, q=5: 2, q=7: 3) and
  fails from `|A| = (q+1)/2` on **[CONJECTURE, 3 data points]**.
* The level-cover LP over **proper** subsets is loose by 60 % at q = 3 (8 vs 5) and by
  25 % at q = 5 (20 vs 16). At q = 7 the analogous looseness would put alpha near
  `0.75 * 43.5 ~ 33`, which is consistent with the known range `31 <= alpha <= 42` — but
  the LP itself only certifies 43.
* Both small cases show the same qualitative fact: the collapse of the cap is a
  *global* phenomenon (it needs enough levels), so a relaxation built from *proper*
  subsets sees it only partially.

## 7. What this settles and what it does not

| statement | label |
|---|---|
| H' has 294 vertices, 6048 edges, degrees 41/48, 49 independent 6-fibres | **[VERIFIED]** |
| `f(A) = 8|A|` for all `|A| <= 3` (41 subsets) | **[EXACT-CLOSED]** (independently re-derived here, agrees with `independent_cover3`) |
| `f(A) < 8|A|` for **all** 4-subsets, in fact `<= 31` | **[PROVED]** |
| `f(A) = 29` for the 9 quadruples in the orbits of 1234 and 1256 | **[EXACT-CLOSED]** |
| `f(1235) in [27,31]`, `f(5-set) in [30,39]` | **[OPEN]** |
| level-cover LP = 48 / 87/2 / 87/2 for `|A| <= 3 / 4 / 5` | **[EXACT-CLOSED]** |
| `alpha(H') <= 43` from this LP | **[EXACT-CLOSED]** |
| level-cover LP can never reach 31 | **[PROVED]** under monotonicity of f (argued in §5) |
| cap attained iff `|A| <= (q-1)/2` | **[CONJECTURE]** |

Not done: the value of `alpha(H')` is not computed here, and `f` for 5-subsets and for the
open quadruple orbit is not closed. There is no claim about K(1)(W(3,7)) itself beyond
`alpha(H') <= 43`.

## 8. Files

| file | role |
|---|---|
| `lvl4lib.py` | graph model, invariants, symmetry checks, level orbits, ILP-based alpha |
| `step1_build_verify.py` | builds H', verifies all invariants, computes level orbits -> `build_and_orbits.json` |
| `step2_f_table.py` | exact f(A) sweep for given `\|A\|` (used for `\|A\| <= 3`) -> `out_k12.json`, `out_k34.json` |
| `step2b_f_one.py` | cap feasibility + exact maximisation for one A -> `f_1234.json`, `f_1235.json`, `f_1256.json`, `f_12345.json` |
| `step_capcheck.py` | standalone cap-infeasibility certificates -> `cap_checks.json` |
| `cap_ls.py` | min-conflicts CSP for the cap (constructive direction), validated on `\|A\| <= 3` |
| `heur_mis.py` | randomised greedy + plateau search: lower bounds on f |
| `lp_exact.py` | exact rational simplex for the level-cover LP (both certificates verified) |
| `step3b_table_lp.py` | assembles the f table (with labels) and solves the LPs -> `f_table_and_lp.json` |
| `step5_calib.py` | q = 3, q = 5 calibration -> `calib_q3.json`, `calib_q5.json` |
| `build_and_orbits.json`, `f_table_and_lp.json`, `cap_checks.json`, `calib_q*.json`, `out_k*.json`, `f_*.json` | all raw outputs quoted above |
| `log_*.txt`, `err_*.txt` | solver logs (raw console output of the background jobs) |
| `step2_f_table.py`, `step3_lp.py`, `step3_assemble_lp.py`, `step6_alpha_full.py`, `test_f12.json` | auxiliary / superseded by `step3b_table_lp.py`; kept as the record of the run (`step6` is the full-graph ILP attempt, not run to completion) |

No .exe, no PDF/HTML, no `__pycache__` is kept here.
