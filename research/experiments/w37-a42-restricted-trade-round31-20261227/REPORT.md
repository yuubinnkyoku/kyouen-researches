# Round 31 — restricted `a=42` S0-contained trades: explicit existence and full histogram scan

Worker: `a42-restricted31` (task-146). Scratch only: all new files are under `scratch/a42-restricted-round31/`; no commits, no tracked edits.

## 1. Verdict

**`a=42` restricted S0-contained equal-incidence partial-spread trades EXIST.** An explicit witness is given by the unique feasible `a=42` histogram `B={1,2,3,4,5,6}`, `m_s=1` for all `s`, i.e. seven `a`-values in every class `s in F7*`.

The existence is **constructive and solver-independent** (§6): for each `c in {0,2,5}`,
```
A_s(c) = { a in F49 : lambda(a) = c*s },   T = { t in F49 : lambda(t) != 0 },
lambda(x0 + x1 w) = x0 + x1 mod 7,
```
gives a restricted trade of size 42. The CP-SAT feasible witness is exactly the `c=2` member; the HiGHS feasible witness is exactly the `c=5` member; `c=0` is a third explicit distinct `A`-side. All three were reconstructed in tracked `W(3,7)` geometry and pass `common.verify` (§5, §6).

**Full histogram scan (all 462 positive histograms, both engines):** only the single `k=6` all-one histogram is feasible. The other **461 histograms are INFEASIBLE in both OR-Tools CP-SAT and HiGHS MILP**, with no `UNKNOWN`, no timeout and no disagreement.

Consequently, inside the inherited restricted model, K3534's lower bound `a>=42` is **attained**, and the minimum possible volume is exactly **42**. The open `a=42` case in K3534 is resolved positively. This is an explicit restricted extremal example; no orbit-novelty or classification claim is made beyond that.

## 2. Corrected `a=42` 0-1 model

Inherited K3527/K3530/K3534 reductions, with `F49=F7[w]/(w^2-3)` (`w^2=3`), `mu8={u:u^8=1}` (8 elements):
```
x[s,a] in {0,1}     for s in B, a in F49 \ s*mu8   (41 valid cells per class)
y[t]   in {0,1}     for t in F49*, y[0]=0
sum_a x[s,a] = 7*m_s  for every s in B
sum_t y[t]   = 42
for every t in F49*, u in mu8:  sum_{s in B} x[s, t-s*u] = y[t].      (E)
```
`x[s,a]=1` means `a in A_s`; `7*m_s` is the **class size** (not `m_s`); the forbidden cells are exactly nonsingularity `a not in s*mu8`; binary `x` encodes distinct `a`-values inside a class. The `t=0` equations are `sum_s x[s,-s*u]=0`; since `-1 in mu8`, every `-s*u` is in the forbidden `s*mu8` set, so these equations are identically `0=0` (asserted in code for every `s,u`).

`check_dimensions` asserts before every solve:
`sum_s 7*m_s = 7*sum_s m_s = 42 = sum_t y[t]`.
Thus the factor-7 bug from the earlier round30 history cannot occur here. The LHS of (E) is the multiplicity of `t` in `{a+s*u : s in B, a in A_s}`; equality to the fixed binary vector `y` is exactly the multiset identity (R). Any 0-1 solution is an exact restricted trade and conversely.

### Histogram exhaustion

All positive integer histograms on a nonempty `B subset F7*` with `sum m_s=6`:

| `k=|B|` | count | profiles |
|---|---:|---|
| 1 | 6 | `(6)` |
| 2 | 75 | 15 supports × 5 compositions `(5,1),(4,2),(3,3),(2,4),(1,5)` |
| 3 | 200 | 20 supports × 10 compositions of 6 into 3 positive parts |
| 4 | 150 | 15 supports × 10 compositions of 6 into 4 positive parts |
| 5 | 30 | 6 supports × 5 compositions of 6 into 5 positive parts |
| 6 | 1 | all ones |
| **total** | **462** | `6+75+200+150+30+1` |

