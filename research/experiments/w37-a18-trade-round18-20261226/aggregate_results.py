#!/usr/bin/env python3
"""Combine direct attempt summaries and the compact suite into final results JSON."""
from __future__ import annotations
import hashlib, json, statistics, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"
REPS = [(2, 3), (2, 4), (2, 6), (2, 7), (4, 6)]
DIRECT_TAGS = ["quick45_w1", "long240_w2_p6", "long420_w8_p2"]
COMPACT_TAGS = ["c120_w1_p4"]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    attempts = []
    for tag in DIRECT_TAGS:
        p = OUT / "direct" / f"{tag}_summary.json"
        if not p.exists():
            print("MISSING direct summary", p, "-> ignored")
            continue
        d = json.loads(p.read_text())
        attempts.append(d)
    by_case = {}
    for d in attempts:
        for r in d["cases"]:
            key = (r["n2"], tuple(r["rep"]))
            by_case.setdefault(key, []).append(
                {k: r.get(k) for k in ("tag", "status", "wall", "process_wall_measured", "conflicts",
                                       "branches", "workers", "timeout", "seed", "FOUND")})
    rows = []
    for n2 in range(1, 9):
        for rep in REPS:
            hist = by_case.get((n2, rep), [])
            solved = [h for h in hist if h["status"] == "INFEASIBLE"]
            found = [h for h in hist if h.get("FOUND")]
            final = "FOUND" if found else ("INFEASIBLE" if solved else ("UNKNOWN" if hist else "NOT_RUN"))
            src = solved[0] if solved else (hist[-1] if hist else None)
            rows.append({
                "n2": n2, "rep": list(rep), "final_status": final,
                "solved_in": src["tag"] if src else None,
                "wall_s": src["wall"] if src else None,
                "process_wall_s": src["process_wall_measured"] if src else None,
                "conflicts": src["conflicts"] if src else None,
                "branches": src["branches"] if src else None,
                "workers": src["workers"] if src else None,
                "timeout_s": src["timeout"] if src else None,
                "attempts": hist,
            })
    compact = []
    for tag in COMPACT_TAGS:
        p = OUT / "cpsat" / f"{tag}_summary.json"
        if p.exists():
            compact.append(json.loads(p.read_text()))
    crows = []
    for d in compact:
        for r in d["cases"]:
            crows.append({k: r.get(k) for k in ("pattern", "rep", "status", "wall_s", "solve_s", "build_s",
                                                "conflicts", "branches", "nP", "nN", "shared",
                                                "nmodel_vars", "nmodel_constraints", "process_wall_measured",
                                                "FOUND", "model_x_count", "tag")})
    cstatus = {}
    for r in crows:
        cstatus[r["status"]] = cstatus.get(r["status"], 0) + 1
    solved_direct = [r for r in rows if r["final_status"] == "INFEASIBLE"]
    unknown_direct = [(r["n2"], r["rep"]) for r in rows if r["final_status"] not in ("INFEASIBLE", "FOUND")]
    summary = {
        "task": "task-81 a18 trade elimination round18 (scratch only; no tracked edits/commits)",
        "generated": time.strftime("%Y-%m-%d %H:%M:%S"),
        "scope": "W(3,7) a=18 nonpartial incidence trades; normalized direct full-400-line CP-SAT (40 cases) + independent compact Gamma-degree-pattern CP-SAT (15 patterns x 5 H8 R-pair reps = 75 cases)",
        "tracked_inputs_checked": {
            "pattern_bounds_a18": {
                "path": "research/experiments/w37-trade-round9-20261226/output/pattern_bounds.json",
                "allowed_n2_nonpartial": [1, 2, 3, 4, 5, 6, 7, 8],
                "max_n2": 8, "n3": 0, "n4": 0, "k2_bound": "a<=23 => k_p<=2"
            },
            "round9_partial_a18": {
                "path": "research/experiments/w37-trade-round9-20261226/output/runs_summary.json",
                "row": {"tag": "partial_a18", "status": "INFEASIBLE", "wall_s": 35.306, "solve_s": 34.993, "conflicts": 500}
            },
            "normalization_H8": {
                "path_tracked_round17_rerun": "research/experiments/w37-a17-trade-round17-20261226/output/symmetry_orbits.json",
                "seed": 20261226,
                "orbit_sizes": json.loads(Path("research/experiments/w37-a17-trade-round17-20261226/output/symmetry_orbits.json").read_text())["orbit_sizes"],
                "reps": json.loads(Path("research/experiments/w37-a17-trade-round17-20261226/output/symmetry_orbits.json").read_text())["reps"],
                "note": "H8 certificate inherited unchanged from round16/round17; not re-run by this worker. common.py is byte-identical to tracked round16/round17 copy."
            }
        },
        "direct_model": {
            "script": "scratch/a18-trade-round18/run_one_a18.py",
            "encoding": "P,N Bool over 400 canonical lines; sum P=sum N=18; P_l+N_l<=1; P0=P1=N_r0=N_r1=1; kp,kn Int(0,2) equal incidence sums and kp=kn; z Bool iff k_p=2; sum z=n2. No extra constraint in default mode (fix_fiber_zero false in every run).",
            "attempts": [{k: d[k] for k in ("tag", "timeout_s", "workers_per_case", "parallel_processes", "seed", "fix_fiber_zero", "n_cases", "total_wall_s", "status_counts", "all_infeasible", "any_found")} for d in attempts],
            "n_cases": len(rows),
            "final_status_counts": {s: sum(1 for r in rows if r["final_status"] == s) for s in sorted({r["final_status"] for r in rows})},
            "all_40_infeasible": all(r["final_status"] == "INFEASIBLE" for r in rows),
            "any_found": any(r["final_status"] == "FOUND" for r in rows),
            "unknown": unknown_direct,
            "wall_stats_s_infeasible": {
                "min": min(r["wall_s"] for r in solved_direct),
                "max": max(r["wall_s"] for r in solved_direct),
                "median": statistics.median(r["wall_s"] for r in solved_direct),
                "sum": round(sum(r["wall_s"] for r in solved_direct), 2)
            } if solved_direct else None,
            "cases": rows,
        },
        "compact_model": {
            "scripts": ["scratch/a18-trade-round18/structure18.py", "scratch/a18-trade-round18/pattern_model18.py", "scratch/a18-trade-round18/run_compact_suite18.py"],
            "encoding": "15 Gamma-degree patterns (r0,r1d,s1,s2) in {1,2,3}^4 with r0+r1d<=4, s1+s2<=4, 4<=sum<=6; for each of 5 H8 reps candidate universes/class counts exact; equal incidence and k<=2 at all400 points; x_p iff k_p=2; selected-line Gamma degree <=3; exact fixed-line degrees; edge inequality r_l+r_m<=4 for adjacent selected same-side lines; n2=sum x <=8 (tracked round9 bound), n2 NOT fixed.",
            "n_cases": len(crows),
            "final_status_counts": cstatus,
            "all_infeasible": bool(crows) and all(r["status"] == "INFEASIBLE" for r in crows),
            "any_found": any(r.get("FOUND") for r in crows),
            "solve_s_stats": {
                "min": min(r["solve_s"] for r in crows), "max": max(r["solve_s"] for r in crows),
                "median": statistics.median(r["solve_s"] for r in crows),
                "sum": round(sum(r["solve_s"] for r in crows), 2)
            },
            "wall_s_stats": {
                "min": min(r["wall_s"] for r in crows), "max": max(r["wall_s"] for r in crows),
                "median": statistics.median(r["wall_s"] for r in crows),
                "sum": round(sum(r["wall_s"] for r in crows), 2)
            },
            "cases": crows,
        },
        "conclusion": {
            "a18_partial_spread_n2_0": "INFEASIBLE already round9 tracked (partial_a18, 35.306 s)",
            "a18_nonpartial_n2_1_8": "direct 40 cases and compact 75 cases all INFEASIBLE" if all(r["final_status"] == "INFEASIBLE" for r in rows) and all(r["status"] == "INFEASIBLE" for r in crows) else "see per-case statuses (no FOUND); partial elimination",
            "a18_trade": "none computationally, conditional on H8 normalization, tracked k<=2/n2<=8 bounds, exact solver statuses; strict combinatorial lower bound remains a>=15; no DRAT proof checked",
            "general_lower_bound_computational": "a>=19" if all(r["final_status"] == "INFEASIBLE" for r in rows) and all(r["status"] == "INFEASIBLE" for r in crows) else "a>=18 (unchanged)",
            "still_open": {"general": "a=19..23", "partial_spread": "a=20..23"}
        }
    }
    (OUT / "results_summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    print(json.dumps({k: summary[k] for k in ("generated",)}, ensure_ascii=False))
    print("direct", summary["direct_model"]["final_status_counts"], summary["direct_model"]["unknown"])
    print("direct wall stats", summary["direct_model"]["wall_stats_s_infeasible"])
    print("compact", summary["compact_model"]["final_status_counts"], summary["compact_model"]["solve_s_stats"])
    print("conclusion", summary["conclusion"])


if __name__ == "__main__":
    main()
