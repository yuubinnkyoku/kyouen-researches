# Round27 / task-125 report — direct HiGHS MILP on the fixed-Y0 residual

Scratch-only deliverable under gitignored `scratch/y0-highs-round27/`; no tracked edits, no commits, no files written outside this new scratch directory. Complete raw records: `runs/*.json`; raw HiGHS console logs: `logs/*.log` (+ `.err`, stderr only contains SciPy `RuntimeWarning: Unrecognized options ... passed verbatim` for explicit auxiliary HiGHS options); machine-readable aggregate: `results_summary.json`; run table: `table.md`.

## Headline

**No E0 witness and no infeasibility proof. 12 bounded direct-HiGHS MILP runs (including 11 production runs; max 600s each) all ended scipy status=1 (time limit) with no feasible incumbent; fixed-Y0 residual remains open. Optional auxiliary elastic-slack run returned a positive-slack incumbent (fun=62.000000000000114), which is NOT an E0 witness.**

Every direct run was stopped by its `time_limit` with **no feasible incumbent** (`raw_x` absent, HiGHS primal bound `inf`). This is a bounded negative search result only: **no E0 witness and no proof of nonexistence**; the fixed-Y0 residual remains open. Do not cite these timeouts as evidence of infeasibility.

An optional auxiliary elastic-slack run (different feasible set and objective, see below) did return positive-objective incumbents; the best recorded is `fun=62`. That is only a near-solution with nonzero slack (not a 2-cover, not an E0 witness) and does not change the conclusion above.

## 1. Solver engine and API check

* Environment: Python 3.12 on Windows; NumPy 2.5.1; SciPy 1.18.0; platform `Windows`.
* **HiGHS version actually embedded in SciPy 1.18.0: 1.12.0, githash `4f96ee8`** (queried from `scipy.optimize._highspy._core.HIGHS_VERSION_MAJOR/MINOR/PATCH` = 1.12.0 and `_Highs().version()` / `_Highs().githash()`; HiGHS banner in every raw log confirms `Running HiGHS 1.12.0 (git hash: 4f96ee8)`). In SciPy 1.18 the old `scipy.optimize._highs` module is gone; the binding lives under `scipy.optimize._highspy` (`_core`, `_highs_wrapper`, `_highs_options`).
* Entry point used for every solve: **`scipy.optimize.milp`**. Signature `milp(c, *, integrality=None, bounds=None, constraints=None, options=None)`; it minimizes `c^T x` subject to `lb <= A x <= ub`, variable bounds, and integrality. Recognized `options` in this SciPy: `disp`, `node_limit`, `presolve`, `time_limit`, `mip_rel_gap`. Any other HiGHS option is passed verbatim to HiGHS, with a SciPy `RuntimeWarning` (used only for explicitly marked auxiliary variants: `random_seed`, `mip_heuristic_effort`, `mip_heuristic_run_shifting`, `mip_heuristic_run_zi_round`, `threads`, `parallel`). The primary `zero_600s` run uses only recognized SciPy options.
* SciPy status codes are `0` optimal, `1` iteration/time/node limit, `2` infeasible, `3` unbounded, `4` other. `scipy.optimize.milp` returns an `OptimizeResult` with `status`, `success`, `message`, `x`, `fun`, `mip_node_count`, `mip_gap`, `mip_dual_bound`. **API caveat verified in `scipy/optimize/_highspy/_highs_wrapper.py`:** on a MIP timeout with no primal incumbent (`info.objective_function_value == kHighsInf`), the wrapper returns only status/message/nit fields, so SciPy reports `x=None`, `fun=None`, `mip_node_count=None`, `mip_gap=None`, `mip_dual_bound=None`. Raw HiGHS log nodes/bounds are therefore quoted separately from `logs/*.log`. Whenever an incumbent exists, SciPy does return `x`, `fun` and the three MIP fields (as in the elastic auxiliary run).
* Warm start: `scipy.optimize.milp` exposes no `x0`/MIP-start argument; none was used for direct runs. All models are bounded (`0<=x<=1`, finite rows).

## 2. Inputs, model and exact equivalence

