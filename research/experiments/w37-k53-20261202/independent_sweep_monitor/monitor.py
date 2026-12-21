"""Passive monitor for the parent's long CDCL sweep over the 86 k=53 orbits.

Read-only with respect to ``independent_sat/``: this script only *reads*
``results_long.jsonl``.  Every snapshot is appended to ``progress_log.jsonl`` in this
directory (the only place this task writes).  It never signals, kills or restarts the
parent's job.

usage:
    python monitor.py                 # one snapshot
    python monitor.py --loop --interval 175 --samples 12
"""
import argparse
import datetime
import json
import os
import statistics
import subprocess
import sys
import time

sys.dont_write_bytecode = True  # never create __pycache__ outside this directory

HERE = os.path.dirname(os.path.abspath(__file__))
SAT_DIR = os.path.abspath(os.path.join(HERE, "..", "independent_sat"))
RESULTS = os.path.join(SAT_DIR, "results_long.jsonl")
LOG = os.path.join(HERE, "progress_log.jsonl")
TOTAL_ORBITS = 86          # number of triple-orbit representatives (reps_m3.txt)
STATUSES = ("SAT", "UNSAT", "UNKNOWN", "ERROR", "KILLED")


def now_iso():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def live_python_count():
    """Number of live python.exe processes, or None if the query fails."""
    try:
        p = subprocess.run(["tasklist", "/FI", "IMAGENAME eq python.exe", "/FO", "CSV", "/NH"],
                           capture_output=True, text=True, timeout=20)
        return sum(1 for ln in p.stdout.splitlines() if ln.upper().startswith('"PYTHON'))
    except Exception:
        return None


def read_records():
    recs, bad = [], 0
    if not os.path.exists(RESULTS):
        return recs, bad
    with open(RESULTS, "r", encoding="utf-8", errors="replace") as f:
        for ln in f:
            ln = ln.strip()
            if not ln:
                continue
            try:
                recs.append(json.loads(ln))
            except Exception:
                bad += 1
    return recs, bad


def snapshot(prev_orbits):
    recs, bad = read_records()
    by_orbit = {}
    for r in recs:                      # last record per orbit wins
        if isinstance(r.get("orbit"), int):
            by_orbit[r["orbit"]] = r
    status = {s: 0 for s in STATUSES}
    for r in by_orbit.values():
        status[r.get("status", "?")] = status.get(r.get("status", "?"), 0) + 1
    confs = [int(r.get("conf_budget_used") or 0) for r in by_orbit.values()]
    secs = [float(r.get("seconds") or 0.0) for r in by_orbit.values()]
    rate = [c / s for c, s in zip(confs, secs) if s > 0 and c > 0]
    age = None
    if os.path.exists(RESULTS):
        age = round(time.time() - os.path.getmtime(RESULTS), 1)
    new = sorted(set(by_orbit) - prev_orbits)
    return {
        "ts": now_iso(),
        "epoch": round(time.time(), 1),
        "results_file_age_s": age,
        "n_raw_lines": len(recs),
        "n_records": len(by_orbit),
        "n_duplicates": len(recs) - len(by_orbit),
        "n_unparsable": bad,
        "orbits_covered": len(by_orbit),
        "orbits_total": TOTAL_ORBITS,
        "coverage_frac": round(len(by_orbit) / TOTAL_ORBITS, 4),
        "status_counts": status,
        "conflicts_total": sum(confs),
        "cpu_seconds_total": round(sum(secs), 1),
        "conf_per_record": {
            "min": min(confs) if confs else None,
            "median": round(statistics.median(confs), 0) if confs else None,
            "max": max(confs) if confs else None,
        },
        "seconds_per_record": {
            "min": round(min(secs), 1) if secs else None,
            "median": round(statistics.median(secs), 1) if secs else None,
            "max": round(max(secs), 1) if secs else None,
        },
        "conf_per_sec": {
            "median": round(statistics.median(rate), 1) if rate else None,
            "aggregate": round(sum(confs) / sum(secs), 1) if sum(secs) else None,
        },
        "python_processes": live_python_count(),
        "new_orbits": [{"orbit": i, "tag": by_orbit[i].get("tag"),
                        "status": by_orbit[i].get("status"),
                        "seconds": by_orbit[i].get("seconds"),
                        "conf": by_orbit[i].get("conf_budget_used")}
                       for i in new],
        "resolved_orbits": [{"orbit": i, "tag": by_orbit[i].get("tag"),
                             "status": by_orbit[i].get("status"),
                             "size": by_orbit[i].get("size"),
                             "blocking": by_orbit[i].get("blocking")}
                            for i in sorted(by_orbit)
                            if by_orbit[i].get("status") in ("SAT", "UNSAT", "ERROR", "KILLED")],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--loop", action="store_true")
    ap.add_argument("--interval", type=float, default=175.0)
    ap.add_argument("--samples", type=int, default=12)
    a = ap.parse_args()

    prev = set()
    n = 0
    while True:
        snap = snapshot(prev)
        prev = set(i["orbit"] for i in snap["new_orbits"]) | prev
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(json.dumps(snap, ensure_ascii=False) + "\n")
        print("%s  recs=%2d/%d %s  conf=%s  cpu=%ss  rate=%s c/s  age=%ss  new=%s"
              % (snap["ts"], snap["n_records"], snap["orbits_total"],
                 snap["status_counts"], snap["conflicts_total"],
                 snap["cpu_seconds_total"], snap["conf_per_sec"]["aggregate"],
                 snap["results_file_age_s"], [d["orbit"] for d in snap["new_orbits"]]),
              flush=True)
        n += 1
        if not a.loop or (a.samples and n >= a.samples):
            break
        time.sleep(a.interval)


if __name__ == "__main__":
    main()