The script enumerates these independently, asserts 462 distinct histograms and the exact count vector by `k`. Analytic K3530 excludes `k<=3`; we nevertheless passed all 462 through both solvers. Six `k=1` histograms have `m_s=6`, needing `7*6=42` distinct values in one class with only 41 nonsingular cells: they are infeasible by pigeonhole, and also returned infeasible by both solvers.

## 3. Full two-engine results

Configuration (`certificate.py`): OR-Tools CP-SAT 9.15.6755, exact integer, feasibility (no objective), `num_search_workers=1`, `random_seed=1`, `max_time_in_seconds=60`; SciPy 1.18.0 embedded HiGHS `scipy.optimize.milp`, binary integrality, `mip_rel_gap=0.0`, `presolve=True`, `time_limit=60`. The scan used 8 worker processes; the reported per-case wall times below are from that parallel run, so they include CPU contention.

| `k` | n | CP-SAT INFEASIBLE | CP-SAT OPTIMAL/FEASIBLE | HiGHS status 2 infeasible | HiGHS status 0 optimal | feasible indices |
|---:|---:|---:|---:|---:|---:|---|
| 1 | 6 | 6 | 0 | 6 | 0 | — |
| 2 | 75 | 75 | 0 | 75 | 0 | — |
| 3 | 200 | 200 | 0 | 200 | 0 | — |
| 4 | 150 | 150 | 0 | 150 | 0 | — |
| 5 | 30 | 30 | 0 | 30 | 0 | — |
| 6 | 1 | 0 | **1** | 0 | **1** | **461** |
| **total** | **462** | **461** | **1** | **461** | **1** | 1 |

* CP-SAT status counts: `{'INFEASIBLE': 461, 'OPTIMAL': 1}`.
* HiGHS status counts: `{'2': 461, '0': 1}` (`2 = model_status Infeasible`, `0 = Optimal`).
* `UNKNOWN`, time-limit, iteration-limit or other nonstandard statuses: **0**.
* Engine disagreements on feasibility: **0**. Model-level validation failures: **0**.
* Scan wall: all 462 completed in about 31.5 s; parent total including positive controls 41.64 s. Max per-case wall CP-SAT 0.703 s; HiGHS 5.951 s.
* Unique feasible histogram, index 461: `B={1,2,3,4,5,6}`, `m=(1,1,1,1,1,1)`, profile `[1,1,1,1,1,1]`.
  CP-SAT `OPTIMAL`: wall 0.396 s, 4882 branches, 40 conflicts, 294 Boolean vars, 391 rows, 42 selected `x`, 42 selected `y`.
  HiGHS status 0 (Optimal): wall 5.951 s, same 294 vars/391 rows, `max |x - round(x)| = 3.876e-13`, 42 selected `x`, 42 selected `y`.
  Both solutions pass exact integer model validation for all eight directions: class counts `7,7,7,7,7,7`; every selected `a` nonsingular; every `u` gives 42 distinct nonzero values equal to `T={t:y[t]=1}`; no zero hits.
* Standalone pilot (`probe.py`, one case, no parallel load) gave CP-SAT `OPTIMAL` 0.179 s and HiGHS status 0 3.309 s on the same histogram.

## 4. Explicit canonical witness

Files: `witness.json` (canonical CP-SAT trade with both sides and verification), `witness_lines.json`, `witness_hex.json`, `witness_hex.txt`; HiGHS alternative is embedded in `witness.json` and `witness_lines.json`; raw per-histogram solutions are in `certificate.json`.

### 4.1 CP-SAT `c=2` witness

`a=a0+a1 w`; histogram `m_s=1` for `s=1..6`; the selected pairs `(s, a)` are (also exactly `witness.json:A_side.selected_pairs`):

| `s` | `a` values (`a0+a1 w`) |
|---:|---|
| 1 | `(0,2) (1,1) (2,0) (3,6) (4,5) (5,4) (6,3)` |
| 2 | `(0,4) (1,3) (2,2) (3,1) (4,0) (5,6) (6,5)` |
| 3 | `(0,6) (1,5) (2,4) (3,3) (4,2) (5,1) (6,0)` |
| 4 | `(0,1) (1,0) (2,6) (3,5) (4,4) (5,3) (6,2)` |
| 5 | `(0,3) (1,2) (2,1) (3,0) (4,6) (5,5) (6,4)` |
| 6 | `(0,5) (1,4) (2,3) (3,2) (4,1) (5,0) (6,6)` |