* Geometry is rebuilt read-only from tracked `research/experiments/w37-frame-pgl-orbit-20261225/input/frame_data.txt` (SHA256 `a57a77737ab2879be58b59c60b412147a3c6251455b875c28127b8c144087c10`) by a scratch copy of the round25 validator `geom.py` (SHA256 `07bbe155d54718cb7c238a3b1ebdbb720eaee41ea5ca1834b0cfd3502eba2826`). `geom.Geom` asserts 400 points, 400 original lines, Y0 = 100 lines, 300 free lines, each line 8 distinct points, each point on 6 free lines, pairwise free lines share at most one point, and **Y0 loads every point exactly 2**. The rebuild is cross-checked against tracked round26 `input_free300.txt` (SHA256 `c1fed7cc62b4c363c5a0dc399f84ecf1595e371e1519653fb433314c5ff1fabe`): all 300 line point-lists and derived 400x6 point incidence are identical. `validate_result.py` re-verifies Y0 loads all 2 directly from `orig_lines`.
* **Variables:** `x_l in {0,1}` for each of the 300 free lines (local free ids 0..299, in natural free order = ascending original line id outside Y0). No Y0 variable exists, so any selected line is automatically disjoint from Y0.
* **Constraints:** exactly **400 point-coverage equalities**, one per point `p=0..399`: `sum_{l : p in L_l} x_l = 2`.
* **Matrix A (400 x 300):** `nnz = 2400` (=400*6), every row has 6 entries all `+1`, every column has 8 entries all `+1` (each free line lies on 8 points), CSC sorted, verified. Cross-check against the tracked export passed. No extra rows were added (0 extra rows); the cardinality `sum_l x_l = 100` is implied by summing all 400 rows: `8 * sum_l x_l = 400*2 = 800`. `scipy.optimize.LinearConstraint(A, lb=2, ub=2)` with sparse `csc_array`; `Bounds(0,1)`; `integrality=1` for all 300 variables.
* **Rank nuance:** real SVD of A gives **rank 225, nullity 75** (sigma_max=6.928203, smallest nonzero singular value above 1e-8: 1.228590, largest singular value below 1e-8: 3.21e-15). Thus the LP feasible set is a 75-dimensional slice of the cube, not a singleton; the uniform point x=1/3 is feasible, but the LP feasible/optimal set is not unique.
* **Exact equivalence.** A binary x satisfies all 400 equalities iff Z = {free line l : x_l=1} covers each point exactly twice. Then 8|Z| = sum_p load_p = 800, so |Z|=100 automatically. Z is disjoint from Y0 and has energy E = sum_p(load_p-2)^2 = 0, pair count I = sum_p C(load_p,2) = 400. Conversely every E0 fixed-Y0 residual 2-cover among the free lines yields such an x. The MILP feasibility problem is therefore exactly the target residual; no relaxation or objective approximation is involved in the direct model.

## 3. LP relaxation probes (HiGHS via `scipy.optimize.linprog`, method=`highs`)

Same A, `A_eq x = 2`, `0 <= x <= 1`, only objective changed. These are continuous LP relaxations, not integer solutions.

| objective c | LP status | optimal fun | nit | x_min | x_max | mean x / sum x | max \|Ax-2\| | #x<0.01 | #x>0.99 | #fractional (0.01..0.99) | integral? |
|---|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---|
| zero (feasibility) | 0 / Optimization terminated successfully. | 0 | 575 | 0 | 1 | 0.333333333333 / 100 | 1.02e-12 | 72 | 6 | 222 | False |
| ones = sum x_l | 0 / Optimization terminated successfully. | 100 | 1467 | 0 | 1 | 0.333333333333 / 100 | 2.51e-13 | 71 | 7 | 222 | False |
| weights1 deterministic 1..100 | 0 / Optimization terminated successfully. | 4083.36399352 | 1213 | 0 | 1 | 0.333333333333 / 100 | 8.44e-14 | 68 | 10 | 222 | False |

* Uniform average: every feasible real x has `sum_l x_l = 100` (sum all rows / 8), hence mean `1/3`. HiGHS `linprog` returned fractional vertices, not the uniform interior point: for c=0, 72 variables near 0, 6 near 1, **222 fractional**; c=ones likewise 222 fractional (mean 0.333333333333335, fun 100.0000000000006); weights1 222 fractional, LP optimum 4083.363993519648. This refines round23's statement that uniform x=1/3 attains LP value 400 (Q=0): the uniform point is feasible and optimal, but the optimum is not unique and solvers return other fractional feasible vertices. The continuous LP is feasible for all three, but every returned vertex is fractional; this is not an infeasibility proof and gives no bound on integer existence.

## 4. Direct MILP runs (the task's exact model)

Executable: `cover_milp.py --mode milp`. Every direct run uses the exact 300-binary/400-equality model above, `mip_rel_gap=0.0`, `presolve=True`, `time_limit` as listed, and only documented SciPy options unless noted. `wall` is measured around `scipy.optimize.milp`; HiGHS `Timing` is solver-reported. `zero_600s` is the primary canonical zero-objective feasibility run; the others are bounded robustness probes with deterministic simple objectives, seeds, or heuristic settings. There is no `x0`.

