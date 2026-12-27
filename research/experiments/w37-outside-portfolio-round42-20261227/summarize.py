"""Summarize full286-block multi-family portfolio events into summary.json."""
from __future__ import annotations
import hashlib, json, os, time
from pathlib import Path
from collections import Counter, defaultdict

EXP = Path(__file__).resolve().parent
EVENTS = EXP / "events"; ALERTS = EXP / "alerts"; PROOFS = EXP / "proofs"; SOLUTIONS = EXP / "solutions"; LOGS = EXP / "logs"

meta = json.loads((EXP / "full286_meta.json").read_text())
audit = json.loads((EXP / "build_audit.json").read_text())
run_meta = json.loads((EXP / "run_meta.json").read_text())
specs = {s["id"]: s for s in json.loads((EXP / "portfolio.json").read_text())}
raw_path = EXP / "manager_summary_raw.json"
raw = json.loads(raw_path.read_text()) if raw_path.exists() else {}
external_path = EXP / "external_returncodes.json"
external = json.loads(external_path.read_text()) if external_path.exists() else {}
stop_info_path = EXP / "stop_info.json"
stop_info = json.loads(stop_info_path.read_text()) if stop_info_path.exists() else {}
now = time.time()
wall_now = round(now - run_meta["start_epoch"], 3)
wall_s = raw.get("wall_s", stop_info.get("wall_s", wall_now))
returncodes = dict(raw.get("returncodes", {})); returncodes.update(external)
if stop_info.get("returncodes"):
    returncodes.update(stop_info["returncodes"])

rows = []
for wid in sorted(specs):
    spec = specs[wid]
    evp = EVENTS / f"{wid}.jsonl"
    evs = []
    if evp.exists():
        for ln in evp.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                try: evs.append(json.loads(ln))
                except Exception: pass
    if not evs:
        continue
    cps = [e for e in evs if e["kind"] == "CHECKPOINT_UNKNOWN"]
    kinds = Counter(e["kind"] for e in evs)
    last = evs[-1]
    first = evs[0]
    start_el = first.get("elapsed_s", 0.0)
    maxconf = max([e.get("conflicts_total") or 0 for e in cps], default=None)
    maxdec = max([e.get("decisions_total") or 0 for e in cps], default=None)
    maxrest = max([e.get("restarts_total") or 0 for e in cps], default=None)
    maxprop = max([e.get("propagations_total") or 0 for e in cps], default=None)
    lastconf = cps[-1].get("conflicts_total") if cps else None
    chunks = len(cps)
    # Determine final status.
    early = bool(stop_info)
    if cps and last["kind"] == "CHECKPOINT_UNKNOWN":
        # Force-stopped during the following chunk (no checkpoint for that in-flight chunk).
        status = "STOPPED_EARLY_UNKNOWN_MID_CHUNK" if early else "UNKNOWN_CHECKPOINT_LAST"
    elif last["kind"] == "EXIT_DEADLINE_IN_CHUNK":
        status = "TIMEOUT_UNKNOWN_AT_DEADLINE_GRACEFUL"
    elif last["kind"] == "WORKER_EXIT":
        status = "EXIT_UNKNOWN"
    elif last["kind"] == "SOLVE_UNSAT":
        status = "UNSAT"
    elif last["kind"] == "SOLVE_SAT":
        status = "SAT"
    elif last["kind"] == "WORKER_FATAL":
        status = "FATAL"
    elif last["kind"] == "SOLVE_START_UNBOUNDED":
        if returncodes.get(wid) == 3221225477:
            status = "CRASHED_DURING_SOLVE"
        elif early:
            status = "STOPPED_EARLY_UNKNOWN_UNBOUNDED"
        else:
            status = "TIMEOUT_UNKNOWN_UNBOUNDED_KILLED_AT_DEADLINE"
    else:
        status = "INCOMPLETE_" + last["kind"]
    if rc := returncodes.get(wid):
        if rc not in (0, 1):  # nonzero Windows exception code (killed returns 1 on this harness)
            status = f"CRASHED_RETURNCODE_{rc}"
            if rc == 3221225477:
                status += "_0xC0000005_ACCESS_VIOLATION"
    # Wall used: completed event elapsed for finished/graceful/crashed; global wall for killed-at-deadline.
    if last["kind"] in ("CHECKPOINT_UNKNOWN", "SOLVE_START_UNBOUNDED") and (status.startswith("TIMEOUT_UNKNOWN") or status.startswith("STOPPED_EARLY")):
        proc_wall = round(max(0.0, wall_s - start_el), 3)
    else:
        proc_wall = round(max(0.0, last.get("elapsed_s", 0.0) - start_el), 3)
    total_chunk_wall = round(sum(e.get("chunk_wall_s", 0.0) for e in cps), 3)
    row = {
        "id": wid, "solver": spec["solver"], "proof_enabled": bool(spec.get("with_proof", False)),
        "config": spec.get("config", {}), "phases": spec.get("phases"), "phase_p": spec.get("phase_p"),
        "chunk_budget": spec.get("chunk_budget", 0), "chunk_mode": "chunked" if spec.get("chunk_budget", 0) > 0 else "unbounded",
        "worker_start_elapsed_s": start_el, "wall_s": proc_wall, "returncode": returncodes.get(wid),
        "status": status, "chunks_completed": chunks, "total_chunk_wall_s": total_chunk_wall,
        "conflicts_total_last_checkpoint": lastconf, "conflicts_total_max": maxconf,
        "decisions_total_max": maxdec, "restarts_total_max": maxrest, "propagations_total_max": maxprop,
        "last_event": last["kind"], "last_event_wall": last.get("wall_time"),
        "event_counts": dict(kinds),
    }
    rows.append(row)