These are precisely `A_s={a: a0+a1 = 2s mod 7}`. The `T`-side is the set of 42 nonzero elements with `t0+t1 != 0 mod 7`:
```
T = { (t0,t1) in F7^2 : t0+t1 != 0 }   (automatically T subset F49*).
```
`R={L_t:y=t x,t in T} subset S0`, with `L0,Linf not in R`.

Tracked `W(3,7)` line indices (0-based):
```
A (42): [66,75,84,86,95,104,108,117,128,137,146,148,159,168,170,179,190,199,210,212,221,230,232,241,254,272,274,283,292,301,305,314,316,334,343,345,356,358,367,376,385,396]
R (42): [67,77,80,90,93,103,106,116,129,139,142,152,155,165,175,178,191,201,204,214,224,227,237,240,253,273,276,286,289,299,302,312,322,335,338,348,351,361,371,374,384,397]
```
Hex bitmasks (bit `i`, `0<=i<400`, is tracked isotropic line `i`; integer `sum(1<<i)` printed as 100 zero-padded hex digits; round-trip decode checked):
```
A_hex=1002010080500280400014022010080500004002014020140080400805008014020100201100805008040000000000000000
R_hex=2001004802009004800401004802401200002001200900401200800480200900480200100480240120080000000000000000
```
The raw pair-to-line and `t`-to-line maps are in `witness.json`.

### 4.2 HiGHS `c=5` witness

HiGHS returned a **different** `A`-side with the **same** `R/T`:
`A_s={a: a0+a1 = 5s = -2s mod 7}` for all six `s`; its `A` indices are
```
[65,73,81,89,97,105,110,118,127,135,143,151,156,164,172,180,196,197,209,217,218,226,234,242,255,271,279,287,288,296,308,309,317,333,341,349,354,362,370,378,379,395]
```
(This is exactly the `c=5` member of the analytic family; its 42-line set is even disjoint from the CP-SAT `c=2` `A`-line set, so together they give 84 distinct `A` lines sharing the same 42 `R` lines. Exact maps are in `analytic_family.json` and `witness_validation.json`.)
`highs_A_hex` and `highs_R_hex` are in `witness_hex.txt`/`witness_hex.json`; `R_hex` is identical.

## 5. Geometry and trade verification

`witness_validate.py` rebuilds tracked `W(3,7)` via `wplane.build(7)` and loads the shared `common.get_geom()`; the two line orderings are asserted identical (400 points, 400 isotropic lines, 8 points/line). It reconstructs:

* `A`: for every selected `(s,a)`, the graph of `phi_{a,s}(x)=a x+s x^7`, mapped by the symplectic similitude `T(x,y)=((2x0,6x1),(y0,y1))` to a tracked isotropic line index;
* `R`: for every `t in T`, the S0-line `L_t: y=t x` to a tracked line index.

For **both** the CP-SAT witness and the HiGHS witness, all of the following pass (`witness_validation.json`, `common_verify_cpsat.json`, `common_verify_highs.json`):

| check | CP-SAT witness | HiGHS witness |
|---|---|---|
| A graph lines | 42 distinct tracked isotropic lines, 0 in S0 | 42 distinct, 0 in S0 |
| R lines | 42 distinct, subset S0, `L0` index 57 and `Linf` index 0 absent | same R lines, same exclusions |
| A and R line sets disjoint | true | true |
| A partial spread | true: 42×8=336 incidences on 336 distinct points, each once | true |
| R partial spread | true: 42×8=336 incidences on 336 distinct points, each once | true |
| support sets | equal, 336 points; 64 points uncovered | equal, 336 points |
| point-incidence vector on all 400 points | `incA == incR == 1` on 336 points, `0` on 64 | identical |
| incidence histogram | `{'0': 64, '1': 336}` | `{'0': 64, '1': 336}` |
| pairwise skewness on each side | checked directly from tracked point sets | checked directly |
| all 8 multiset equalities | exact integer validation passes | rounded HiGHS assignment passes exactly |
| shared `common.verify` | `ok=true`, `equal_incidence=true`, `partial_spread=true`, `disjoint=true` | same |
| `common.verify` extras | `n2=0`, all Gamma degrees 0, bipartite edges 336, component sizes `[[42,42]]`, `indecomposable=true` | same |