### 4.1 SciPy `OptimizeResult` fields actually returned

| tag | kind/objective | limit s | wall s | scipy status | success | fun | mip_node_count | mip_gap | mip_dual_bound | x returned |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---|
| elastic_420s | elastic-aux / slacks_L1_auxiliary | 420 | 420.454 | 1 | False | 62 | 10592 | 1 | 0 | yes |
| ones_540s | direct / ones | 540 | 540.412 | 1 | False | None | None | None | None | None |
| ones_heur_480s | direct / ones | 480 | 480.474 | 1 | False | None | None | None | None | None |
| ones_seed1_480s | direct / ones | 480 | 480.367 | 1 | False | None | None | None | None | None |
| smoke_zero_10s | direct / zero | 10 | 10.197 | 1 | False | None | None | None | None | None |
| weights1_540s | direct / weights1 | 540 | 540.268 | 1 | False | None | None | None | None | None |
| weights1_par4_420s | direct / weights1 | 420 | 420.306 | 1 | False | None | None | None | None | None |
| weights1_seed1_480s | direct / weights1 | 480 | 480.569 | 1 | False | None | None | None | None | None |
| zero_600s | direct / zero | 600 | 600.279 | 1 | False | None | None | None | None | None |
| zero_heur_480s | direct / zero | 480 | 480.446 | 1 | False | None | None | None | None | None |
| zero_par4_420s | direct / zero | 420 | 420.298 | 1 | False | None | None | None | None | None |
| zero_seed1_480s | direct / zero | 480 | 480.354 | 1 | False | None | None | None | None | None |
| zero_seed42_480s | direct / zero | 480 | 480.342 | 1 | False | None | None | None | None | None |

Exact SciPy messages (identical wording pattern for all bounded runs; raw JSON keeps each verbatim):

* `Time limit reached. (HiGHS Status 13: Time limit reached)` — elastic_420s
* `Time limit reached. (HiGHS Status 13: model_status is Time limit reached; primal_status is None)` — ones_540s, ones_heur_480s, ones_seed1_480s, smoke_zero_10s, weights1_540s, weights1_par4_420s, weights1_seed1_480s, zero_600s, zero_heur_480s, zero_par4_420s, zero_seed1_480s, zero_seed42_480s

For every direct run SciPy returned `fun=None, x=None, mip_node_count=None, mip_gap=None, mip_dual_bound=None` because of the timeout-without-incumbent wrapper behaviour documented in section 1. In particular `mip_node_count` etc. are **not** zero; they are unavailable through the SciPy wrapper in this case, and raw HiGHS logs below give the actual counts/bounds.

### 4.2 Raw HiGHS final solving reports parsed from `logs/*.log`

| tag | objective | HiGHS Status | Primal bound | Dual bound | Gap | Solution status | Nodes (log) | Leaves exploded % | restarts from root | symmetry generators | valid E0 |
|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---|
| elastic_420s | slacks_L1_auxiliary | Time limit reached | 62.0 | 0.0 | 100% | feasible | 10592 | 0.0 | 4 | 2 | False |
| ones_540s | ones | Time limit reached | inf | 100.000000001 | inf | - | 30789 | 14.51 | 2 | 2 | - |
| ones_heur_480s | ones | Time limit reached | inf | 100.000000004 | inf | - | 22889 | 5.59 | 2 | 2 | - |
| ones_seed1_480s | ones | Time limit reached | inf | 100.000000001 | inf | - | 25556 | 15.42 | 1 | 2 | - |
| smoke_zero_10s | zero | Time limit reached | inf | 0.0 | inf | - | 424 | 1.83 | 0 | 2 | - |
| weights1_540s | weights1 | Time limit reached | inf | 4249.0 | inf | - | 27189 | 26.52 | 1 | None | - |
| weights1_par4_420s | weights1 | Time limit reached | inf | 4229.0 | inf | - | 18959 | 26.52 | 1 | None | - |
| weights1_seed1_480s | weights1 | Time limit reached | inf | 4245.0 | inf | - | 23190 | 32.58 | 0 | None | - |
| zero_600s | zero | Time limit reached | inf | 0.0 | inf | - | 43907 | 12.15 | 3 | 2 | - |
| zero_heur_480s | zero | Time limit reached | inf | 0.0 | inf | - | 26246 | 14.01 | 2 | 2 | - |
| zero_par4_420s | zero | Time limit reached | inf | 0.0 | inf | - | 28554 | 12.43 | 3 | 2 | - |
| zero_seed1_480s | zero | Time limit reached | inf | 0.0 | inf | - | 32007 | 19.84 | 2 | 2 | - |
| zero_seed42_480s | zero | Time limit reached | inf | 0.0 | inf | - | 32093 | 22.9 | 2 | 2 | - |

