"""Run SAT attempts with a real wall-clock bound (subprocess hard kill).

pysat's cooperative interrupt() did not take effect on Cadical195 in this
environment (a 240 s in-process budget was still solving at 315 s), so the only
honest bound is to kill the child process.  A killed child is recorded as
UNKNOWN, never as UNSAT.

Runs two things:
  * positive control, k = 2 (2-ovoids are known to exist)
  * the real question, k = 3

Writes sat_results.json and merges into result.json["stages"]["sat"].

Usage:
    PYTHONPATH=/tmp/satlib python run_sat_bounded.py 150
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "result.json")


def run_child(k: int, solver: str, encoding: str, budget: float) -> dict:
    cmd = [sys.executable, "sat_attempt.py", "--solver", solver,
           "--encoding", encoding, "--k", str(k)]
    t0 = time.time()
    rec: dict = {"k": k, "solver": solver, "encoding": encoding,
                 "budget_seconds": budget, "command": " ".join(cmd)}
    try:
        p = subprocess.run(cmd, cwd=HERE, capture_output=True, text=True,
                           timeout=budget)
        rec["seconds"] = round(time.time() - t0, 2)
        rec["child_exit_code"] = p.returncode
        payload = None
        for line in p.stdout.splitlines():
            if line.startswith("SATRUN_JSON "):
                payload = json.loads(line[len("SATRUN_JSON "):])
        rec["child_report"] = payload
        rec["status"] = (payload or {}).get("status", "NO_REPORT")
        if p.returncode != 0:
            rec["stderr_tail"] = p.stderr[-800:]
    except subprocess.TimeoutExpired:
        rec["seconds"] = round(time.time() - t0, 2)
        rec["status"] = "UNKNOWN"
        rec["killed"] = True
        rec["reason"] = (f"hard-killed at the {budget:g}s wall-clock budget; the child "
                         "never returned. UNKNOWN, not UNSAT.")
        path = os.path.join(HERE, "sat_run.json")
        if os.path.exists(path):
            with open(path, encoding="utf-8") as fh:
                rec["child_report_before_kill"] = json.load(fh)
    return rec


def main() -> None:
    budget = float(sys.argv[1]) if len(sys.argv) > 1 else 150.0
    results: dict = {
        "note": ("SAT attack. Bounds are enforced by killing the child process; a killed "
                 "run is UNKNOWN, never UNSAT."),
        "runs": [],
    }

    ctl = run_child(k=2, solver="cadical195", encoding="seqcounter",
                    budget=min(60.0, budget))
    ctl["purpose"] = ("positive control: can the SAT encoding/solver find a known-feasible "
                      "object (a 2-ovoid)?")
    ctl["control_passed"] = bool(
        ctl.get("status") == "SAT"
        and (ctl.get("child_report") or {}).get("solution_check", {}).get("verified"))
    results["runs"].append(ctl)

    main_run = run_child(k=3, solver="cadical195", encoding="seqcounter", budget=budget)
    main_run["purpose"] = "the actual 3-ovoid question"
    results["runs"].append(main_run)
    results["main_outcome"] = main_run["status"]

    with open(os.path.join(HERE, "sat_results.json"), "w", encoding="utf-8") as fh:
        json.dump(results, fh, indent=1)
        fh.write("\n")

    res = {"stages": {}}
    if os.path.exists(RES):
        with open(RES, encoding="utf-8") as fh:
            res = json.load(fh)
    sat = res["stages"].setdefault("sat", {})
    sat.update({
        "ran": True,
        "pysat": ("1.9.dev25 installed from the wheel cache with pip --target "
                  "/tmp/satlib; the repository environment was not modified"),
        "bound_enforcement": ("subprocess hard kill: pysat interrupt() did not fire on "
                              "Cadical195 in this environment"),
        "size_constraint_implied": True,
        "runs": results["runs"],
        "outcome": results["main_outcome"],
        "verdict_note": ("SAT would settle the question affirmatively (a verified model is "
                         "a 3-ovoid). UNKNOWN is not a result."),
    })
    with open(RES, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
        fh.write("\n")

    print(json.dumps({str(r["k"]): {k: r[k] for k in ("status", "seconds", "killed")
                                    if k in r} for r in results["runs"]}, indent=1))


if __name__ == "__main__":
    main()
