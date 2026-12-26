#!/usr/bin/env python3
"""Aggregate bounded capacity-2 exact-cover portfolio results."""
import json, glob, os, hashlib, time
from pathlib import Path

here = Path(__file__).resolve().parent
runs = []
for p in sorted(here.glob("results/*.json")):
    d = json.loads(p.read_text())
    d["name"] = p.stem
    # sanity checks vs stdout log
    log = (here / "logs" / (p.stem + ".log")).read_text()
    assert f"nodes={d['nodes']}" in log, p
    assert f"bestSel={d['best_selected_depth']}" in log, p
    assert f"found={1 if d['found'] else 0}" in log, p
    assert d["found"] is False and d["solution_free_lines"] is None
    d["deadend_depth_sum"] = sum(int(k) * v for k, v in d["deadend_depth_hist"].items())
    d["deadend_count_hist"] = sum(v for v in d["deadend_depth_hist"].values())
    assert d["deadend_count_hist"] == d["deadends"], p
    runs.append(d)

assert len(runs) == 14, len(runs)
agg = {
    "round": "round24-y0-cover-alt",
    "task": "task-111",
    "probe": "capacity-2 exact-cover generalized Algorithm-X backtracking, fixed-Y0 residual",
    "geometry": "400 points, 300 free lines, each line 8 points, each point on 6 free lines, need exactly 2 each",
    "input_file": "input_free300.txt",
    "input_sha256": hashlib.sha256((here / "input_free300.txt").read_bytes()).hexdigest(),
    "solver": "solve_cover.cpp -> solve_cover.exe (g++ 15.2.0 -O3 -march=native -std=c++17)",
    "time_limit_per_process_s": 99.0,
    "n_processes": len(runs),
    "total_nodes": sum(r["nodes"] for r in runs),
    "total_deadends": sum(r["deadends"] for r in runs),
    "total_prop_failures": sum(r["prop_failures"] for r in runs),
    "total_branch_attempts": sum(r["branch_attempts"] for r in runs),
    "max_selected_depth": max(r["best_selected_depth"] for r in runs),
    "max_selected_depth_by_mode": {},
    "total_restarts": sum(r["restarts"] for r in runs),
    "found_any": any(r["found"] for r in runs),
    "status": "BOUNDED_NO_WITNESS_NO_PROOF",
    "scope_note": "Each process ran 99 s wall; searches were stopped by timeout mid-restart. Counts are finite executed work only, NOT exhaustive coverage and NOT a lower bound/nonexistence proof. No E0 witness found; fixed-Y0 residual remains open.",
    "runs": [{k: r[k] for k in ("name", "mode", "seed", "nodes", "rate_per_s", "restarts", "best_selected_depth", "deadends", "prop_failures", "branch_attempts", "found", "elapsed_s", "deadend_depth_hist")} for r in runs],
}
for r in runs:
    m = str(r["mode"])
    agg["max_selected_depth_by_mode"][m] = max(agg["max_selected_depth_by_mode"].get(m, 0), r["best_selected_depth"])
(here / "results_summary.json").write_text(json.dumps(agg, indent=2))
print(json.dumps({k: v for k, v in agg.items() if k not in ("runs", "probe", "geometry", "scope_note")}, indent=2))
print("per-run best depth:", {r["name"]: r["best_selected_depth"] for r in runs})
# global merged deadend depth histogram
hist = {}
for r in runs:
    for k, v in r["deadend_depth_hist"].items():
        hist[int(k)] = hist.get(int(k), 0) + v
print("merged deadend depth histogram:", dict(sorted(hist.items())))
