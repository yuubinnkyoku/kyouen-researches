#!/usr/bin/env python3
"""Run all 25 (pattern x rep) compact CP-SAT cases; write per-case JSON + summary."""
from __future__ import annotations
import json, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import structure17 as S

OUT = HERE / "output"
PS = OUT / "cpsat"
PS.mkdir(parents=True, exist_ok=True)


def main():
    workers = sys.argv[1] if len(sys.argv) > 1 else "8"
    seconds = sys.argv[2] if len(sys.argv) > 2 else "120"
    extra = sys.argv[3:]  # e.g. --no-edge
    rows = []
    t0 = time.time()
    for pname in S.PATTERNS:
        for rep in S.REPS:
            name = f"{pname}_{rep[0]}{rep[1]}"
            out = PS / f"{name}.json"
            cmd = [sys.executable, str(HERE / "pattern_model.py"), "--pattern", pname,
                   "--rep", f"{rep[0]},{rep[1]}", "--workers", workers,
                   "--seconds", seconds, "--out", str(out)] + extra
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=float(seconds) + 180)
            if r.returncode != 0:
                print("FAILED", name, r.stdout[-500:], r.stderr[-1500:], flush=True)
                raise SystemExit(1)
            rec = json.loads(out.read_text())
            rows.append(rec)
            print(f"{name}: {rec['status']} solve={rec['solve_s']} wall={rec['wall_s']} conflicts={rec['conflicts']} branches={rec['branches']}", flush=True)
    summary = dict(
        scope="a=17 nonpartial trades, compact pattern reduction: 5 degree patterns x 5 H-orbit R-pair reps on normalized double point p0=0, A-pair line0,line1",
        workers=int(workers), internal_limit_s=float(seconds), extra=extra,
        total_wall_s=round(time.time() - t0, 2),
        cases=[{k: r[k] for k in ("pattern", "rep", "status", "wall_s", "solve_s", "conflicts", "branches", "nP", "nN", "shared", "nmodel_vars", "nmodel_constraints")} for r in rows],
        all_infeasible=all(r["status"] == "INFEASIBLE" for r in rows),
        any_found=any(r.get("FOUND") for r in rows),
    )
    suffix = "" if not extra else "_" + "_".join(x.strip("-") for x in extra)
    (OUT / f"compact_results{suffix}.json").write_text(json.dumps(summary, indent=1) + "\n")
    print("ALL INFEASIBLE" if summary["all_infeasible"] else "NOT ALL INFEASIBLE", "total", summary["total_wall_s"], flush=True)


if __name__ == "__main__":
    main()
