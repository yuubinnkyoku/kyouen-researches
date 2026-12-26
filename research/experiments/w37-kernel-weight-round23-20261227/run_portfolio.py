#!/usr/bin/env python3
"""Launch bounded S40 arms in parallel, one OS process/solver core per arm."""
from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARMS = [
    ("S40_direct_cadical195", "direct", "cadical195"),
    ("S40_totalizer_cadical195", "totalizer", "cadical195"),
    ("S40_totalizer_maplecm", "totalizer", "maplecm"),
    ("S40_direct_glucose42", "direct", "glucose42"),
]


def main():
    secs = float(sys.argv[1]) if len(sys.argv) > 1 else 660.0
    logs = HERE / "logs"
    logs.mkdir(exist_ok=True)
    procs = []
    t0 = time.time()
    for tag, enc, solvername in ARMS:
        cmd = [sys.executable, str(HERE / "run_solver.py"), "--encoding", enc, "--solver", solvername,
               "--S", "40", "--secs", str(secs), "--tag", tag, "--proof"]
        logf = open(logs / f"{tag}.log", "w", encoding="utf-8")
        p = subprocess.Popen(cmd, cwd=str(HERE), stdout=logf, stderr=subprocess.STDOUT)
        procs.append((tag, p, logf))
        print(f"launched {tag} pid={p.pid} enc={enc} solver={solvername} limit={secs}", flush=True)
    summary = []
    # Inner solvers are bounded by their own timer; allow 45s for startup/teardown.
    deadline = t0 + secs + 45
    for tag, p, logf in procs:
        rem = max(0.0, deadline - time.time())
        try:
            rc = p.wait(timeout=rem)
        except subprocess.TimeoutExpired:
            p.kill()
            rc = p.wait()
        logf.close()
        sp = HERE / "results" / f"{tag}.json"
        rec = json.loads(sp.read_text()) if sp.exists() else {"state": "missing"}
        summary.append(dict(tag=tag, rc=rc, status=rec.get("status", rec.get("state")),
                            wall=rec.get("total_s"), solve_s=rec.get("solve_s"), stats=rec.get("stats"),
                            proof_path=rec.get("proof_path")))
    (HERE / "portfolio_summary.json").write_text(json.dumps(dict(started_epoch=t0, limit_s=secs,
                                                                 elapsed_s=round(time.time() - t0, 3), arms=summary), indent=1) + "\n")
    print("PORTFOLIO_DONE", json.dumps(summary), flush=True)


if __name__ == "__main__":
    main()