Note: `A` and `R` are disjoint as **line sets** (no common line); they cover the **same 336 points** once, which is exactly equal point incidence. The bipartite A–R intersection graph has 336 incidence edges and is one connected component on all 42+42 lines, so the explicit trade is indecomposable in the `common.verify` sense. `A` contains no S0 line (`b=s!=0` for every selected line).

Geometric meaning: `A` is a partial spread of 42 lines, `R` is a 42-line subfamily of `S0`, they share no line, and both cover exactly the same 336 points of `W(3,7)`; hence `(R,A)` is a restricted S0-contained trade of volume 42.

## 6. Analytic explicit family — existence independent of solvers

Let `lambda(x0+x1 w)=x0+x1 in F7`. Direct exact computation gives
```
lambda(mu8) = {1,3,4,6}.
```
Let `H=ker(lambda)={(t,-t):t in F7}` (size 7) and `T=F49\H` (the six nonzero `H`-cosets, size 42, all nonzero).
For `c in {0,2,5}` and `s in F7*`, define the full `H`-coset
```
A_s(c) = { a in F49 : lambda(a) = c s }     (size 7).
```
For every `u in mu8`, `c+lambda(u) != 0` because `c not in -lambda(mu8) = {6,4,3,1}`. Hence for fixed `u`,
```
lambda(a+s u) = c s + s lambda(u) = s(c+lambda(u)).
```
As `s` runs through `F7*`, `s(c+lambda(u))` runs through all of `F7*`; since `a -> a+s u` is a bijection of `F49`, `A_s(c)+s u` is the full `H`-coset with `lambda`-value `s(c+lambda(u))`, of size 7. The six `s` therefore produce all six nonzero `H`-cosets exactly once:
```
{ a + s u : s in F7*, a in A_s(c) } = T     for every u in mu8.       (R)
```
Nonsingularity: if `a=s u` with `u in mu8`, then `c s = lambda(a) = s lambda(u)`, so `c=lambda(u) in {1,3,4,6}`, impossible for `c in {0,2,5}`. Thus all `7*m_s=7` values per class are distinct, admissible (`a not in s mu8`) cells. For every nonzero `x in F49`, put `u=x^6 in mu8`; then `phi_{a,s}(x)=x(a+s u)` and (R) gives `{phi_{a,s}(x)}=x T={t x:t in T}`. For `x=0` both graphs pass through the origin only (no vertical point); equal point incidence on all projective points follows. Distinct values in (R) also imply any two graph lines are skew. Thus `A(c)` is a 42-line partial spread, line-disjoint from `R={L_t:t in T} subset S0`, with exactly the same point-incidence vector.

This is a direct construction of restricted trades at `a=42`, independent of any solver or floating-point arithmetic. `analytic_family.py` checks the set identity, all eight directions, nonsingularity and tracked geometry for all three `c in {0,2,5}`; it reports three distinct validated `A` line sets (`analytic_family.json`). Their line sets are exactly:
* `c=2`: the CP-SAT witness (`A_line_indices` in §4.1);
* `c=5`: the HiGHS witness;
* `c=0`: a third distinct `A`-side (not returned by the solvers), also `common.verify ok=true`.
The `R` set is the same for all three. We do not claim these three exhaust all `A`-sets for the feasible histogram.

## 7. Positive controls: relaxing directions to `u={1}`

On the same corrected model, keeping class sums `7*m_s`, `sum y=42`, binary `x,y`, forbidden cells and only the `u=1` row equations, both engines are feasible with exactly 42 selected `x` and 42 selected `y`, and the rounded assignments validate on the retained direction (`certificate.json:positive_controls`):