chunked = [r for r in rows if r["chunk_mode"] == "chunked" and r["conflicts_total_max"] is not None]
stopped_unknown = [r["id"] for r in rows if r["status"].startswith(("TIMEOUT_UNKNOWN", "STOPPED_EARLY", "RUNNING", "EXIT_UNKNOWN", "INCOMPLETE"))]
tot = {
    "workers_planned_launched": len(rows),
    "main_portfolio_workers": 18,
    "fallback_workers_replacing_crash": ["w19"],
    "workers_with_events": len(rows),
    "families_tested": sorted(set(r["solver"] for r in rows)),
    "sat_outside": sum(1 for r in rows if r["status"] == "SAT"),
    "unsat": sum(1 for r in rows if r["status"] == "UNSAT"),
    "crashed": [r["id"] for r in rows if r["status"].startswith("CRASHED")],
    "timeouts_or_stopped_unknown": len(stopped_unknown),
    "timeouts_or_stopped_unknown_ids": stopped_unknown,
    "fatal": [r["id"] for r in rows if r["status"] in ("FATAL",)],
    "chunked_workers_reporting_conflicts": [r["id"] for r in chunked],
    "sum_last_checkpoint_conflicts_chunked": sum(r["conflicts_total_max"] for r in chunked),
    "sum_decisions_chunked": sum((r["decisions_total_max"] or 0) for r in chunked),
    "sum_restarts_chunked": sum((r["restarts_total_max"] or 0) for r in chunked),
    "sum_completed_chunks": sum(r["chunks_completed"] for r in chunked),
    "sum_completed_chunk_wall_s": round(sum(r["total_chunk_wall_s"] for r in chunked), 3),
    "wall_s": wall_s,
}
alerts = []
for p in sorted(ALERTS.glob("*.json")):
    alerts.append({"file": p.name, "bytes": p.stat().st_size})
proof_files = [{"file": p.name, "bytes": p.stat().st_size, "sha256": hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(PROOFS.glob("*"))]
sol_files = [{"file": p.name, "bytes": p.stat().st_size} for p in sorted(SOLUTIONS.glob("*"))]
summary = {
    "generated_at": __import__("datetime").datetime.now().astimezone().isoformat(timespec="milliseconds"),
    "run": run_meta, "elapsed_now_s": wall_now, "raw_manager_summary": raw, "stop_info": stop_info,
    "formula": {"nvars": meta["nvars"], "clauses": meta["nclauses"], "residual": meta["residual_clauses"],
                "blocks": meta["block_clauses"], "sha256": meta["full_cnf_sha256"],
                "bytes": audit["full_cnf_bytes"], "audit_status": audit["status"]},
    "totals": tot, "workers": rows, "alerts": alerts, "proof_files": proof_files, "solution_files": sol_files,
    "controls": json.loads((EXP / "controls_result.json").read_text()) if (EXP / "controls_result.json").exists() else None,
}
(EXP / "summary.json").write_text(json.dumps(summary, indent=1))
print(f"workers with events: {len(rows)} wall_s={wall_s}")
print(f"{'id':4} {'solver':12} {'mode':9} {'proof':5} {'status':42} {'wall_s':>8} {'chunks':>6} {'conflicts':>10} {'decisions':>11}")
for r in rows:
    print(f"{r['id']:4} {r['solver']:12} {r['chunk_mode']:9} {str(r['proof_enabled']):5} {r['status']:42} {r['wall_s']:8.1f} {r['chunks_completed']:6} {str(r['conflicts_total_max']):>10} {str(r['decisions_total_max']):>11}")
print("TOTALS", json.dumps(tot))
if alerts: print("ALERTS", alerts)
if proof_files: print("PROOFS", proof_files)
if sol_files: print("SOLUTIONS", sol_files)
