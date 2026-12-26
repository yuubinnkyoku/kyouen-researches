#!/usr/bin/env python3
"""Run independent PySAT cross-checks for all 15 normalised cases, guarded."""
from __future__ import annotations
import argparse
import concurrent.futures
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from guarded import run_guarded  # noqa: E402
from compact_model import REPS  # noqa: E402

OUT = HERE / "output"
LOG = HERE / "logs"


def task(args):
    n2, rep, solver, use_proof = args
    tag = f"sat_a16_n{n2}_rep{rep[0]}{rep[1]}_{solver}"
    out = OUT / f"{tag}.json"
    cmd = [sys.executable, str(HERE / "sat_crosscheck.py"), "--n2", str(n2),
           "--rep", f"{rep[0]},{rep[1]}", "--solver", solver, "--out", str(out)]
    if use_proof:
        cmd.append("--proof")
    meta = run_guarded(cmd, HERE, timeout=60, rss_cap_mb=2048, out_prefix=LOG / tag)
    rec = json.loads(out.read_text()) if out.exists() else {"status": "NO_RESULT"}
    return dict(tag=tag, n2=n2, rep=list(rep), solver=solver, guard=meta, result=rec)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--solvers", default="cadical153")
    ap.add_argument("--proof-solvers", default="cadical153")
    ap.add_argument("--parallel", type=int, default=8)
    ap.add_argument("--n2", default="1,2,3")
    args = ap.parse_args()
    OUT.mkdir(exist_ok=True)
    LOG.mkdir(exist_ok=True)
    solvers = args.solvers.split(",")
    proof_solvers = set(args.proof_solvers.split(",")) if args.proof_solvers else set()
    n2s = [int(x) for x in args.n2.split(",")]
    tasks = [(n2, rep, solver, solver in proof_solvers) for n2 in n2s for rep in REPS for solver in solvers]
    t0 = time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.parallel) as ex:
        rows = list(ex.map(task, tasks))
        for row in rows:
            rec = row["result"]
            print(f"[{time.strftime('%H:%M:%S')}] {row['tag']}: {rec.get('status')} "
                  f"wall={rec.get('wall_s')} cnf=({rec.get('cnf_vars')}v,{rec.get('cnf_clauses')}c) "
                  f"guard={row['guard']['elapsed_s']}s kill={row['guard']['externally_killed']}", flush=True)
    summary = dict(solvers=solvers, n2=n2s, wall_s=round(time.time() - t0, 2), rows=rows)
    (OUT / f"suite_sat_{'_'.join(solvers)}.json").write_text(json.dumps(summary, indent=1) + "\n")
    print("SAT SUITE done", round(time.time() - t0, 2), "s", flush=True)


if __name__ == "__main__":
    main()
