#!/usr/bin/env python3
"""Enumerate B_pseudo-invariant line-side m=2 covers of W(3,7) with PySAT.

The quotient system has 204 Boolean orbit variables and 200 point-orbit
equations, each an exact-2-of-8 constraint.  (The size equation is their
4-weighted sum and therefore redundant; every decoded model is nevertheless
verified against the full 400-point geometry.)

This is an independent solver / encoding from the tracked custom C enumerator.
Only writes under scratch/alt-round17/.
"""
from __future__ import annotations
import argparse
import itertools
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
OUT = HERE / "out"


def build_clauses(system, forced: dict[int, int], fixedsum: int | None = None):
    n = system["nvars"]
    clauses = []
    for row in system["point_rows"]:
        vs = row["vars"]
        assert len(vs) == 8
        # at most 2 true
        for a, b, c in itertools.combinations(vs, 3):
            clauses.append([-(a + 1), -(b + 1), -(c + 1)])
        # at least 2 true: every 7-subset contains a true variable
        for i in range(8):
            clauses.append([v + 1 for j, v in enumerate(vs) if j != i])
    for v, val in forced.items():
        clauses.append([v + 1 if val else -(v + 1)])
    if fixedsum is not None:
        fv = system["fixed_vars"]
        k = fixedsum
        if k < 0 or k > len(fv):
            clauses.append([])  # trivially unsat
        else:
            # at most k true: every (k+1)-subset has a false
            for comb in itertools.combinations(fv, k + 1):
                clauses.append([-(v + 1) for v in comb])
            # at least k true: every (len-k+1)-subset has a true
            for comb in itertools.combinations(fv, len(fv) - k + 1):
                clauses.append([v + 1 for v in comb])
    return clauses


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--solver", default="cadical195")
    ap.add_argument("--forced", default="", help="comma-separated v=0/1 units")
    ap.add_argument("--fixedsum", type=int, default=None, help="force exactly k of the 8 fixed-line variables")
    ap.add_argument("--tag", required=True)
    ap.add_argument("--time-limit", type=float, default=None)
    ap.add_argument("--limit", type=int, default=None, help="max models to collect")
    ap.add_argument("--block", action="store_true", help="add blocking clauses (default true unless --first)")
    ap.add_argument("--first", action="store_true", help="find only first model (no blocking loop)")
    args = ap.parse_args()

    system = json.loads((OUT / "B_system.json").read_text())
    n = system["nvars"]
    forced = {}
    if args.forced:
        for item in args.forced.split(","):
            k, val = item.split("=")
            forced[int(k)] = int(val)
    clauses = build_clauses(system, forced, args.fixedsum)
    out_sol = OUT / f"sol_{args.tag}.txt"
    out_log = OUT / f"log_{args.tag}.txt"
    from pysat.solvers import Solver
    t0 = time.time()
    count = 0
    status = "unknown"
    last_report = t0
    with Solver(name=args.solver, bootstrap_with=clauses) as s, \
         open(out_sol, "w", newline="\n") as fs, open(out_log, "w", newline="\n") as fl:
        while True:
            if args.time_limit is not None and time.time() - t0 > args.time_limit:
                status = "time_limit"
                break
            if not s.solve():
                status = "exhausted"
                break
            model = s.get_model()
            val = [0] * n
            for lit in model:
                if abs(lit) <= n:
                    val[abs(lit) - 1] = 1 if lit > 0 else 0
            assert all(v >= 0 for v in val)
            bits = "".join("1" if val[i] else "0" for i in range(n))
            fs.write(bits + "\n")
            count += 1
            if args.first:
                status = "first"
                break
            if args.limit is not None and count >= args.limit:
                status = "limit"
                break
            # block the exact full assignment
            s.add_clause([-i - 1 if val[i] else i + 1 for i in range(n)])
            now = time.time()
            if now - last_report >= 10.0:
                fl.write(f"progress t={now - t0:.2f}s models={count}\n")
                fl.flush()
                last_report = now
                print(f"[{args.tag}] t={now - t0:.2f}s models={count}", flush=True)
        elapsed = time.time() - t0
        fl.write(f"solver {args.solver}\n")
        fl.write(f"forced {args.forced}\n")
        fl.write(f"fixedsum {args.fixedsum}\n")
        fl.write(f"status {status}\n")
        fl.write(f"models {count}\n")
        fl.write(f"elapsed_s {elapsed:.6f}\n")
        fl.write(f"nvars {n}\n")
        fl.write(f"clauses {len(clauses)}\n")
        fl.flush()
        print(f"[{args.tag}] DONE status={status} models={count} elapsed={elapsed:.3f}s", flush=True)


if __name__ == "__main__":
    main()
