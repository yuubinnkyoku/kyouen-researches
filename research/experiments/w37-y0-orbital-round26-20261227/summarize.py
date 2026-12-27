#!/usr/bin/env python3
"""Verify any solver solution, aggregate all bounded runs, emit results_summary.json + table.md."""
import glob, json, os, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from geom import Geom, NP, NL, NFREE  # noqa: E402

g = Geom()

def verify_free_lines(chosen):
    chosen = sorted(set(int(x) for x in chosen))
    assert len(chosen) == 100 and chosen[0] >= 0 and chosen[-1] < NFREE
    rec = g.eval_mask(chosen)
    orig = sorted(g.free_to_orig[i] for i in chosen)
    assert len(orig) == 100 and not (set(orig) & set(g.y0))
    load = [0] * NP
    for oi in orig:
        for p in g.orig_lines[oi]:
            load[p] += 1
    assert load == rec["load"]
    return {"E": rec["E"], "loads_min": min(load), "loads_max": max(load),
            "all_load_2": all(x == 2 for x in load), "hist": {str(k): v for k, v in rec["hist"].items()},
            "free_lines": chosen, "orig_lines": orig, "disjoint_Y0": True,
            "is_2cover": all(x == 2 for x in load)}

rows = []
for fn in sorted(glob.glob(str(HERE / "runs/p*.json"))):
    d = json.loads(Path(fn).read_text())
    base = os.path.basename(fn)[:-5]
    sol_verified = None
    if d.get("found") and d.get("solution_free_lines"):
        sol_verified = verify_free_lines(d["solution_free_lines"])
        assert sol_verified["is_2cover"]
    rows.append({"run": base, "status": d["status"], "found": d["found"], "nodes": d["nodes"],
                 "rate_per_s": d["rate_per_s"], "elapsed_s": d["elapsed_s"],
                 "orbital_nodes": d["orbital_nodes"], "point_nodes": d["point_nodes"],
                 "orb_evals": d["orb_evals"], "best_selected_depth": d["best_selected_depth"],
                 "deadends": d["deadends"], "prop_failures": d["prop_failures"],
                 "branch_attempts": d["branch_attempts"], "check_inv": d["check_inv"],
                 "eval_mode": d["eval_mode"], "order_mode": d["order_mode"],
                 "cap_orbits": d["cap_orbits"], "min_g": d["min_g"], "point_mode": d["point_mode"],
                 "nodes_by_G_order": d["nodes_by_G_order"], "sol_verified": sol_verified})
pyv = json.loads((HERE / "validation_python.json").read_text())
cpps = json.loads((HERE / "cpp_synth_crosscheck.json").read_text())
errs = [p.name for p in (HERE / "logs").glob("*.err") if p.stat().st_size > 0]
summary = {
    "task": "task-119", "round": 26, "scratch": "scratch/y0-orbital-round26",
    "problem": "fixed-Y0 residual: choose 100 of 300 free lines, every point load exactly 2 (disjoint 2-cover Z)",
    "group": {"H": "Aut_geom(Y0)=D16 order16", "free_line_orbit_sizes": [16]*16 + [8]*5 + [4]},
    "runs": rows,
    "total_nodes": sum(r["nodes"] for r in rows),
    "total_orbital_nodes": sum(r["orbital_nodes"] for r in rows),
    "total_point_nodes": sum(r["point_nodes"] for r in rows),
    "max_best_selected_depth": max(r["best_selected_depth"] for r in rows),
    "found_count": sum(1 for r in rows if r["found"]),
    "status_counts": {s: sum(1 for r in rows if r["status"] == s) for s in sorted({r["status"] for r in rows})},
    "validation": {"python_synthetic": pyv["synthetic"], "e16_trace": pyv["e16_trace"],
                   "cpp_synth_crosscheck": cpps},
    "all_runs_invariant_checked_no_violation": all(r["check_inv"] for r in rows) and not errs,
}
summary["stderr_nonempty_logs"] = errs
(HERE / "results_summary.json").write_text(json.dumps(summary, indent=1) + "\n")
with open(HERE / "table.md", "w") as f:
    f.write("|run|status|nodes|rate/s|orbital nodes|point nodes|orb evals|best depth|deadends|elapsed s|G-order node counts|\n")
    f.write("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|\n")
    for r in rows:
        gg = ",".join("%s:%s" % (k, v) for k, v in r["nodes_by_G_order"].items() if v)
        f.write("|%s|%s|%s|%.0f|%s|%s|%s|%s|%s|%.1f|%s|\n" % (
            r["run"], r["status"], f"{r['nodes']:,}", r["rate_per_s"], f"{r['orbital_nodes']:,}",
            f"{r['point_nodes']:,}", f"{r['orb_evals']:,}", r["best_selected_depth"], f"{r['deadends']:,}",
            r["elapsed_s"], gg))
    f.write("|**TOTAL**|%s|**%s**|%s|**%s**|**%s**|**%s**|**max %s**|**%s**|%.1f CPU-run-s|\n" % (
        ",".join("%s:%d" % (k, v) for k, v in summary["status_counts"].items()), f"{summary['total_nodes']:,}", "-",
        f"{summary['total_orbital_nodes']:,}", f"{summary['total_point_nodes']:,}",
        f"{sum(r['orb_evals'] for r in rows):,}", summary["max_best_selected_depth"],
        f"{sum(r['deadends'] for r in rows):,}", sum(r["elapsed_s"] for r in rows)))
print("SUMMARY runs=%d total_nodes=%d orbital=%d point=%d maxdepth=%d found=%d statuses=%s stderr=%s" % (
    len(rows), summary["total_nodes"], summary["total_orbital_nodes"], summary["total_point_nodes"],
    summary["max_best_selected_depth"], summary["found_count"], summary["status_counts"], errs))
for r in rows:
    print("%-30s %-10s nodes=%9d rate=%7.0f orb=%3d pt=%9d depth=%2d dead=%9d t=%.0f check=%s" % (
        r["run"], r["status"], r["nodes"], r["rate_per_s"], r["orbital_nodes"], r["point_nodes"],
        r["best_selected_depth"], r["deadends"], r["elapsed_s"], r["check_inv"]))
