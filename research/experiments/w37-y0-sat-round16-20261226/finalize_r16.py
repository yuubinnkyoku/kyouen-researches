"""Collect round16 launcher summaries + per-job timeout/result files into
final_summary.json and print a compact table.  Read-only w.r.t. tracked files."""
from __future__ import annotations
import json
from pathlib import Path
from collections import Counter

HERE = Path(__file__).resolve().parent

def main():
    cfg = json.loads((HERE / "configs_r16.json").read_text())["jobs"]
    extra = []
    for en in ["configs_r16_extra.json", "configs_r16_extra2.json"]:
        if (HERE / en).exists():
            extra += json.loads((HERE / en).read_text())["jobs"]
    allcfg = {j["id"]: j for j in cfg + extra}
    summaries = []
    for name in ["summary_r16.json", "summary_r16b.json", "summary_r16c.json"]:
        p = HERE / name
        if p.exists():
            summaries.append((name, json.loads(p.read_text())))
    jobsout = {}
    for name, s in summaries:
        for jid, info in s.get("finished", {}).items():
            jobsout[jid] = dict(info, launcher=name)
        # queued never started
        for jid in s.get("queued_never_started", []):
            jobsout.setdefault(jid, {"status": "NOT_STARTED", "launcher": name})
        if s.get("sat_found"):
            jobsout.setdefault(s["sat_found"], {})["sat_found"] = True
    rows = []
    for jid, info in jobsout.items():
        c = allcfg.get(jid, {})
        rp = HERE / "results" / f"{jid}.json"
        rr = json.loads(rp.read_text()) if rp.exists() else None
        row = {"id": jid, "solver": c.get("solver"), "variant": c.get("variant"),
               "sb": bool(c.get("sb")), "sb_orbits": c.get("sb_orbits"), "cube": c.get("cube"),
               "configure": c.get("configure", {}), "perm_seed": c.get("perm_seed", 0),
               "phase_mode": c.get("phase_mode", "none"),
               "launcher": info.get("launcher"), "status": info.get("status"),
               "wall_s": info.get("wall_s", rr.get("wall_s") if rr else None),
               "solve_wall_s": info.get("solve_wall_s", rr.get("solve_wall_s") if rr else None),
               "stats": info.get("stats", rr.get("stats") if rr else None),
               "VALID": info.get("VALID", rr.get("VALID") if rr else None),
               "rc": info.get("rc"),
               "process_sample_at_timeout": info.get("process_sample_at_timeout") or (rr.get("process_sample_at_timeout") if rr else None),
               "error": info.get("error") or (rr.get("error") if rr else None),
               "witness_file": str(HERE / "witnesses" / f"{jid}.json") if (HERE / "witnesses" / f"{jid}.json").exists() else None}
        if rr is not None and rr.get("status") != "TIMEOUT":
            row["result_status"] = rr.get("status")
            row["result_file"] = str(rp)
        rows.append(row)
    # include result files not in summaries (e.g. calibration excluded; only non-calib ids)
    for rp in sorted((HERE / "results").glob("*.json")):
        jid = rp.stem
        if jid not in jobsout:
            rr = json.loads(rp.read_text())
            rows.append({"id": jid, "status": rr.get("status"), "wall_s": rr.get("wall_s"),
                         "solve_wall_s": rr.get("solve_wall_s"), "stats": rr.get("stats"),
                         "VALID": rr.get("VALID"), "result_file": str(rp),
                         "note": "result file outside launcher summaries"})
    sat = [r["id"] for r in rows if r.get("status") == "SAT" and r.get("VALID")]
    unsat = [r["id"] for r in rows if r.get("status") == "UNSAT"]
    out = {
        "launchers": {name: {k: s.get(k) for k in ["wall_budget_s", "max_parallel", "n_jobs", "elapsed_s", "sat_found", "queued_never_started", "config_order", "verdict_note"]} for name, s in summaries},
        "status_counts": dict(Counter(r.get("status") for r in rows)),
        "rows": rows,
        "sat_valid": sat, "unsat": unsat,
        "verdict": ("SAT_VALID " + ",".join(sat)) if sat else (("UNSAT " + ",".join(unsat)) if unsat else "UNKNOWN (no SAT model, no UNSAT conclusion)"),
    }
    (HERE / "final_summary.json").write_text(json.dumps(out, indent=1) + "\n")
    print("status_counts", out["status_counts"])
    for r in rows:
        ps = r.get("process_sample_at_timeout") or {}
        print(f"{r['id']:28s} {str(r.get('solver')):12s} {str(r.get('variant')):11s} sb={r.get('sb')} wall={r.get('wall_s')} status={r.get('status')} cpu={ps.get('cpu_s')} rss={ps.get('rss_mb')} rc={r.get('rc')}")
    print("verdict", out["verdict"])

if __name__ == "__main__":
    main()
