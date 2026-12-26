#!/usr/bin/env python3
"""Run a matrix of compact CP-SAT cases with external wall/RSS guards."""
from __future__ import annotations
import argparse
import concurrent.futures
import json
import sys
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from guarded import run_guarded  # noqa: E402
from compact_model import REPS  # noqa: E402

OUT = HERE / "output"
LOG = HERE / "logs"
PRINT_LOCK = threading.Lock()


def run_case(task):
    name, n2, rep, workers, seconds, seed, ext_timeout, rss_cap = task
    tag = f"a16_n{n2}_rep{rep[0]}{rep[1]}_{name}"
    out_json = OUT / f"{tag}.json"
    out_prefix = LOG / tag
    cmd = [
        sys.executable, str(HERE / "compact_model.py"),
        "--n2", str(n2), "--rep", f"{rep[0]},{rep[1]}",
        "--workers", str(workers), "--seconds", str(seconds),
        "--seed", str(seed), "--out", str(out_json), "--log",
    ]
    # guarded.run writes the guard metadata; solver JSON is written by solver.
    meta = run_guarded(cmd, HERE, timeout=ext_timeout, rss_cap_mb=rss_cap, out_prefix=out_prefix)
    rec = None
    if out_json.exists():
        try:
            rec = json.loads(out_json.read_text())
        except Exception as e:
            rec = {"parse_error": str(e)}
    row = dict(tag=tag, n2=n2, rep=list(rep), seed=seed, workers=workers, internal_s=seconds,
               ext_timeout=ext_timeout, guard=meta, result=rec)
    with PRINT_LOCK:
        status = rec.get("status", "NO_RESULT") if isinstance(rec, dict) else "NO_RESULT"
        print(f"[{time.strftime('%H:%M:%S')}] {tag}: status={status} wall={meta['elapsed_s']}s "
              f"peak={meta['peak_rss_tree_mb']}MB kill={meta['externally_killed']} "
              f"solver_wall={rec.get('wall_s') if isinstance(rec, dict) else None}", flush=True)
    return row


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True)
    ap.add_argument("--n2", type=str, required=True, help="comma list e.g. 1,2,3")
    ap.add_argument("--reps", type=str, default="2,3;2,4;2,6;2,7;4,6")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--seconds", type=float, default=60.0)
    ap.add_argument("--ext-pad", type=float, default=15.0)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--parallel", type=int, default=4)
    ap.add_argument("--rss-mb", type=int, default=3072)
    args = ap.parse_args()
    OUT.mkdir(exist_ok=True)
    LOG.mkdir(exist_ok=True)
    ns = [int(x) for x in args.n2.split(",")]
    reps = [tuple(int(v) for v in s.split(",")) for s in args.reps.split(";")]
    assert all(r in REPS for r in reps)
    tasks = []
    for n2 in ns:
        for rep in reps:
            tasks.append((args.name, n2, rep, args.workers, args.seconds, args.seed,
                          args.seconds + args.ext_pad, args.rss_mb))
    t0 = time.time()
    rows = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.parallel) as ex:
        for row in ex.map(run_case, tasks):
            rows.append(row)
    summary = dict(suite=args.name, n2=ns, reps=[list(r) for r in reps], workers=args.workers,
                   internal_s=args.seconds, seed=args.seed, wall_s=round(time.time() - t0, 3),
                   rows=rows)
    (OUT / f"suite_{args.name}.json").write_text(json.dumps(summary, indent=1) + "\n")
    print("SUITE", args.name, "done in", round(time.time() - t0, 2), "s")
    for row in rows:
        rec = row["result"] if isinstance(row["result"], dict) else {}
        print(row["tag"], rec.get("status"), rec.get("wall_s"), "conflicts", rec.get("conflicts"), "kill", row["guard"]["externally_killed"])


if __name__ == "__main__":
    main()
