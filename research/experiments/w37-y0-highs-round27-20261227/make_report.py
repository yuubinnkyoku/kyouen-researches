#!/usr/bin/env python3
"""Generate REPORT.md and README.md from results_summary.json + table.md."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
s = json.loads((HERE / "results_summary.json").read_text())
runs = s["runs"]
tot = s["totals"]
direct = [r for r in runs if r["kind"] == "direct_exact_equality_feasibility"]
elastic = [r for r in runs if r["kind"] == "elastic_auxiliary_slack_L1"]
prod_direct = [r for r in direct if r["tag"] != "smoke_zero_10s"]
witnesses = [r for r in runs if (r.get("validation") or {}).get("valid_E0_2cover")]
infeas = [r for r in prod_direct if r["scipy_status"] == 2]
L = []
def w(x=""):
    L.append(x)

def fmt(v, nd=6):
    if v is None:
        return "None"
    if isinstance(v, float):
        if v == float("inf"):
            return "inf"
        return ("%." + str(nd) + "g") % v
    return str(v)

def raw_nodes(r):
    lr = r.get("highs_log") or {}
    v = lr.get("report_nodes")
    if v is None:
        v = (lr.get("last_progress") or {}).get("nodes")
    if isinstance(v, float) and v.is_integer():
        return int(v)
    return v

w("# Round27 / task-125 report — direct HiGHS MILP on the fixed-Y0 residual")
w()
w("Scratch-only deliverable under gitignored `scratch/y0-highs-round27/`; no tracked edits, no commits, no files written outside this new scratch directory. Complete raw records: `runs/*.json`; raw HiGHS console logs: `logs/*.log` (+ `.err`, stderr only contains SciPy `RuntimeWarning: Unrecognized options ... passed verbatim` for explicit auxiliary HiGHS options); machine-readable aggregate: `results_summary.json`; run table: `table.md`.")
w()
w("## Headline")
w()
w("**" + s["headline"] + "**")
w()
if witnesses:
    w("A valid E0 candidate was returned and independently validated; see Validation below. This is a HUGE positive result: it is a 100-line exact 2-cover of all 400 points using only free lines (disjoint from Y0), i.e. the fixed-Y0 residual is FEASIBLE.")
elif infeas:
    w("At least one direct MILP run returned SciPy status `2` (problem infeasible). See the exact solver status/message and the certificate caveat below. No E0 witness was returned in any run.")
else:
    w("Every direct run was stopped by its `time_limit` with **no feasible incumbent** (`raw_x` absent, HiGHS primal bound `inf`). This is a bounded negative search result only: **no E0 witness and no proof of nonexistence**; the fixed-Y0 residual remains open. Do not cite these timeouts as evidence of infeasibility.")
    if elastic:
        er = elastic[0]
        w()
        w("An optional auxiliary elastic-slack run (different feasible set and objective, see below) did return positive-objective incumbents; the best recorded is `fun=%s`. That is only a near-solution with nonzero slack (not a 2-cover, not an E0 witness) and does not change the conclusion above." % fmt(er.get("fun")))
w()
w("## 1. Solver engine and API check")
w()
h = s["solver"]["highs"]
w("* Environment: Python %s on Windows; NumPy %s; SciPy %s; platform `%s`." % (runs[0].get("python_version", "3.12"), s["solver"]["numpy"], s["solver"]["scipy"], runs[0].get("platform", "Windows")))
w("* **HiGHS version actually embedded in SciPy 1.18.0: %s, githash `%s`** (queried from `scipy.optimize._highspy._core.HIGHS_VERSION_MAJOR/MINOR/PATCH` = %s.%s.%s and `_Highs().version()` / `_Highs().githash()`; HiGHS banner in every raw log confirms `Running HiGHS 1.12.0 (git hash: 4f96ee8)`). In SciPy 1.18 the old `scipy.optimize._highs` module is gone; the binding lives under `scipy.optimize._highspy` (`_core`, `_highs_wrapper`, `_highs_options`)." % (h["version_string"], h["githash"], h["major"], h["minor"], h["patch"]))
w("* Entry point used for every solve: **`scipy.optimize.milp`**. Signature `milp(c, *, integrality=None, bounds=None, constraints=None, options=None)`; it minimizes `c^T x` subject to `lb <= A x <= ub`, variable bounds, and integrality. Recognized `options` in this SciPy: `disp`, `node_limit`, `presolve`, `time_limit`, `mip_rel_gap`. Any other HiGHS option is passed verbatim to HiGHS, with a SciPy `RuntimeWarning` (used only for explicitly marked auxiliary variants: `random_seed`, `mip_heuristic_effort`, `mip_heuristic_run_shifting`, `mip_heuristic_run_zi_round`, `threads`, `parallel`). The primary `zero_600s` run uses only recognized SciPy options.")
w("* SciPy status codes are `0` optimal, `1` iteration/time/node limit, `2` infeasible, `3` unbounded, `4` other. `scipy.optimize.milp` returns an `OptimizeResult` with `status`, `success`, `message`, `x`, `fun`, `mip_node_count`, `mip_gap`, `mip_dual_bound`. **API caveat verified in `scipy/optimize/_highspy/_highs_wrapper.py`:** on a MIP timeout with no primal incumbent (`info.objective_function_value == kHighsInf`), the wrapper returns only status/message/nit fields, so SciPy reports `x=None`, `fun=None`, `mip_node_count=None`, `mip_gap=None`, `mip_dual_bound=None`. Raw HiGHS log nodes/bounds are therefore quoted separately from `logs/*.log`. Whenever an incumbent exists, SciPy does return `x`, `fun` and the three MIP fields (as in the elastic auxiliary run).")
w("* Warm start: `scipy.optimize.milp` exposes no `x0`/MIP-start argument; none was used for direct runs. All models are bounded (`0<=x<=1`, finite rows).")
w()
w("## 2. Inputs, model and exact equivalence")
w()
inp = s["inputs"]; mod = s["model"]; rk = mod["rank_over_reals"]
w("* Geometry is rebuilt read-only from tracked `research/experiments/w37-frame-pgl-orbit-20261225/input/frame_data.txt` (SHA256 `%s`) by a scratch copy of the round25 validator `geom.py` (SHA256 `%s`). `geom.Geom` asserts 400 points, 400 original lines, Y0 = 100 lines, 300 free lines, each line 8 distinct points, each point on 6 free lines, pairwise free lines share at most one point, and **Y0 loads every point exactly 2**. The rebuild is cross-checked against tracked round26 `input_free300.txt` (SHA256 `%s`): all 300 line point-lists and derived 400x6 point incidence are identical. `validate_result.py` re-verifies Y0 loads all 2 directly from `orig_lines`." % (inp["frame_sha256"], inp["geom_py_sha256"], inp["round26_input_free300_sha256"]))
w("* **Variables:** `x_l in {0,1}` for each of the 300 free lines (local free ids 0..299, in natural free order = ascending original line id outside Y0). No Y0 variable exists, so any selected line is automatically disjoint from Y0.")
w("* **Constraints:** exactly **400 point-coverage equalities**, one per point `p=0..399`: `sum_{l : p in L_l} x_l = 2`.")
w("* **Matrix A (400 x 300):** `nnz = %d` (=400*6), every row has 6 entries all `+1`, every column has 8 entries all `+1` (each free line lies on 8 points), CSC sorted, verified. Cross-check against the tracked export passed. No extra rows were added (0 extra rows); the cardinality `sum_l x_l = 100` is implied by summing all 400 rows: `8 * sum_l x_l = 400*2 = 800`. `scipy.optimize.LinearConstraint(A, lb=2, ub=2)` with sparse `csc_array`; `Bounds(0,1)`; `integrality=1` for all 300 variables." % mod["matrix"]["nnz"])
w("* **Rank nuance:** real SVD of A gives **rank %d, nullity %d** (sigma_max=%.6f, smallest nonzero singular value above 1e-8: %.6f, largest singular value below 1e-8: %.2e). Thus the LP feasible set is a 75-dimensional slice of the cube, not a singleton; the uniform point x=1/3 is feasible, but the LP feasible/optimal set is not unique." % (rk["rank_svd"], rk["nullity"], rk["singular_max"], rk["smallest_nonzero_sv_above_1e-8"], rk["largest_sv_below_1e-8"]))
w("* **Exact equivalence.** A binary x satisfies all 400 equalities iff Z = {free line l : x_l=1} covers each point exactly twice. Then 8|Z| = sum_p load_p = 800, so |Z|=100 automatically. Z is disjoint from Y0 and has energy E = sum_p(load_p-2)^2 = 0, pair count I = sum_p C(load_p,2) = 400. Conversely every E0 fixed-Y0 residual 2-cover among the free lines yields such an x. The MILP feasibility problem is therefore exactly the target residual; no relaxation or objective approximation is involved in the direct model.")
w()
w("## 3. LP relaxation probes (HiGHS via `scipy.optimize.linprog`, method=`highs`)")
w()
w("Same A, `A_eq x = 2`, `0 <= x <= 1`, only objective changed. These are continuous LP relaxations, not integer solutions.")
w()
w("| objective c | LP status | optimal fun | nit | x_min | x_max | mean x / sum x | max \\|Ax-2\\| | #x<0.01 | #x>0.99 | #fractional (0.01..0.99) | integral? |")
w("|---|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---|")
for key, label in [("zero_objective", "zero (feasibility)"), ("ones_objective", "ones = sum x_l"), ("weights1_objective", "weights1 deterministic 1..100")]:
    d = s["lp_relaxation"].get(key)
    if not d:
        continue
    w("| %s | %s / %s | %.12g | %s | %.12g | %.12g | %.12g / %.12g | %.2e | %s | %s | %s | %s |" % (
        label, d["status"], d["message"].split("(")[0].strip(), d["fun"], d.get("nit"),
        d["x_min"], d["x_max"], d["x_mean"], d["x_sum"], d["max_load_residual"],
        d.get("num_x_below_0.01"), d.get("num_x_above_0.99"), d.get("num_fractional_0.01_0.99"), d.get("integral")))
w()
w("* Uniform average: every feasible real x has `sum_l x_l = 100` (sum all rows / 8), hence mean `1/3`. HiGHS `linprog` returned fractional vertices, not the uniform interior point: for c=0, 72 variables near 0, 6 near 1, **222 fractional**; c=ones likewise 222 fractional (mean 0.333333333333335, fun 100.0000000000006); weights1 222 fractional, LP optimum 4083.363993519648. This refines round23's statement that uniform x=1/3 attains LP value 400 (Q=0): the uniform point is feasible and optimal, but the optimum is not unique and solvers return other fractional feasible vertices. The continuous LP is feasible for all three, but every returned vertex is fractional; this is not an infeasibility proof and gives no bound on integer existence.")
w()
w("## 4. Direct MILP runs (the task's exact model)")
w()
w("Executable: `cover_milp.py --mode milp`. Every direct run uses the exact 300-binary/400-equality model above, `mip_rel_gap=0.0`, `presolve=True`, `time_limit` as listed, and only documented SciPy options unless noted. `wall` is measured around `scipy.optimize.milp`; HiGHS `Timing` is solver-reported. `zero_600s` is the primary canonical zero-objective feasibility run; the others are bounded robustness probes with deterministic simple objectives, seeds, or heuristic settings. There is no `x0`.")
w()
w("### 4.1 SciPy `OptimizeResult` fields actually returned")
w()
w("| tag | kind/objective | limit s | wall s | scipy status | success | fun | mip_node_count | mip_gap | mip_dual_bound | x returned |")
w("|---|---|---:|---:|---:|---|---:|---:|---:|---:|---|")
for r in runs:
    w("| %s | %s / %s | %s | %.3f | %s | %s | %s | %s | %s | %s | %s |" % (
        r["tag"], "elastic-aux" if r["kind"] == "elastic_auxiliary_slack_L1" else "direct",
        r["objective_name"], fmt(r["time_limit"]), r["wall_seconds"] or 0,
        r["scipy_status"], r["scipy_success"], fmt(r["fun"]),
        r["mip_node_count"] if r["mip_node_count"] is not None else "None",
        fmt(r["mip_gap"]), fmt(r["mip_dual_bound"]),
        "yes" if r["has_x"] else "None"))
w()
w("Exact SciPy messages (identical wording pattern for all bounded runs; raw JSON keeps each verbatim):")
w()
msgs = {}
for r in runs:
    msgs.setdefault(r["scipy_message"], []).append(r["tag"])
for m, tags in msgs.items():
    w("* `%s` — %s" % (m, ", ".join(tags)))
w()
w("For every direct run SciPy returned `fun=None, x=None, mip_node_count=None, mip_gap=None, mip_dual_bound=None` because of the timeout-without-incumbent wrapper behaviour documented in section 1. In particular `mip_node_count` etc. are **not** zero; they are unavailable through the SciPy wrapper in this case, and raw HiGHS logs below give the actual counts/bounds.")
w()
w("### 4.2 Raw HiGHS final solving reports parsed from `logs/*.log`")
w()
w("| tag | objective | HiGHS Status | Primal bound | Dual bound | Gap | Solution status | Nodes (log) | Leaves exploded % | restarts from root | symmetry generators | valid E0 |")
w("|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---|")
for r in runs:
    lr = r.get("highs_log") or {}
    lp = lr.get("last_progress") or {}
    valid = (r.get("validation") or {}).get("valid_E0_2cover", "-")
    w("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
        r["tag"], r["objective_name"], lr.get("report_status", "n/a"),
        lr.get("report_primal_bound", "n/a"), lr.get("report_dual_bound", "n/a"),
        lr.get("report_gap", "n/a"), lr.get("report_solution_status", "n/a"),
        raw_nodes(r) if raw_nodes(r) is not None else "n/a",
        lp.get("leaves_expl", "n/a"), lr.get("restarts_from_root", "n/a"),
        lr.get("symmetry_generators", "n/a"), valid))
w()
w("Key observations from the logs: presolve leaves the matrix unchanged (`400 rows, 300 cols, 2400 nonzeros ... Not reduced`); HiGHS symmetry detection appears in the c=zero/c=ones/elastic logs, completing instantly and reporting **2 generators** on each solve/restart, while the weights1 logs contain no symmetry-detection line (`None` in the table). All direct runs end with `Status = Time limit reached`, `Primal bound = inf` (no incumbent), `Solution status = -`; no direct run returned any `raw_x`. `mip_dual_bound` on timeout corresponds to the logged Dual bound (`0` for c=zero, about `100` for c=ones, and cut/LP bounds 4229.0–4249.0 for weights1), but with primal `inf` the gap is `inf` and nothing is proved. The raw log files preserve the full progress history.")
w()
if elastic:
    er = elastic[0]
    lr = er.get("highs_log") or {}
    lp = lr.get("last_progress") or {}
    val = er.get("validation") or {}
    w("### 4.3 Optional auxiliary elastic L1-slack variant (`elastic_milp.py`) — NOT a direct equality proof")
    w()
    w("Model: 300 binary x_l, plus 800 continuous nonnegative slacks `s+_p, s-_p`; 400 equalities `sum_{l thru p} x_l + s+_p - s-_p = 2`; objective `min sum_p (s+_p + s-_p)` = `sum_p |load_p-2|` at binary x. This is a *relaxation* of feasibility: every binary x is feasible with finite slack, and a positive objective only says the incumbent is a near-solution. Objective 0 with all loads 2 would be a valid E0 witness; nothing else is. `weights`/other direct objective runs are not elastic.")
    w()
    w("* tag `%s`: limit %ss, wall %.3fs, scipy status `%s` (`%s`), success `%s`; **fun=%s**, mip_node_count=%s, mip_gap=%s, mip_dual_bound=%s; raw log Status `%s`, Primal bound `%s`, Dual bound `%s`, Nodes `%s`. `raw_x` was returned (validated below); slacks sums %s; huge_valid_E0=%s." % (
        er["tag"], fmt(er["time_limit"]), er["wall_seconds"] or 0, er["scipy_status"], er["scipy_message"],
        er["scipy_success"], fmt(er["fun"]), er["mip_node_count"], fmt(er["mip_gap"]), fmt(er["mip_dual_bound"]),
        lr.get("report_status", "n/a"), lr.get("report_primal_bound", "n/a"), lr.get("report_dual_bound", "n/a"), raw_nodes(er),
        er.get("elastic_slack_sums"), (bool(val.get("valid_E0_2cover")))))
    w("* Independent validation of its x: binary=%s, chosen_count=%s, loads min/max=%s/%s, load histogram=%s, E=%s, valid_E0_2cover=%s. This is a near-solution only (nonzero defects/slacks), **not** a 2-cover and **not** an E0 witness." % (
        val.get("is_binary"), val.get("chosen_count"), val.get("point_loads_min"), val.get("point_loads_max"),
        val.get("point_loads_hist"), val.get("E_energy"), val.get("valid_E0_2cover")))
    w("* The elastic run was bounded at %ss and is reported as exploratory auxiliary evidence, not as part of the direct-model no-proof conclusion." % fmt(er["time_limit"]))
    w()
if witnesses:
    w("## 5. Witness validation")
    w()
    for r in witnesses:
        v = r["validation"]
        w("* **%s**: valid_E0_2cover=%s, is_binary=%s, max|x-round(x)|=%.3g, chosen_count=%s, chosen local ids=%s, chosen original ids=%s, hex400=%s, Y0 intersection=%s, loads min/max=%s/%s, histogram=%s, E=%s, I=%s." % (
            r["tag"], v["valid_E0_2cover"], v["is_binary"], v["max_abs_x_minus_round"], v["chosen_count"],
            v["chosen_local"], v["chosen_orig"], v["hex_400bit_big_endian"], v["Y0_intersection_chosen_orig"],
            v["point_loads_min"], v["point_loads_max"], v["point_loads_hist"], v["E_energy"], v["I_pairs"]))
    w()
    w("`validate_result.py runs/<witness>.json --out validation_independent.json` recomputes loads from the raw 400 original-line point lists and checks disjointness from tracked Y0 without using the runner's validation routine. HUGE: this is a concrete E0 witness; notify lead immediately and treat the fixed-Y0 residual as FEASIBLE (subject to independent audit).")
else:
    w("## 5. Validation protocol and what can/cannot be validated")
    w()
    w("* There is no direct-run `raw_x` to validate: no feasible candidate was produced. `validate_result.py runs --out validation_independent.json` records `has_raw_x=false` for every direct JSON; for the elastic auxiliary JSON it independently recomputes its binary x from raw original-line data and confirms `valid_E0_2cover=false` (positive slack near-solution, not a witness). Its raw x values lie within 2.5e-14 of 0/1 (min -2.41e-14, max 1.0000000000000062), so rounding gives 101 selected free lines, disjoint from Y0, with loads histogram {1:27, 2:338, 3:35}; the 27 deficits and 35 excesses are absorbed by slacks (sum s+=27, sum s-=35, objective62).")
    w("* The validator independently rebuilds geometry, asserts Y0 loads every point exactly 2, recomputes loads of any candidate from `g.orig_lines`/`g.free_to_orig`, checks binary values within 1e-6, chosen count 100, loads exactly two at all 400 points, zero intersection with Y0 original ids, E=0, I=400. It agrees with the runner's validation block for elastic `raw_x`; no E0 witness exists here.")
    w("* Solver infeasibility certificate: none reported. Had a direct run returned scipy status 2, we would report it as a HiGHS 1.12.0 solver assertion after presolve/branch-and-bound (with raw message and final Dual bound), not as an independently checked certificate: SciPy/HiGHS output here includes no DRAT proof, Farkas ray or MIP infeasibility certificate that this experiment verified. All actual runs timed out, so that caveat is moot for the outcome but retained in `results_summary.json` logic. Conversely, a timeout is not a proof of infeasibility.")
    w()
w("## 6. Totals and honest interpretation")
w()
w("* Direct runs: %d total including the 10 s smoke, %d production runs. Time limits: %s s each; nominal sum of production time limits = %s s. Max direct wall = %.2f s. Effective CPU parallelism: each launched HiGHS process used about one core (e.g. CPU-time/wall ~0.93; explicit `threads=4, parallel=true` runs showed the same ~0.9 core and no speedup), so total compute is roughly the sum of walls, not that times cores. Raw `elastic_auxiliary` wall is additional (%.2f s)." % (
    len(direct), len(prod_direct), tot["direct_production_time_limit_seconds_each"], tot["direct_production_time_limit_sum_seconds"],
    tot["max_direct_wall_seconds"] or 0, max([r["wall_seconds"] or 0 for r in elastic], default=0)))
w("* Direct objective breakdown: zero=%s, ones=%s, weights1=%s (production runs). Direct runs with an incumbent: **%s**; valid E0 witnesses: **%s**; direct scipy status counts: status1(timeout)=%s, status0(optimal)=%s, status2(infeasible)=%s." % (
    tot["direct_production_kinds"]["zero_objective"], tot["direct_production_kinds"]["ones_objective"], tot["direct_production_kinds"]["weights1_objective"],
    tot["num_direct_with_incumbent"], tot["num_valid_E0_witnesses"], tot["num_scipy_status_1_limit_direct"], tot["num_scipy_status_0_optimal_direct"], tot["num_scipy_status_2_infeasible_direct"]))
w("* Best leaf exploration among direct runs is `weights1_*` (~30% in 540 s / ~32% in 480 s logs), but percentage complete in the HiGHS tree is only its own heuristic search progress; no run came close to exhausting the tree, and HiGHS never produced an integer feasible point on the exact equality model in these budgets. c=zero is highly degenerate (every feasible integer point is optimal); simple c=ones (also constant 100 on all integer feasible points) and deterministic random integer weights did not yield an incumbent either. Default `mip_heuristic_effort=0.05`, feasibility-pump/RENS/RINS/root-reduced-cost/feasibility-jump were active; explicit higher effort 0.3 + shifting + ZI round and seeds 1/42 also produced no incumbent. Presolve made zero reductions. Symmetry detection was invoked in the c=zero/ones and elastic logs (2 generators); weights1 logs show none. We did not add lex-leader constraints.")
w("* Because the direct model is pure feasibility with no incumbent, `scipy.optimize.milp` returned `None` MIP diagnostics rather than numeric ones; the raw HiGHS report is the authoritative record of nodes/dual bounds for these runs, and this API nuance is documented rather than concealed. No nonzero lower bound on E or cardinality is claimed; no exclusion of any 100-line subset or E class is claimed.")
w("* **Bottom line:** direct HiGHS MILP on 300 binaries / 400 exact-2 coverage equalities is a bounded negative result here: no E0 witness and no infeasibility proof within the timebox. The fixed-Y0 residual remains open. The only returned `raw_x` comes from the explicitly different elastic slack formulation and is a positive-slack near-solution (fun=%s), not a cover." % (fmt(elastic[0].get("fun")) if elastic else "n/a"))
w()
w("## 7. Files and reproduction")
w()
w("All new files live in `scratch/y0-highs-round27/` (gitignored); no tracked edits or commits. Core files: `geom.py` (copied round25 validator), `cover_milp.py` (model builder, LP probes, direct MILP CLI, logs + validation), `elastic_milp.py` (optional auxiliary slack variant), `validate_result.py` (independent raw candidate validator), `summarize.py` (parses JSON+logs -> `results_summary.json`, `table.md`), `make_report.py` (this report + README), `model_summary.json`, `lp_zero.json`, `lp_ones.json`, `lp_weights1.json`, `runs/*.json`, `logs/*.log`, `logs/*.err`, `logs/pids.txt`, `validation_independent.json`, `table.md`, `results_summary.json`, `REPORT.md`, `README.md`.")
w()
w("```powershell")
w("cd scratch/y0-highs-round27")
w("python geom.py                               # GEOM OK 400 points 300 free lines; 6 free lines/point")
w("python cover_milp.py --mode summary --out model_summary.json")
w("python cover_milp.py --mode lp --objective zero --out lp_zero.json")
w("python cover_milp.py --mode lp --objective ones --out lp_ones.json")
w("python cover_milp.py --mode lp --objective weights1 --out lp_weights1.json")
w("# primary canonical zero-objective direct feasibility run (foreground or Start-Process background):")
w("python -u cover_milp.py --mode milp --objective zero --time 600 --mip-rel-gap 0 --disp --tag zero_600s --out runs/zero_600s.json *> logs/zero_600s.log")
w("# other direct variants (see logs/pids.txt for exact commands / PIDs):")
w("python -u cover_milp.py --mode milp --objective ones --time 540 --mip-rel-gap 0 --disp --tag ones_540s --out runs/ones_540s.json *> logs/ones_540s.log")
w("python -u cover_milp.py --mode milp --objective weights1 --time 540 --mip-rel-gap 0 --disp --tag weights1_540s --out runs/weights1_540s.json *> logs/weights1_540s.log")
w("# optional auxiliary slack model:")
w("python -u elastic_milp.py --time 420 --disp --tag elastic_420s --out runs/elastic_420s.json *> logs/elastic_420s.log")
w("python validate_result.py runs --out validation_independent.json")
w("python summarize.py")
w("python make_report.py")
w("```")
w()
w("Round27 scripts/tools indeed ran with Python 3.12.13, NumPy 2.5.1, SciPy 1.18.0 and embedded HiGHS 1.12.0. See `table.md` for the compact run table and `results_summary.json` for all raw numeric fields, hashes and exact messages.")
(HERE / "REPORT.md").write_text("\n".join(L) + "\n")

# README
R = []
R.append("# scratch/y0-highs-round27 — task-125 direct HiGHS MILP on the fixed-Y0 residual")
R.append("")
R.append("Scratch-only deliverable (gitignored; well under 100 MB); **no tracked edits, no commits**. Full evidence: [REPORT.md](REPORT.md); machine-readable: `results_summary.json`; compact table: `table.md`; raw per-run records/logs: `runs/`, `logs/`.")
R.append("")
R.append("## Result in brief")
R.append("")
R.append("* **" + s["headline"] + "**")
if witnesses:
    R.append("* HUGE: valid E0 witness returned. See REPORT section 5 and `raw_x`/validation; independently validated 100 binary free lines, all 400 point loads exactly 2, disjoint from Y0.")
elif infeas:
    R.append("* At least one direct run reported SciPy status=2 (infeasible); see REPORT for exact HiGHS message and certificate caveat (solver proof only, no independent certificate).")
else:
    R.append("* Direct model: 300 binary `x_l` (free lines 0..299), 400 exact-2 coverage equalities `sum_{l thru p} x_l = 2`, sparse 400x300 CSC with 2400 nonzeros (6 per row, 8 per column), zero objective for primary feasibility; rank(A)=225 over reals, nullity 75. Implied cardinality sum x =100; no extra rows. Exact equivalence to a 100-line E0 residual 2-cover disjoint from Y0.")
    R.append("* **%d direct production runs** (plus 10 s smoke): zero objective (primary 600 s + seeds+heuristic/parallel variants), ones objective (every feasible integer point has fun=100), deterministic integer weights 1..100; all bounded, all ended SciPy status `1` = time limit with **no incumbent** (`x=None`, `fun=None`, `mip_node_count/mip_gap/mip_dual_bound=None` from SciPy), raw HiGHS final `Status: Time limit reached`, `Primal bound inf`, `Solution status -`. Raw logs show nodes explored, dual bounds (`0`/`100`/cut-improved 4229–4249 for weights1), presolve made no reductions, symmetry detection appeared in zero/ones logs and found 2 generators (weights1 logs show none). No run exhausted the tree. Timeout is NOT an infeasibility proof; residual remains open." % len(prod_direct))
if elastic:
    er = elastic[0]
    R.append("* Optional auxiliary elastic L1-slack variant (`elastic_milp.py`, different feasible set: slacks allowed) returned positive-objective near-solution incumbents; best scipy `fun=%s`, which is NOT a 2-cover and NOT an E0 witness (validation valid_E0=false)." % fmt(er.get("fun")))
R.append("* LP relaxation: same A,b=2,0<=x<=1; mean x=1/3 (sum x=100 always), HiGHS returned fractional vertices with 222 fractional variables (c=zero: x_min 0, x_max1, 72 near0, 6 near1, objective0; c=ones objective100; weights1 LP optimum4083.364). Uniform 1/3 is feasible/optimal but not the unique LP solution.")
R.append("* Solver: SciPy %s, NumPy %s, embedded **HiGHS %s (githash %s)**; API/version and SciPy wrapper `None`-fields-on-timeout caveat documented in REPORT §1. All direct runs single-core in practice (CPU/wall ~0.93 even with threads=4 parallel=true request); nominal sum of direct production limits %s s." % (s["solver"]["scipy"], s["solver"]["numpy"], h["version_string"], h["githash"], tot["direct_production_time_limit_sum_seconds"]))
R.append("")
R.append("## Reproduce")
R.append("")
R.append("```powershell")
R.append("cd scratch/y0-highs-round27")
R.append("python geom.py && python cover_milp.py --mode summary --out model_summary.json")
R.append("python cover_milp.py --mode lp --objective zero --out lp_zero.json")
R.append("python -u cover_milp.py --mode milp --objective zero --time 600 --mip-rel-gap 0 --disp --tag zero_600s --out runs/zero_600s.json *> logs/zero_600s.log")
R.append("python validate_result.py runs --out validation_independent.json")
R.append("python summarize.py && python make_report.py")
R.append("```")
R.append("")
R.append("Artifacts: `REPORT.md`, `README.md`, `results_summary.json`, `table.md`, `model_summary.json`, `lp_zero.json`, `lp_ones.json`, `lp_weights1.json`, `validation_independent.json`, `runs/*.json` (%d records: 1 smoke + %d production direct + %d elastic auxiliary), `logs/*.log`/`.err`, `logs/pids.txt`, scripts `geom.py`, `cover_milp.py`, `elastic_milp.py`, `validate_result.py`, `summarize.py`, `make_report.py`." % (len(runs), len(prod_direct), len(elastic)))
R.append("")
(HERE / "README.md").write_text("\n".join(R))
print("WROTE REPORT.md (%d lines) README.md" % len(L))
