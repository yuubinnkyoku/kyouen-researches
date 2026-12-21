# W(3,7): exact ILP attempt on τ = 53 and τ = 54 (spread cap + profile cuts)

Experiment date 2026-12-02. Directory
`research/experiments/tau-q7-and-w35-census-20261202/independent_q7_ilp/`.
Independent re-implementation; nothing is reused from
`../../w37-small-blocking-20261202/` except the already-published 55-point witness,
which is re-verified here.

Question: is there a blocking set (a set meeting every line) of size **53** or
**54** in W(3,7)? Known: τ(W(3,7)) ≤ 55 (explicit double-pencil witness) and
τ ≥ 53 (Klein–Metsch 2005, Thm 1.3), so τ ∈ {53, 54, 55}.

**Verdict up front: the ILP did NOT decide k = 53 or k = 54.** Both runs hit the
600 s limit with status 1 and no feasible point. The controls show that this is a
limitation of HiGHS/HiGHS-via-`scipy.optimize.milp` on this covering model, not
an encoding error — and, more importantly, that the model's LP relaxation cannot
possibly refute k = 53 or k = 54 (§3). τ(W(3,7)) stays in {53, 54, 55}.

## 1. Geometry (built from coordinates, verified)

`w37geom.py`: points = 1-dim subspaces of F₇⁴ with B(x,y) = x₀y₁−x₁y₀+x₂y₃−x₃y₂;
lines = totally isotropic 2-spaces. Output `geom.npz`, `verify.json`:

| invariant | value |
|---|---|
| points / lines | 400 / 400 |
| points per line / lines per point | 8 / 8 |
| collinear pairs, on exactly one line | 11200, multiplicity 1 |
| collinearity graph | srg(400,56,6,8): degree 56, λ = 6, μ = 8 |
| spread (50 disjoint lines covering all points) | found by exact-cover backtracking, verified |
| point orbits under the transvection group {t_a} | **one orbit of 400** |
| transvections preserve lines | checked on random samples |

So the symmetry break **x₀ = 1 is valid** (the group is transitive on points).

## 2. Model

Binaries x_p (400), plus optional profile binaries z_{L,j}:

* (1) every line L: `1 ≤ Σ_{p∈L} x_p ≤ cap` (400 rows). Upper end = **spread cut**:
  for every line L there is a spread of q²+1 = 50 disjoint lines through L, so
  `k = Σ_{i=1..50} |C∩L_i| ≥ |C∩L| + 49`, i.e. `|C∩L| ≤ k − 49` (cap 4 at k=53,
  5 at k=54, 6 at k=55, 7 at k=56, 1 at k=50).
* (2) `Σ_p x_p = k` (fix form) or `min Σ_p x_p` (min form).
* (3) `x₀ = 1`.
* (4) profile (when enabled): `Σ_j z_{L,j} = 1`, `Σ_{p∈L} x_p = Σ_j j·z_{L,j}` with
  j = 1..cap, and `Σ_L Σ_{j≥2} (j−1) z_{L,j} = 8k − 400`.
  The last equation is **implied** by (1)+(2)+(4) (`Σ_L Σ_{p∈L} x_p = 8k` identically),
  so it is a reformulation, not an extra cut.

## 3. The LP relaxation is feasible at every k — this is why the ILP cannot close

`lp_diagnostics.py` (HiGHS simplex), output `lp_diagnostics.json`:

| model | LP status | LP value of min Σx |
|---|---|---|
| min Σx, 1 ≤ Ax ≤ cap, cap = 1, 4, 5, 6, 7 | optimal | **50.0 for every cap** |
| k = 50, cap 1, x₀ = 1 | **LP feasible** (line loads exactly 1.0) | — |
| k = 53, cap 4, x₀ = 1 | **LP feasible** (loads in [1.00, 2.42], 219 nonzero x) | — |
| k = 54, cap 5, x₀ = 1 | **LP feasible** (loads in [1.00, 2.06], 214 nonzero) | — |
| k = 55/56, cap 6/7 | LP feasible | — |

Reason: **x = (1/8)·1 is a fractional blocking set** — every line load is exactly
1, total 50, and `1 ≤ 1 ≤ cap` for every cap used. Consequences, honestly stated:

* The LP bound of `min Σx` is 400/8 = **50 regardless of the spread cut**. The cap
  cut does **not** raise the LP bound at all (the uniform point satisfies it with
  slack cap−1). So the requested cut is *valid* but *LP-useless* here.
