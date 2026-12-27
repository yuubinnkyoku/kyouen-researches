#!/usr/bin/env python3
"""Batch residual completion tests on distinct a42 R masks (one per D).

Usage: python batch_residual.py --solver cpsat --time-limit 30 --workers 2 --procs 8 \
         --reps all|all_partner|sample --out results/residual_a42_cpsat.jsonl
Each task is one distinct R = S0\D (D an 8-line intersection with a partner).
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import argparse, json, os, time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import residual as RR

_SPREADS = None
_LINES = None
_THROUGH = None


def init():
    global _SPREADS, _LINES, _THROUGH
    _SPREADS = json.load(open(RR.PACK))["spreads"]
    _LINES, _THROUGH = RR.load_geom()


def task(args):
    k, solver, tl, workers, seed, objective = args
    R, A, D = RR.get_R(_SPREADS, k)
    t0 = time.time()
    if solver == "cpsat":
        out = RR.solve_cpsat(_LINES, _THROUGH, R, tl, workers, seed, objective)
    elif solver == "highs":
        out = RR.solve_highs(_LINES, _THROUGH, R, tl, seed)
    else:
        out = RR.solve_sat(_LINES, _THROUGH, R, tl, seed)
    out["partner_k"] = k
    out["A"] = A
    out["D"] = D
    out["total_wall"] = time.time() - t0
    if "solution" in out:
        out["solution"].pop("C", None)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--solver", default="cpsat")
    ap.add_argument("--time-limit", type=float, default=30.0)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--procs", type=int, default=8)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--objective", default=None)
    ap.add_argument("--reps", default="all")
    ap.add_argument("--ks", default=None, help="comma separated partner indices")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    spreads = json.load(open(RR.PACK))["spreads"]
    S0 = set(spreads[8])
    partners = [i for i, T in enumerate(spreads) if len(S0 & set(T)) == 8]
    # representative partner for each distinct R (first partner with that D)
    byD = {}
    for i in partners:
        D = frozenset(S0 & set(spreads[i]))
        byD.setdefault(D, i)
    reps = [byD[D] for D in sorted(byD, key=lambda s: sorted(s))]
    if args.reps == "all":
        ks = reps
    elif args.reps == "all_partner":
        ks = partners
    elif args.reps == "sample":
        ks = [0, 1, 2, 3, 4, 9, 11, 14, 21, 22, 23, 24, 25, 26, 27]
    else:
        ks = reps
    if args.ks:
        ks = [int(x) for x in args.ks.split(",")]
    print(f"tasks {len(ks)} distinctR {len(reps)} solver {args.solver} tl {args.time_limit} workers {args.workers} procs {args.procs}", flush=True)
    outp = Path(args.out)
    outp.parent.mkdir(parents=True, exist_ok=True)
    tasks = [(k, args.solver, args.time_limit, args.workers, args.seed, args.objective) for k in ks]
    t0 = time.time()
    results = []
    with ProcessPoolExecutor(max_workers=args.procs, initializer=init) as ex:
        futs = {ex.submit(task, t): t for t in tasks}
        for fut in as_completed(futs):
            out = fut.result()
            results.append(out)
            with outp.open("a") as f:
                f.write(json.dumps(out) + "\n")
            print(f"{out['partner_k']:4d} {out['status']:10s} wall {out['wall']:.2f} branches {out.get('num_branches','-')} conflicts {out.get('num_conflicts','-')}", flush=True)
    print("TOTAL wall", time.time() - t0, flush=True)


if __name__ == "__main__":
    main()