| profile | full 8-direction status | relaxed `u={1}` CP-SAT | relaxed `u={1}` HiGHS | selected `x` | validated on retained u |
|---|---|---|---|---:|---|
| `k6` all ones | **OPTIMAL / status 0** | OPTIMAL | status 0 | 42 | CP/HiGHS true |
| `k2`, `m=(3,3)` | INFEASIBLE / status 2 | OPTIMAL | status 0 | 42 | CP/HiGHS true |
| `k4`, `m=(3,1,1,1)` | INFEASIBLE / status 2 | OPTIMAL | status 0 | 42 | CP/HiGHS true |
| `k5`, `m=(2,1,1,1,1)` | INFEASIBLE / status 2 | OPTIMAL | status 0 | 42 | CP/HiGHS true |

The control shows the encoding is not trivially contradictory and that the full eight-direction coupling is what makes the other 461 histograms infeasible. The feasible k6 all-one case is feasible already with all eight directions (the actual witness).

## 8. Consequences, scope and limits

* **Existence:** `a=42` exists in the restricted standard-Desarguesian S0-contained partial-spread model; constructive analytic family plus two independent solver witnesses and tracked-geometry `common.verify`.
* **Minimum:** K3527 (`7|a`), K3530 (`a=7,14,21,28` impossible), K3534 (`a=35` impossible, corrected computational) gave `a>=42`; the explicit `a=42` trade attains the bound. Hence the minimum volume in this restricted model is exactly **42**. The lower bound below 42 still relies on the inherited K3534 computational exclusion for `a=35`; the `a=42` existence itself does not rely on any solver status.
* **All other `a=42` histograms:** 461/462 are infeasible in both engines. This part is computational (exact integer CP-SAT statuses and floating-point HiGHS MIP statuses with all feasible assignments rounded and validated); no DRAT/LRAT, rational Farkas, or Lean proof was emitted. HiGHS is a floating-point MIP solver, but for the feasible case its rounded witness passes exact checks with max integrality deviation `3.876e-13`; for infeasible cases both independent engines agree.
* **No overclaim:** This is a new explicit restricted extremal trade and resolves the first-possible `a=42` boundary in the repo's restricted model. We make no claim of orbit novelty/equivalence, no classification of all 42-line solutions, and no claim about `a>42`, other spreads/orbits, non-Desarguesian spreads, general/nonpartial trades, or the global minimum trade problem outside the restricted hypotheses. The `a=49` regime is outside the K3527 `L0,Linf not in R` theorem scope (restricted sizes considered are `a<=48`).
* No LP relaxation was needed or used; no solver timeout/unknown occurred.

## 9. Reproduction and artifacts

From repo root:
```
python scratch/a42-restricted-round31/certificate.py --workers 8 --time-limit 60
python scratch/a42-restricted-round31/witness_validate.py
python scratch/a42-restricted-round31/analytic_family.py
```
* `certificate.py` — self-contained corrected a42 0-1 model, 462-histogram enumeration, CP-SAT + HiGHS MILP, exact assignment validation, positive `u={1}` controls. Writes `certificate.json` and prints `certificate.out`.
* `certificate.json`, `certificate.out` — authoritative per-histogram raw results (462 entries), status counts, controls, verdict, timings.
* `witness_validate.py` — reconstructs all feasible witnesses as tracked W(3,7) lines, checks all geometry and runs shared `common.verify`; writes `witness_validation.json`, `witness.json`, `witness_lines.json`, `witness_hex.json`, `witness_hex.txt`, `common_verify_cpsat.json`, `common_verify_highs.json`, `witness_validate.out`.
* `analytic_family.py`, `analytic_family.json`, `analytic_family.out` — explicit `c in {0,2,5}` algebraic family, solver-independent checks and tracked-geometry verification.
* `results_summary.json` — compact machine-readable summary, artifact SHA-256 hashes.
* `common.py` — scratch copy of the shared round30 verifier helper (needed because its tracked copy resolves paths relative to its own tracked location); tracked original untouched.
* `probe.py`, `raw_k6_witness_probe.json`, `geom_validation_cpsat.json`, `geom_validation_highs.json` — early single-case exploratory probe/first validation; superseded by `certificate.json` and `witness_validation.json`.
* All scratch contents together are well under 100 MB. No tracked files were modified by this worker; pre-existing modifications in `git status` and other agents' directories were not touched.
