#!/usr/bin/env python3
"""Aggregate all round27 HiGHS MILP runs, parse raw HiGHS logs, write
results_summary.json and table.md. No claims beyond what the logs/JSON say."""
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUNS = HERE / "runs"
LOGS = HERE / "logs"
sys.path.insert(0, str(HERE))
from geom import Geom, NP, NFREE, NL, NY0  # noqa: E402
from cover_milp import highs_version, build, rank_info  # noqa: E402


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def parse_highs_log(path):
    """Extract final HiGHS solving report + salient progress facts from raw log."""
    if not path.exists():
        return None
    txt = path.read_text(errors="replace")
    lines = txt.splitlines()
    out = {
        "log_bytes": path.stat().st_size,
        "log_lines": len(lines),
        "has_solving_report": False,
        "restarts_from_root": txt.count("Restarting search from the root node"),
        "symmetry_generators": None,
        "lines_with_primal_bound_not_inf": 0,
        "solving_report": {},
        "last_progress_line": None,
    }
    m = re.search(r"Found (\d+) generator\(s\)", txt)
    if m:
        out["symmetry_generators"] = int(m.group(1))
    if "Symmetry detection completed" in txt:
        out["symmetry_detection_done"] = True
    for line in lines:
        if "inf" not in line and re.search(r"\s+\d+\s+\d+\s+\d+\s+\d+\.\d+%\s+", line):
            out["lines_with_primal_bound_not_inf"] += 1

    # progress table lines look like:
    #  "      8285      94      1441   7.28%   0               inf ... 105.2s"
    prog = re.compile(r"^\s*(\d+)\s+(\d+)\s+(\d+)\s+([\d.]+)%\s+(\S+)\s+(\S+)\s+(\S+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+([\d.]+)s\s*$")
    for line in lines:
        mm = prog.match(line)
        if mm:
            out["last_progress_line"] = line.strip()
            out["last_progress"] = {
                "nodes": int(mm.group(1)), "proc": int(mm.group(2)), "in_queue": int(mm.group(3)),
                "leaves_expl": float(mm.group(4)), "best_bound": mm.group(5),
                "best_sol": mm.group(6), "gap": mm.group(7), "cuts": int(mm.group(8)),
                "in_lp": int(mm.group(9)), "confl": int(mm.group(10)), "lp_iters": int(mm.group(11)),
                "time_s": float(mm.group(12)),
            }
    idx = None
    for i, line in enumerate(lines):
        if line.strip() == "Solving report":
            idx = i
    if idx is not None:
        out["has_solving_report"] = True
        block = {}
        for line in lines[idx + 1:]:
            mm = re.match(r"^\s{2}([A-Za-z][A-Za-z0-9 /-]*?)\s{2,}(.+?)\s*$", line)
            if mm:
                k = mm.group(1).strip()
                v = mm.group(2).strip()
                if k not in block:
                    block[k] = v
            elif line.strip() == "":
                continue
        # LP iteration detail lines indented heavily (no key); ignore
        out["solving_report"] = block
        def num(s):
            try:
                return float(s)
            except Exception:
                return None
        for k in ["Primal bound", "Dual bound", "Gap", "Timing", "Nodes", "Max sub-MIP depth",
                  "Repair LPs", "LP iterations", "P-D integral"]:
            if k in block:
                out["report_" + re.sub(r"[^A-Za-z0-9]+", "_", k).strip("_").lower()] = num(block[k]) if num(block[k]) is not None else block[k]
        if "Status" in block:
            out["report_status"] = block["Status"]
        if "Solution status" in block:
            out["report_solution_status"] = block["Solution status"]
    out["mentions_found_feasible"] = bool(re.search(r"(?i)(found (a )?feasible|feasible solution found|incumbent.*found)", txt))
    out["raw_log_tail"] = "\n".join(lines[-28:])
    return out


