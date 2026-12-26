"""Collect round17 launcher summary + per-job results into final_summary.json.

Reads only files inside this scratch directory.  No tracked file is written.
"""
from __future__ import annotations
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    cfg = json.loads((HERE / "configs_r17.json").read_text(encoding="utf-8"))
    allcfg = {j["id"]: j for j in cfg["jobs"]}
    active_planned = [j["id"] for j in cfg["jobs"][: cfg.get("max_parallel_default", 16)]]
    summary_path = HERE / "summary_r17.json"
    s = json.loads(summary_path.read_text(encoding="utf-8")) if summary_path.exists() else {}
    fin = s.get("finished", {})
    samples = s.get("samples", {})
    rows = []
    for jid in s.get("config_order", [j["id"] for j in cfg["jobs"]]):
        c = allcfg.get(jid, {})
        info = fin.get(jid)
        rp = HERE / "results" / f"{jid}.json"
        rr = None
        try:
            rr = json.loads(rp.read_text(encoding="utf-8")) if rp.exists() else None
        except Exception:
            rr = None
        if info is None:
            # Not in finished: either still queued (NOT_STARTED) or launcher error.
            status = "NOT_STARTED"
            row = {"id": jid, "solver": c.get("solver"), "variant": c.get("variant"),
                   "sb": bool(c.get("sb")), "sb_orbits": c.get("sb_orbits"), "cube": c.get("cube"),
                   "configure": c.get("configure", {}), "perm_seed": c.get("perm_seed", 0),
                   "reorder_seed": c.get("reorder_seed", 0), "phase_mode": c.get("phase_mode", "none"),
                   "active_slot_planned": jid in active_planned, "status": status}
        else:
            row = {"id": jid, "solver": c.get("solver"), "variant": c.get("variant"),
                   "sb": bool(c.get("sb")), "sb_orbits": c.get("sb_orbits"), "cube": c.get("cube"),
                   "configure": c.get("configure", {}), "perm_seed": c.get("perm_seed", 0),
                   "reorder_seed": c.get("reorder_seed", 0), "phase_mode": c.get("phase_mode", "none"),
                   "active_slot_planned": jid in active_planned, "status": info.get("status"),
                   "wall_s": info.get("wall_s", rr.get("wall_s") if rr else None),
                   "solve_wall_s": info.get("solve_wall_s", rr.get("solve_wall_s") if rr else None),
                   "stats": info.get("stats", rr.get("stats") if rr else None),
                   "VALID": info.get("VALID", rr.get("VALID") if rr else None),
                   "rc": info.get("rc"),
                   "error": info.get("error") or (rr.get("error") if rr else None),
                   "process_sample_at_timeout": info.get("process_sample_at_timeout") or (rr.get("process_sample_at_timeout") if rr else None),
                   "sampled_peak_cpu_s": info.get("sampled_peak_cpu_s"),
                   "sampled_peak_rss_mb": info.get("sampled_peak_rss_mb"),
                   "sample_count": info.get("sample_count"),
                   "witness_file": f"witnesses/{jid}.json" if (HERE / "witnesses" / f"{jid}.json").exists() else None,
                   "result_file": str(rp) if rr is not None else None}
            ps = row.get("process_sample_at_timeout") or {}
            if row.get("wall_s") and ps.get("cpu_s") is not None:
                row["avg_cores_used"] = round(ps["cpu_s"] / row["wall_s"], 3)
            if rr is not None:
                row["result_status"] = rr.get("status")
        rows.append(row)
    # Any result files not in config order (should not happen outside calibration).
    extra = []
    for rp in sorted((HERE / "results").glob("*.json")):
        jid = rp.stem
        if jid not in allcfg:
            try:
                rr = json.loads(rp.read_text(encoding="utf-8"))
            except Exception:
                rr = {}
            extra.append({"id": jid, "status": rr.get("status"), "wall_s": rr.get("wall_s"),
                          "note": "result file outside configs_r17.json"})
    rows += extra
    sat = [r["id"] for r in rows if r.get("status") == "SAT" and r.get("VALID")]
    unsat = [r["id"] for r in rows if r.get("status") == "UNSAT"]
    cubes = [r for r in rows if r.get("cube")]
    cubes_timeout = [r["id"] for r in cubes if r.get("status") == "TIMEOUT"]
    cubes_unsat = [r["id"] for r in cubes if r.get("status") == "UNSAT"]
    cubes_sat = [r["id"] for r in cubes if r.get("status") == "SAT"]
    if sat:
        verdict = "SAT_VALID " + ",".join(sat)
    elif len(cubes_unsat) == 15:
        verdict = "UNSAT_SOLVER_REPORTED_ALL_15_CUBES (no DRAT proof checked)"
    elif cubes_unsat or unsat:
        verdict = "UNKNOWN_PARTIAL (SAT none; UNSAT cubes " + ",".join(cubes_unsat) + "; timeouts remain UNKNOWN)"
    else:
        verdict = "UNKNOWN (no SAT model, no UNSAT conclusion)"
    timed = [r for r in rows if r.get("status") == "TIMEOUT" and r.get("wall_s") and (r.get("process_sample_at_timeout") or {}).get("cpu_s") is not None]
    cpu_vals = [r["process_sample_at_timeout"]["cpu_s"] for r in timed]
    agg = {
        "n_timeout_with_sample": len(timed),
        "sum_cpu_s_sampled": round(sum(cpu_vals), 2) if cpu_vals else None,
        "min_cpu_s": min(cpu_vals) if cpu_vals else None,
        "max_cpu_s": max(cpu_vals) if cpu_vals else None,
        "mean_cpu_s": round(sum(cpu_vals) / len(cpu_vals), 2) if cpu_vals else None,
        "sum_wall_s_sampled": round(sum(r["wall_s"] for r in timed), 2) if timed else None,
        "mean_avg_cores": round(sum(r["avg_cores_used"] for r in timed) / len(timed), 3) if timed else None,
        "min_avg_cores": min(r["avg_cores_used"] for r in timed) if timed else None,
        "max_avg_cores": max(r["avg_cores_used"] for r in timed) if timed else None,
    }
    wv = None
    wvp = HERE / "witness_independent_verification.json"
    if wvp.exists():
        try:
            wv = json.loads(wvp.read_text(encoding="utf-8"))
        except Exception:
            wv = None
    # Aborted launches before the final 790 s run (kept for transparency).
    aborted = {}
    a1p = HERE / "attempt1_r17_aborted" / "summary_r17.json"
    if a1p.exists():
        a1 = json.loads(a1p.read_text(encoding="utf-8"))
        a1rows = []
        for jid, v in a1.get("finished", {}).items():
            ps = v.get("process_sample_at_kill") or {}
            a1rows.append({"id": jid, "status": v.get("status"), "wall_s": v.get("wall_s"),
                           "process_sample_at_kill": ps,
                           "avg_cores_used": round(ps["cpu_s"] / v["wall_s"], 3) if ps.get("cpu_s") is not None and v.get("wall_s") else None})
        a1cpus = [r["process_sample_at_kill"]["cpu_s"] for r in a1rows if r["process_sample_at_kill"].get("cpu_s") is not None]
        aborted["attempt1_aborted_launcher_bug"] = {
            "start_local": a1.get("start_local"), "end_local": a1.get("end_local"), "elapsed_s": a1.get("elapsed_s"),
            "launcher_error": (a1.get("launcher_error") or "").splitlines()[0] if a1.get("launcher_error") else None,
            "cause": "status_r17.json atomic replace PermissionError caused by concurrent telemetry read; fixed by retry+fallback in run_portfolio.py",
            "workers": len(a1rows), "all_externally_killed_by_launcher_finally": all(r["status"] == "KILLED_LAUNCHER_FINALLY" for r in a1rows),
            "sat_unsat_results": 0, "cpu_s_sum_at_kill": round(sum(a1cpus), 2), "cpu_s_min": min(a1cpus), "cpu_s_max": max(a1cpus),
            "cpu_s_mean": round(sum(a1cpus) / len(a1cpus), 2),
            "rows": a1rows,
        }
    a2p = HERE / "attempt2_deadline_reset" / "launcher_meta_r17.json"
    if a2p.exists():
        a2 = json.loads(a2p.read_text(encoding="utf-8"))
        aborted["attempt2_killed_to_reset_deadline"] = {
            "start_local": a2.get("start_local"), "launcher_pid": a2.get("launcher_pid"),
            "wall_observed_s": 72.7, "note": "brief relaunch at wall=1050 stopped at 20:00:44 with taskkill /T /F (including watchdog+16 workers) so the final run could end at the lead's 20:14 hard deadline; no result; no per-worker sample table archived for this 73 s interval",
        }
    out = {
        "round": 17,
        "launcher": {k: s.get(k) for k in ["tag", "wall_budget_s", "max_parallel", "n_jobs", "start_local", "end_local",
                                          "elapsed_s", "sat_found", "queued_never_started", "config_order",
                                          "launcher_pid", "watchdog_pid", "watchdog_exit_code", "launcher_error"]},
        "status_counts": dict(Counter(r.get("status") for r in rows)),
        "cube_summary": {"n": len(cubes), "timeout": cubes_timeout, "unsat": cubes_unsat, "sat": cubes_sat},
        "aggregate_timeout_samples": agg,
        "rows": rows,
        "sat_valid": sat,
        "unsat_solver_reported": unsat,
        "witness_independent_verification": wv,
        "aborted_attempts_before_final_run": aborted,
        "verdict": verdict,
    }
    (HERE / "final_summary.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print("status_counts", out["status_counts"])
    print("aggregate_timeout_samples", agg)
    for r in rows:
        ps = r.get("process_sample_at_timeout") or {}
        last = r.get("last_sample") or {}
        print(f"{r['id']:27s} {str(r.get('solver')):12s} {str(r.get('variant')):11s} sb={str(r.get('sb')):5s} status={r.get('status'):18s} wall={r.get('wall_s')} cpu={ps.get('cpu_s')} rss={ps.get('rss_mb')} avgcores={r.get('avg_cores_used')}")
    print("verdict", verdict)


if __name__ == "__main__":
    main()