Key observations from the logs: presolve leaves the matrix unchanged (`400 rows, 300 cols, 2400 nonzeros ... Not reduced`); HiGHS symmetry detection appears in the c=zero/c=ones/elastic logs, completing instantly and reporting **2 generators** on each solve/restart, while the weights1 logs contain no symmetry-detection line (`None` in the table). All direct runs end with `Status = Time limit reached`, `Primal bound = inf` (no incumbent), `Solution status = -`; no direct run returned any `raw_x`. `mip_dual_bound` on timeout corresponds to the logged Dual bound (`0` for c=zero, about `100` for c=ones, and cut/LP bounds 4229.0–4249.0 for weights1), but with primal `inf` the gap is `inf` and nothing is proved. The raw log files preserve the full progress history.

### 4.3 Optional auxiliary elastic L1-slack variant (`elastic_milp.py`) — NOT a direct equality proof

Model: 300 binary x_l, plus 800 continuous nonnegative slacks `s+_p, s-_p`; 400 equalities `sum_{l thru p} x_l + s+_p - s-_p = 2`; objective `min sum_p (s+_p + s-_p)` = `sum_p |load_p-2|` at binary x. This is a *relaxation* of feasibility: every binary x is feasible with finite slack, and a positive objective only says the incumbent is a near-solution. Objective 0 with all loads 2 would be a valid E0 witness; nothing else is. `weights`/other direct objective runs are not elastic.

* tag `elastic_420s`: limit 420s, wall 420.454s, scipy status `1` (`Time limit reached. (HiGHS Status 13: Time limit reached)`), success `False`; **fun=62**, mip_node_count=10592, mip_gap=1, mip_dual_bound=0; raw log Status `Time limit reached`, Primal bound `62.0`, Dual bound `0.0`, Nodes `10592`. `raw_x` was returned (validated below); slacks sums {'sum_s_plus': 27.000000000000234, 'sum_s_minus': 34.99999999999987, 'max_abs_slack': 1.000000000000024}; huge_valid_E0=False.
* Independent validation of its x: binary=True, chosen_count=101, loads min/max=1/3, load histogram={'1': 27, '2': 338, '3': 35}, E=62, valid_E0_2cover=False. This is a near-solution only (nonzero defects/slacks), **not** a 2-cover and **not** an E0 witness.
* The elastic run was bounded at 420s and is reported as exploratory auxiliary evidence, not as part of the direct-model no-proof conclusion.

## 5. Validation protocol and what can/cannot be validated

* There is no direct-run `raw_x` to validate: no feasible candidate was produced. `validate_result.py runs --out validation_independent.json` records `has_raw_x=false` for every direct JSON; for the elastic auxiliary JSON it independently recomputes its binary x from raw original-line data and confirms `valid_E0_2cover=false` (positive slack near-solution, not a witness). Its raw x values lie within 2.5e-14 of 0/1 (min -2.41e-14, max 1.0000000000000062), so rounding gives 101 selected free lines, disjoint from Y0, with loads histogram {1:27, 2:338, 3:35}; the 27 deficits and 35 excesses are absorbed by slacks (sum s+=27, sum s-=35, objective62).
* The validator independently rebuilds geometry, asserts Y0 loads every point exactly 2, recomputes loads of any candidate from `g.orig_lines`/`g.free_to_orig`, checks binary values within 1e-6, chosen count 100, loads exactly two at all 400 points, zero intersection with Y0 original ids, E=0, I=400. It agrees with the runner's validation block for elastic `raw_x`; no E0 witness exists here.
* Solver infeasibility certificate: none reported. Had a direct run returned scipy status 2, we would report it as a HiGHS 1.12.0 solver assertion after presolve/branch-and-bound (with raw message and final Dual bound), not as an independently checked certificate: SciPy/HiGHS output here includes no DRAT proof, Farkas ray or MIP infeasibility certificate that this experiment verified. All actual runs timed out, so that caveat is moot for the outcome but retained in `results_summary.json` logic. Conversely, a timeout is not a proof of infeasibility.

## 6. Totals and honest interpretation