def main():
    g = Geom()
    A = build(g)
    rk = rank_info(A)
    runs = []
    for p in sorted(RUNS.glob("*.json")):
        d = json.loads(p.read_text())
        tag = d.get("tag", p.stem)
        logp = LOGS / (tag + ".log")
        lr = parse_highs_log(logp)
        sr = d.get("scipy_result") or {}
        val = d.get("validation")
        is_elastic = str(d.get("variant", "")).startswith("ELASTIC")
        rec = {
            "tag": tag,
            "kind": "elastic_auxiliary_slack_L1" if is_elastic else "direct_exact_equality_feasibility",
            "file": str(p.relative_to(HERE)),
            "log": str(logp.relative_to(HERE)) if logp.exists() else None,
            "objective_name": ("slacks_L1_auxiliary" if is_elastic else (d.get("objective") or {}).get("name")),
            "objective_description": d.get("model", {}).get("description") if is_elastic else (d.get("objective") or {}).get("description"),
            "elastic_incumbent_note": d.get("note") if is_elastic else None,
            "elastic_slack_sums": d.get("slack_sums") if is_elastic else None,
            "elastic_objective_recomputed": d.get("objective_recomputed") if is_elastic else None,
            "time_limit": (d.get("options") or {}).get("time_limit"),
            "options": d.get("options"),
            "wall_seconds": d.get("wall_seconds"),
            "scipy_status": sr.get("status"),
            "scipy_status_meaning": sr.get("status_meaning"),
            "scipy_success": sr.get("success"),
            "scipy_message": sr.get("message"),
            "fun": sr.get("fun"),
            "mip_node_count": sr.get("mip_node_count"),
            "mip_gap": sr.get("mip_gap"),
            "mip_dual_bound": sr.get("mip_dual_bound"),
            "has_x": sr.get("has_x"),
            "residual_max_abs_Ax_minus_2": d.get("residual_max_abs_Ax_minus_2"),
            "objective_recomputed": d.get("objective_recomputed"),
            "validation": None if not val else {
                k: val.get(k) for k in ["is_binary", "max_abs_x_minus_round", "chosen_count",
                                        "point_loads_min", "point_loads_max", "point_loads_hist",
                                        "disjoint_from_Y0", "E_energy", "I_pairs", "valid_E0_2cover",
                                        "hex_400bit_big_endian", "chosen_orig"]
            },
            "highs_log": lr,
        }
        runs.append(rec)
    witnesses = [r for r in runs if r.get("validation") and r["validation"].get("valid_E0_2cover")]
    infeasible_runs = [r for r in runs if r["scipy_status"] == 2 and r["kind"] != "elastic_auxiliary_slack_L1"]
    optimal_runs = [r for r in runs if r["scipy_status"] == 0 and r["kind"] != "elastic_auxiliary_slack_L1"]
    direct_runs = [r for r in runs if r["kind"] == "direct_exact_equality_feasibility"]
    elastic_runs = [r for r in runs if r["kind"] == "elastic_auxiliary_slack_L1"]
    direct_incumbents = [r for r in direct_runs if r["has_x"]]
    with_incumbent_any = [r for r in runs if r["has_x"]]
    time_cap_seconds = [r["time_limit"] for r in direct_runs if r["tag"] != "smoke_zero_10s"]
    elastic_time = [r["time_limit"] for r in elastic_runs if r["tag"] != "smoke_zero_10s"]
    summary = {
        "task": "task-125",
        "round": 27,
        "scratch": "scratch/y0-highs-round27",
        "headline": None,
        "solver": {
            "scipy": d.get("scipy_version") if runs else None,
            "numpy": d.get("numpy_version") if runs else None,
            "highs": highs_version(),
            "entry_point": "scipy.optimize.milp",
            "note": "HiGHS 1.12.0 embedded in scipy 1.18.0 _highspy/_core; queried runtime HIGHS_VERSION_* and _Highs().version()/githash().",
        },
        "inputs": {
            "geometry_rebuilt_from_tracked": "research/experiments/w37-frame-pgl-orbit-20261225/input/frame_data.txt",
            "frame_sha256": sha256(ROOT / "research/experiments/w37-frame-pgl-orbit-20261225/input/frame_data.txt"),
            "geom_py_sha256": sha256(HERE / "geom.py"),
            "round26_input_free300_sha256": sha256(ROOT / "research/experiments/w37-y0-orbital-round26-20261227/input_free300.txt"),
            "cross_check_input_free300": "300 lines x 8 points and derived 400x6 incidence equal geom.Geom; verified in cover_milp.build",
            "Y0": "100 tracked lines, every point loaded exactly 2 by Y0 (asserted in geom.Geom and validate_result.py)",
        },
        "model": {
            "vars": "300 binary x_l for local free lines l=0..299",
            "rows": "400 equalities sum_{l through p} x_l = 2, one per point p",
            "matrix": {"shape": [NP, NFREE], "nnz": int(A.nnz), "row_degree": 6, "col_degree": 8},
            "rank_over_reals": rk,
            "implied_cardinality": "sum over all rows / 8 gives sum_l x_l = 100; not added as separate row",
            "rounded_integrality": "scipy.optimize.milp integrality=1 for all 300; Bounds(0,1); LinearConstraint(A,lb=2,ub=2)",
            "meaning": "Z subset of free lines, |Z|=100, every point covered exactly twice by Z; disjoint from Y0 by construction of free lines. Since Y0 also loads 2, Z is an E=0 fixed-Y0 residual 2-cover (not Y0 union Z).",
        },
        "lp_relaxation": {},
        "runs": runs,
        "totals": {
            "num_runs_including_smoke": len(runs),
            "num_direct_runs_including_smoke": len(direct_runs),
            "num_direct_production_runs": len([r for r in direct_runs if r["tag"] != "smoke_zero_10s"]),
            "direct_production_time_limit_seconds_each": sorted(set(time_cap_seconds)),
            "direct_production_time_limit_sum_seconds": sum(time_cap_seconds),
            "direct_production_kinds": {
                "zero_objective": len([r for r in direct_runs if r["tag"] != "smoke_zero_10s" and r["objective_name"] == "zero"]),
                "ones_objective": len([r for r in direct_runs if r["tag"] != "smoke_zero_10s" and r["objective_name"] == "ones"]),
                "weights1_objective": len([r for r in direct_runs if r["tag"] != "smoke_zero_10s" and r["objective_name"] == "weights1"]),
            },
            "num_elastic_auxiliary_runs": len([r for r in elastic_runs if r["tag"] != "smoke_zero_10s"]),
            "elastic_time_limit_seconds_each": sorted(set(elastic_time)),
            "max_wall_seconds": max([r["wall_seconds"] or 0 for r in runs], default=None),
            "max_direct_wall_seconds": max([r["wall_seconds"] or 0 for r in direct_runs], default=None),
            "num_direct_with_incumbent": len(direct_incumbents),
            "num_any_with_x_returned": len(with_incumbent_any),
            "num_valid_E0_witnesses": len(witnesses),
            "num_scipy_status_0_optimal_direct": len(optimal_runs),
            "num_scipy_status_1_limit_direct": len([r for r in direct_runs if r["scipy_status"] == 1]),
            "num_scipy_status_2_infeasible_direct": len(infeasible_runs),
        },
        "conclusions": {
            "E0_witness_found": bool(witnesses),
            "infeasibility_proved_by_highs": bool(infeasible_runs) and not witnesses,
            "fixed_Y0_residual_status": None,
            "notes": [],
        },
        "artifacts": {},
    }
    for nm in ["model_summary.json", "lp_zero.json", "lp_ones.json", "lp_weights1.json"]:
        if (HERE / nm).exists():
            summary["artifacts"][nm] = sha256(HERE / nm)
    for nm, key in [("lp_zero.json", "zero_objective"), ("lp_ones.json", "ones_objective"),
                    ("lp_weights1.json", "weights1_objective")]:
        if (HERE / nm).exists():
            summary["lp_relaxation"][key] = json.loads((HERE / nm).read_text())

    if witnesses:
        summary["headline"] = ("E0 WITNESS FOUND by HiGHS MILP: %s. Validated independently: 100 binary free lines, "
                               "all 400 point loads exactly 2, disjoint from Y0." % ", ".join(w["tag"] for w in witnesses))
        summary["conclusions"]["fixed_Y0_residual_status"] = "FEASIBLE: E0 witness returned and validated"
        summary["conclusions"]["notes"].append("HUGE: a valid E0 fixed-Y0 residual 2-cover was found. See witness validation and raw_x.")
    elif infeasible_runs:
        summary["headline"] = ("HiGHS reported scipy status=2 (infeasible) in: %s. No E0 witness in any run. "
                               "Infeasibility is a HiGHS 1.12.0 solver claim (branch-and-bound/presolve), not an independently checked certificate."
                               % ", ".join(r["tag"] for r in infeasible_runs))
        summary["conclusions"]["fixed_Y0_residual_status"] = "HiGHS reports infeasible (certified by solver, no independent proof checked)"
        summary["conclusions"]["notes"].append("If status=2, report carefully: solver proof/certificate caveat; no DRAT/Farkas-style independently verified certificate.")
    else:
        elastic_note = ""
        if elastic_runs:
            er = elastic_runs[0]
            elastic_note = (" Optional auxiliary elastic-slack run returned a positive-slack incumbent (fun=%s), "
                            "which is NOT an E0 witness." % er.get("fun"))
        summary["headline"] = ("No E0 witness and no infeasibility proof. %d bounded direct-HiGHS MILP runs (including %d production runs; "
                               "max %.0fs each) all ended scipy status=1 (time limit) with no feasible incumbent; fixed-Y0 residual remains open.%s"
                               % (len(direct_runs), len([r for r in direct_runs if r["tag"] != "smoke_zero_10s"]),
                                  max(time_cap_seconds) if time_cap_seconds else 0, elastic_note))
        summary["conclusions"]["fixed_Y0_residual_status"] = "OPEN (bounded negative: no witness, no proof)"
        summary["conclusions"]["notes"].append("All direct production runs are bounded by time_limit; timeout with primal bound inf is not evidence of infeasibility.")
        if elastic_runs:
            summary["conclusions"]["notes"].append("Elastic slack-L1 variant has a different feasible set (all binary x feasible with slack); a positive objective/incumbent is only a near-solution and must not be cited as a 2-cover or E0 witness.")
    for nm in ["cover_milp.py", "elastic_milp.py", "validate_result.py", "summarize.py", "make_report.py", "geom.py"]:
        if (HERE / nm).exists():
            summary["artifacts"][nm] = sha256(HERE / nm)
    (HERE / "results_summary.json").write_text(json.dumps(summary, indent=1))

    # table.md
    rows = []
    for r in runs:
        lr = r.get("highs_log") or {}
        kind = "elastic-aux" if r["kind"] == "elastic_auxiliary_slack_L1" else "direct"
        status = r["scipy_status"]
        xret = "yes" if r["has_x"] else "no"
        nodes_scipy = "n/a" if r["mip_node_count"] is None else str(r["mip_node_count"])
        gap = "n/a" if r["mip_gap"] is None else "%.6g" % r["mip_gap"]
        dual = "n/a" if r["mip_dual_bound"] is None else "%.6g" % r["mip_dual_bound"]
        nodes_log = lr.get("report_nodes", lr.get("last_progress", {}).get("nodes", "n/a"))
        if isinstance(nodes_log, float) and nodes_log.is_integer():
            nodes_log = int(nodes_log)
        valid = (r["validation"] or {}).get("valid_E0_2cover", "-")
        rows.append(f"| {r['tag']} | {kind} | {r['objective_name']} | {float(r['time_limit'] or 0):.0f} | {float(r['wall_seconds'] or 0):.2f} | {status} | {xret} | {nodes_scipy} | {gap} | {dual} | {nodes_log} | {valid} |")
    md = ["# Round27 HiGHS MILP run table", "",
          "Columns: scipy fields `mip_node_count`, `mip_gap`, `mip_dual_bound` are `n/a` when SciPy returns None "
          "(timeout with no incumbent); the `HiGHS log Nodes` column is parsed from the raw solver log final report. "
          "`elastic-aux` is the optional L1-slack variant; any x it returns is NOT a 2-cover unless valid E0 is true (positive fun is only near-solution).", "",
          "| tag | kind | objective | limit s | wall s | scipy status | x returned | mip_node_count | mip_gap | mip_dual_bound | HiGHS log Nodes | valid E0 |",
          "|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---|"] + rows + [""]
    (HERE / "table.md").write_text("\n".join(md))
    print(summary["headline"])
    for r in runs:
        lr = r.get("highs_log") or {}
        print("%-22s obj=%-8s wall=%7.2f status=%s has_x=%s nodes(scipy)=%s nodes(log)=%s report_status=%r solstatus=%r" % (
            r["tag"], r["objective_name"], r["wall_seconds"] or 0, r["scipy_status"], r["has_x"],
            r["mip_node_count"], lr.get("report_nodes", lr.get("last_progress", {}).get("nodes")),
            lr.get("report_status"), lr.get("report_solution_status")))


if __name__ == "__main__":
    main()
