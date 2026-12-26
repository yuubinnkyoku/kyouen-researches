"""Hard-cutoff finalizer for the round15 fixed-Y0 SAT portfolio.

At the team-lead cutoff: stop the launcher first (so it cannot refill freed
slots), record CPU/memory of live workers, kill all live workers, then combine
finished worker results with TIMEOUT/NOT_STARTED records into summaries.
Does not touch any process whose command line is not this scratch directory.
"""
from __future__ import annotations
import argparse
import ctypes
import json
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAGIC = "y0-sat-long-round15"


def ps_json(cmd):
    out = subprocess.check_output(["powershell", "-NoProfile", "-Command", cmd], text=True, encoding="utf-8", errors="replace")
    out = out.strip()
    if not out:
        return []
    try:
        d = json.loads(out)
    except Exception:
        return []
    if isinstance(d, dict):
        return [d]
    return d


def get_processes():
    q = "Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | Select-Object ProcessId,ParentProcessId,CommandLine | ConvertTo-Json -Compress"
    return ps_json(q)


def get_cpu_mem(pids):
    if not pids:
        return {}
    q = "Get-Process -Id " + ",".join(str(p) for p in pids) + " -ErrorAction SilentlyContinue | Select-Object Id,CPU,WorkingSet64 | ConvertTo-Json -Compress"
    return {int(r["Id"]): {"cpu_s": r.get("CPU"), "rss_mb": round(r.get("WorkingSet64", 0) / 1048576, 1)} for r in ps_json(q)}


def kill_pid(pid):
    try:
        os.kill(pid, signal.SIGTERM)
        return True
    except Exception as e:
        print("kill failed", pid, e, flush=True)
        return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-kill", action="store_true", help="only collect; do not stop processes")
    ap.add_argument("--tag", default="r15")
    args = ap.parse_args()
    cut = time.time()
    cut_str = time.strftime("%Y-%m-%d %H:%M:%S%z")
    cfg = json.loads((HERE / "configs.json").read_text())
    jobs = cfg["jobs"]
    resdir = HERE / "results"
    logdir = HERE / "logs"
    workers = {}
    launchers = []
    for p in get_processes():
        cl = p.get("CommandLine") or ""
        pid = int(p["ProcessId"])
        if MAGIC not in cl:
            continue
        if "run_portfolio.py" in cl:
            launchers.append(pid)
        elif "solve_one.py" in cl:
            jid = cl.rstrip().split()[-1]
            workers[pid] = jid

    if not args.no_kill:
        print("stopping launcher pid(s)", launchers, "workers", len(workers), flush=True)
        for pid in launchers:
            kill_pid(pid)
        time.sleep(0.4)
        live = [pid for pid in workers if pid in {int(p["ProcessId"]) for p in get_processes() if MAGIC in (p.get("CommandLine") or "")}]
        cpu_mem = get_cpu_mem(live)
        for pid in live:
            kill_pid(pid)
        time.sleep(0.6)
    else:
        cpu_mem = get_cpu_mem(list(workers))
    remaining = [(int(p["ProcessId"]), (p.get("CommandLine") or "")[-90:]) for p in get_processes() if MAGIC in (p.get("CommandLine") or "")]
    print("remaining our python processes after kill:", remaining, flush=True)

    entries = {}
    pid_by_job = {jid: pid for pid, jid in workers.items()}
    existing_files = sorted(resdir.glob("*.json"))
    for j in jobs:
        jid = j["id"]
        rp = resdir / f"{jid}.json"
        r = None
        if rp.exists():
            try:
                r = json.loads(rp.read_text(encoding="utf-8"))
            except Exception:
                r = None
        if r is not None:
            e = {
                "id": jid, "solver": j["solver"], "variant": j.get("variant"), "status": r.get("status"),
                "wall_s": r.get("wall_s"), "solve_wall_s": r.get("solve_wall_s"), "stats": r.get("stats"),
                "VALID": r.get("VALID"), "error": r.get("error"), "pid": r.get("pid", pid_by_job.get(jid)),
                "configure": j.get("configure", {}), "perm_seed": j.get("perm_seed", 0),
                "reorder_seed": j.get("reorder_seed", 0), "phase_mode": j.get("phase_mode", "none"),
                "cube": j.get("cube"), "with_proof": j.get("with_proof", False),
                "note": j.get("note", ""),
            }
            if e["status"] == "SAT" and r.get("model"):
                e["witness"] = f"witnesses/{jid}.json"
                e["mask_hex"] = r["model"].get("mask_hex")
                e["full_lines"] = r["model"].get("full_lines")
                e["z_lines"] = r["model"].get("z_lines")
            if r.get("proof"):
                e["proof"] = r["proof"]
            entries[jid] = e
            continue
        logf = logdir / f"{jid}.out"
        if logf.exists():
            pid = pid_by_job.get(jid)
            cm = cpu_mem.get(pid, {}) if pid else {}
            wall = round(cut - logf.stat().st_ctime, 2)
            entries[jid] = {
                "id": jid, "solver": j["solver"], "variant": j.get("variant"), "status": "TIMEOUT_HARDCUT",
                "wall_s": wall, "stats": None, "VALID": None, "pid": pid,
                "cpu_s": cm.get("cpu_s"), "rss_mb": cm.get("rss_mb"),
                "configure": j.get("configure", {}), "perm_seed": j.get("perm_seed", 0),
                "reorder_seed": j.get("reorder_seed", 0), "phase_mode": j.get("phase_mode", "none"),
                "cube": j.get("cube"), "with_proof": j.get("with_proof", False),
                "note": "live at hard cutoff; launcher killed it; solver gave no final result; UNKNOWN, not UNSAT. conflicts not exposed by PySAT live process.",
            }
        else:
            entries[jid] = {
                "id": jid, "solver": j["solver"], "variant": j.get("variant"), "status": "NOT_STARTED",
                "wall_s": 0.0, "stats": None, "VALID": None,
                "configure": j.get("configure", {}), "cube": j.get("cube"),
                "note": "queued behind 22-way concurrency cap; never launched before hard cutoff",
            }
    counts = {}
    for e in entries.values():
        counts[e["status"]] = counts.get(e["status"], 0) + 1
    summary = {
        "tag": args.tag, "hard_cutoff_local": cut_str, "cutoff_epoch": cut,
        "launched_processes_killed": len(workers) if not args.no_kill else 0,
        "remaining_our_processes": remaining,
        "counts": counts, "entries": entries,
        "note": "TIMEOUT_HARDCUT / NOT_STARTED are UNKNOWN, never UNSAT. UNSAT entries are solver-reported (no DRAT proof in these runs). SAT entries validated in worker; witness files under witnesses/.",
    }
    out = HERE / f"summary_{args.tag}_hardcut.json"
    out.write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    (HERE / f"summary_{args.tag}.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    print("counts", counts)
    for jid, e in entries.items():
        print(f"{jid:38s} {e['status']:16s} solver={e['solver']:12s} var={e['variant']:11s} wall={e.get('wall_s')} cpu={e.get('cpu_s')} stats={e.get('stats')}")


if __name__ == "__main__":
    main()
