#!/usr/bin/env python3
"""Enumerate or probe the B_pseudo quotient system with OR-Tools CP-SAT."""
from __future__ import annotations
import argparse
import json
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
OUT = HERE / "out"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--time-limit", type=float, default=15.0)
    ap.add_argument("--limit", type=int, default=100000)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--forced", default="")
    args = ap.parse_args()
    from ortools.sat.python import cp_model
    system = json.loads((OUT / "B_system.json").read_text())
    n = system["nvars"]
    model = cp_model.CpModel()
    x = [model.NewBoolVar(f"x{i}") for i in range(n)]
    for row in system["point_rows"]:
        model.Add(sum(x[v] for v in row["vars"]) == 2)
    # redundant integer size equality (implied; helps propagation)
    model.Add(sum(system["var_sizes"][i] * x[i] for i in range(n)) == 100)
    forced = {}
    if args.forced:
        for item in args.forced.split(","):
            k, val = item.split("=")
            forced[int(k)] = int(val)
            model.Add(x[int(k)] == int(val))
    sols = []
    t0 = time.time()

    class CB(cp_model.CpSolverSolutionCallback):
        def __init__(self):
            super().__init__()
            self.count = 0

        def on_solution_callback(self):
            self.count += 1
            if self.count <= args.limit:
                sols.append("".join(str(self.Value(x[i])) for i in range(n)))
            if self.count >= args.limit or time.time() - t0 > args.time_limit:
                self.StopSearch()

    cb = CB()
    solver = cp_model.CpSolver()
    solver.parameters.enumerate_all_solutions = True
    solver.parameters.num_search_workers = args.workers
    solver.parameters.random_seed = args.seed
    solver.parameters.max_time_in_seconds = args.time_limit + 10
    # do not set max_time low: callback enforces wall limit, satisfying StopSearch
    status = solver.Solve(model, cb)
    elapsed = time.time() - t0
    out_sol = OUT / f"sol_cpsat_{args.tag}.txt"
    out_sol.write_text("\n".join(sols) + ("\n" if sols else ""))
    log = dict(solver="cpsat-enumerate", forced=args.forced, status=solver.StatusName(status),
               models=cb.count, stored=len(sols), elapsed_s=elapsed,
               workers=args.workers, seed=args.seed,
               conflicts=solver.NumConflicts(), branches=solver.NumBranches())
    (OUT / f"log_cpsat_{args.tag}.json").write_text(json.dumps(log, indent=1) + "\n")
    print(f"[cpsat {args.tag}] status={solver.StatusName(status)} models={cb.count} elapsed={elapsed:.3f}s", flush=True)
    print(json.dumps(log), flush=True)


if __name__ == "__main__":
    main()