* Direct runs: 12 total including the 10 s smoke, 11 production runs. Time limits: [420.0, 480.0, 540.0, 600.0] s each; nominal sum of production time limits = 5400.0 s. Max direct wall = 600.28 s. Effective CPU parallelism: each launched HiGHS process used about one core (e.g. CPU-time/wall ~0.93; explicit `threads=4, parallel=true` runs showed the same ~0.9 core and no speedup), so total compute is roughly the sum of walls, not that times cores. Raw `elastic_auxiliary` wall is additional (420.45 s).
* Direct objective breakdown: zero=5, ones=3, weights1=3 (production runs). Direct runs with an incumbent: **0**; valid E0 witnesses: **0**; direct scipy status counts: status1(timeout)=12, status0(optimal)=0, status2(infeasible)=0.
* Best leaf exploration among direct runs is `weights1_*` (~30% in 540 s / ~32% in 480 s logs), but percentage complete in the HiGHS tree is only its own heuristic search progress; no run came close to exhausting the tree, and HiGHS never produced an integer feasible point on the exact equality model in these budgets. c=zero is highly degenerate (every feasible integer point is optimal); simple c=ones (also constant 100 on all integer feasible points) and deterministic random integer weights did not yield an incumbent either. Default `mip_heuristic_effort=0.05`, feasibility-pump/RENS/RINS/root-reduced-cost/feasibility-jump were active; explicit higher effort 0.3 + shifting + ZI round and seeds 1/42 also produced no incumbent. Presolve made zero reductions. Symmetry detection was invoked in the c=zero/ones and elastic logs (2 generators); weights1 logs show none. We did not add lex-leader constraints.
* Because the direct model is pure feasibility with no incumbent, `scipy.optimize.milp` returned `None` MIP diagnostics rather than numeric ones; the raw HiGHS report is the authoritative record of nodes/dual bounds for these runs, and this API nuance is documented rather than concealed. No nonzero lower bound on E or cardinality is claimed; no exclusion of any 100-line subset or E class is claimed.
* **Bottom line:** direct HiGHS MILP on 300 binaries / 400 exact-2 coverage equalities is a bounded negative result here: no E0 witness and no infeasibility proof within the timebox. The fixed-Y0 residual remains open. The only returned `raw_x` comes from the explicitly different elastic slack formulation and is a positive-slack near-solution (fun=62), not a cover.

## 7. Files and reproduction

All new files live in `scratch/y0-highs-round27/` (gitignored); no tracked edits or commits. Core files: `geom.py` (copied round25 validator), `cover_milp.py` (model builder, LP probes, direct MILP CLI, logs + validation), `elastic_milp.py` (optional auxiliary slack variant), `validate_result.py` (independent raw candidate validator), `summarize.py` (parses JSON+logs -> `results_summary.json`, `table.md`), `make_report.py` (this report + README), `model_summary.json`, `lp_zero.json`, `lp_ones.json`, `lp_weights1.json`, `runs/*.json`, `logs/*.log`, `logs/*.err`, `logs/pids.txt`, `validation_independent.json`, `table.md`, `results_summary.json`, `REPORT.md`, `README.md`.

```powershell
cd scratch/y0-highs-round27
python geom.py                               # GEOM OK 400 points 300 free lines; 6 free lines/point
python cover_milp.py --mode summary --out model_summary.json
python cover_milp.py --mode lp --objective zero --out lp_zero.json
python cover_milp.py --mode lp --objective ones --out lp_ones.json
python cover_milp.py --mode lp --objective weights1 --out lp_weights1.json
# primary canonical zero-objective direct feasibility run (foreground or Start-Process background):
python -u cover_milp.py --mode milp --objective zero --time 600 --mip-rel-gap 0 --disp --tag zero_600s --out runs/zero_600s.json *> logs/zero_600s.log
# other direct variants (see logs/pids.txt for exact commands / PIDs):
python -u cover_milp.py --mode milp --objective ones --time 540 --mip-rel-gap 0 --disp --tag ones_540s --out runs/ones_540s.json *> logs/ones_540s.log
python -u cover_milp.py --mode milp --objective weights1 --time 540 --mip-rel-gap 0 --disp --tag weights1_540s --out runs/weights1_540s.json *> logs/weights1_540s.log
# optional auxiliary slack model:
python -u elastic_milp.py --time 420 --disp --tag elastic_420s --out runs/elastic_420s.json *> logs/elastic_420s.log
python validate_result.py runs --out validation_independent.json
python summarize.py
python make_report.py
```

Round27 scripts/tools indeed ran with Python 3.12.13, NumPy 2.5.1, SciPy 1.18.0 and embedded HiGHS 1.12.0. See `table.md` for the compact run table and `results_summary.json` for all raw numeric fields, hashes and exact messages.