* No cutting-plane/LP-dual argument of this shape can prove k ≥ 53: the
  integrality gap is ≥ 5 (50 → 55) and must be closed by pure branch-and-bound on
  400 binaries. That is the structural reason the runs below time out.

## 4. Runs (scipy.optimize.milp = HiGHS; `mip_rel_gap = 0`, presolve on)

`status 2 = infeasible proof`, `1 = time limit`, `0 = optimal/feasible`.

| case | model | status | seconds | B&B nodes | dual bound | outcome |
|---|---|---|---|---|---|---|
| **(a) k=53** | 400 x + 1600 z, 1202 rows | **1** | 600.25 | 3558 | 0 (constant obj.) | **no feasible point, not decided** |
| **(b) k=54** | 400 x + 2000 z, 1202 rows | **1** | 600.34 | 1957 | 0 | **no feasible point, not decided** |
| (c1) k=55, cap 6 | 400 x, 401 rows | **1** | 240.36 | 1606 | 1695 (random obj.) | no feasible point — **although one exists, §5** |
| (c2) k=56, cap 7 | 400 x, 401 rows | **1** | 240.02 | 2421 | 1732 (random obj.) | no feasible point — **although one exists, §5** |
| **(d) k=50, cap 1** | 400 x, 401 rows | **2** | **25.61** / 6.99 | 34 (2nd run) | — | **PROVED: no 50-point blocking set** |
| q=3, k=10, cap 1 | 40 x | **2** | 0.51 | — | — | **PROVED infeasible** |
| q=3, k=11, cap 2 | 40 x | **0** | 0.36 | — | — | **11-point blocking set found & verified** |
| q=5, k=28, cap 3 | 156 x | 1 | 120.02 | — | — | not decided |
| two-pencil (collinear) k=54 | 106 x | **2** | 0.34 | — | — | **PROVED infeasible** |
| two-pencil (collinear) k=55 | 106 x | **0** | 0.38 | — | — | **55-point blocking set found** |
| two-pencil (non-collinear) k=54 | 106 x | **2** | 0.62 | — | — | **PROVED infeasible** |
| two-pencil (non-collinear) k=55 | 106 x | **2** | 0.52 | — | — | **PROVED infeasible** (56 needed) |

No integer solution was produced by any 400-variable run, so there is no feasible
set to verify for k = 53, 54, 55, 56 at full scale; the only full-scale decision
obtained is the **negative control k = 50 (status 2, 25.6 s)**.

## 5. Independent feasibility certificates for the k = 55 and k = 56 models

Because HiGHS could not find solutions that are known to exist, the two positive
controls are certified *without* the solver (`check_witness.py`,
`witness_certificates.json`):

| set | size | line histogram | max load | model feasible |
|---|---|---|---|---|
| published 55-point witness, re-verified here | 55 | {1: 385, 3: 7, 4: 7, 6: 1} | **6 = 55−49** | k=55, cap 6: **all rows satisfied** |
| pencil `perp(0) \ {0}` | 56 | {1: 392, 7: 8} | **7 = 56−49** | k=56, cap 7: **all rows satisfied** |

Both are transported by a random product of symplectic transvections until point 0
is in the image (transvections preserve B, hence points, lines and every line
intersection), so the transported sets satisfy `x₀ = 1` as well. Every row of the
respective model (cover, cap, Σx = k, x₀ = 1) is then checked one by one:
`MODEL_FEASIBLE = true` for both.

Two conclusions: (i) the encoding is **correct** — it accepts the known 55- and
56-point blocking sets, and it is tight, since both caps are *attained*
(6 = 55−49 and 7 = 56−49, so the spread cut cannot be lowered); (ii) HiGHS fails
to find a feasible point at 400 variables even when one provably exists, so a
status-1 timeout at k = 53/54 carries **no** information about existence.

## 6. Verdict

* **k = 53: UNDECIDED.** HiGHS status 1 (time limit, 600 s, 3558 nodes), no
  feasible set, no dual progress. Not evidence of infeasibility.
* **k = 54: UNDECIDED.** HiGHS status 1 (600 s, 1957 nodes), same.
* **k = 50 (negative control): DECIDED, infeasible in 25.6 s (status 2).** At full
  scale this reproduces "W(3,7) has no ovoid" — the encoding plus the spread cut
  *can* prove infeasibility when the cap is tight.
* **k = 55, k = 56 (positive controls): models feasible, certified by explicit
  transported witnesses** (§5); HiGHS itself failed to find them in 240 s.
* **Supplementary (heuristic, not a proof):** in the exact "T ∪ E" reformulation of
  §7, tabu search over the 8⁵⁰ spread transversals never gets below **35** missed
  non-spread lines (3 independent restarts, all 35), while k = 53 needs ≤ 21 and
  k = 54 needs ≤ 28. So the one-point-per-class part alone already fails, by a
  margin of 7 lines, with no sign of a better transversal being reachable.
* Encoding validated on the same cut at small scale: q = 3 reproduces τ = 11
  (infeasible at k=10, feasible at k=11), and at q = 7 the two-pencil subproblem is
  decided exactly (54 infeasible / 55 feasible for a collinear pair; 54 and 55
  infeasible for a non-collinear pair).

**τ(W(3,7)) remains in {53, 54, 55}.** This experiment adds no evidence either way
for 53/54; it does add a hard structural explanation of why this ILP family cannot
do it (the fractional blocking set (1/8)·1, §3), and a proof that the spread cut
is tight at k = 55 and k = 56.

## 7. Derived structural fact (exact, and the natural next attack)

From the spread cut alone: if C is a blocking set with |C| = k ≤ 53 and
S = {L₁..L₅₀} is *any* spread, then `Σ_i |C∩L_i| = k` with each term ≥ 1 and
≤ k−49, so with `T` = one representative of C on each spread line and
`E = C \ T`:

> **C = T ∪ E, |T| = 50, |E| = k − 50** (so |E| = 3 at k=53 and 4 at k=54),
> and C is blocking **iff every one of the 350 non-spread lines meets T ∪ E**.

Spread lines are covered automatically, and the per-line cap on non-spread lines is
then *automatic* too (a non-spread line meets each class at most once, so
|C∩L| ≤ 1 + |E| ≤ 4 resp. 5). So at k = 53/54 the whole problem is: pick one point
per class such that the missed lines are coverable by 3 (resp. 4) points, i.e. the
missed set must lie in the union of 3 (resp. 4) pencils (≤ 21 resp. 28 lines).

`spread_search.py` implements tabu search on the 50 representatives with an exact
m-point max-coverage test for the missed set. Two smoke runs were made (**heuristic
only, not exhaustive**):

| m | k | restarts × iterations | min number of non-spread lines missed by T | coverable by m points |
|---|---|---|---|---|
| 3 | 53 | 3 × ~6900 | **35** (all three restarts) | no (35 > 21) |
| 3 | 53 | 1 × 3448 (first smoke run) | 35 | no |

Since 35 > 28 as well, the same heuristic conclusion covers **k = 54** (m = 4,
which needs the missed set to fit in 4 pencils, ≤ 28 lines). A random transversal
misses ≈ 350·(7/8)⁸ ≈ 120 lines; the search drives this to 35 and stops there from
every start. This is *not* a proof (the space of transversals is 8⁵⁰), but it is the
strongest evidence this experiment produced against k = 53/54, and it says the
obstruction is already at the level of "one point per spread class": no transversal
found gets within even 4 pencils of blocking.

## 8. Files

| file | role |
|---|---|
| `w37geom.py` | builds W(3,7) from coordinates, verifies srg/λ/μ, finds a spread, checks point-transitivity; writes `geom.npz`, `verify.json` |
| `wqgeom.py` | same for q = 3, 5; writes `geom_q3.npz`, `geom_q5.npz`, `verify_q35.json` |
| `ilp_blocking.py` | the MILP (fix/min form, cap, profile, x₀, two-pencil restriction), verifies any solution found |
| `lp_diagnostics.py` | LP relaxation: feasibility at every k, LP bound 50 for every cap; `lp_diagnostics.json` |
| `check_witness.py` | feasibility certificates for the k=55 / k=56 models; `witness_certificates.json` |
| `spread_search.py` | (not run to completion) tabu search over spread transversals + exact m-point cover test |
| `res_*.json` | one file per run: status, seconds, nodes, dual bound, point set + verification |
| `log_k50.txt`, `log_k55.txt`, `log_k56.txt` | raw HiGHS logs (node counts, dual bounds) |

Reproduce: `python w37geom.py; python wqgeom.py 3 5; python lp_diagnostics.py;
python ilp_blocking.py --k 53 --cap 4 --profile 1 --time-limit 600 --out res_k53_profile.json`
(etc.), `python check_witness.py`. No compiled binaries, no `__pycache__`.
