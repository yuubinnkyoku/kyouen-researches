#!/usr/bin/env python3
"""OR-Tools CP-SAT feasibility (or multi-solution) probe for a quotient m2 cell."""
from __future__ import annotations
import argparse
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import Geo, sha_sorted  # noqa: E402
from ortools.sat.python import cp_model  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cell")
    ap.add_argument("--time-limit", type=float, default=180.0)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--objective", choices=["none", "random", "minlines", "maxlines"], default="none")
    ap.add_argument("--enumerate", action="store_true")
    ap.add_argument("--max-solutions", type=int, default=0)
    ap.add_argument("--log-progress", action="store_true")
    args = ap.parse_args()
    t0 = time.time()
    g = Geo(args.cell, m=2)
    mod = g.mod
    model = cp_model.CpModel()
    x = [model.NewBoolVar("x%d" % i) for i in range(mod.nvars)]
    for rhs, terms in mod.cons:
        model.Add(sum(w * x[v] for v, w in terms) == rhs)
    obj = 0
    if args.objective == "random":
        import random
        rng = random.Random(args.seed)
        obj = sum(rng.randint(1, 100) * x[i] for i in range(mod.nvars))
        model.Maximize(obj)
    elif args.objective == "minlines":
        model.Minimize(sum(x))
    elif args.objective == "maxlines":
        model.Maximize(sum(x))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = args.time_limit
    solver.parameters.num_search_workers = args.workers
    solver.parameters.random_seed = args.seed
    if args.enumerate:
        solver.parameters.enumerate_all_solutions = True
        solver.parameters.num_search_workers = 1
    solver.parameters.log_search_progress = args.log_progress
    if args.log_progress:
        solver.parameters.log_to_stdout = True
    solutions = []
    if args.enumerate or args.max_solutions > 0:
        class CB(cp_model.CpSolverSolutionCallback):
            def __init__(self):
                super().__init__()
                self.n = 0
            def on_solution_callback(self):
                self.n += 1
                sol = [i for i in range(mod.nvars) if self.Value(x[i]) == 1]
                solutions.append(sol)
                if args.max_solutions and self.n >= args.max_solutions:
                    self.StopSearch()
        cb = CB()
        status = solver.Solve(model, cb)
    else:
        status = solver.Solve(model)
    stname = solver.StatusName(status)
    res = dict(cell=args.cell, tag=args.tag, solver="ortools_cp_sat", status=stname,
               wall_status=int(status), time_limit=args.time_limit, workers=args.workers,
               seed=args.seed, objective=args.objective, elapsed_s=round(time.time() - t0, 3),
               nvars=mod.nvars, ncons=len(mod.cons), solutions_found=len(solutions))
    if solutions:
        S = g.expand([1 if i in set(sol) else 0 for i in range(mod.nvars)])
        assert len(S) == 100
        v = g.verify(S)  # includes invariance
        p = g.profile(S)
        res["verification"] = v
        res["profile_label"] = p["profile_label"]
        res["histogram"] = p["compact"]
        res["adjacent_hist"] = p["adjacent_common_neighbor_hist"]
        res["degree_hist"] = p["degree_histogram"]
        res["sha256"] = sha_sorted(S)
        res["solution"] = S
        res["all_solutions"] = [[g.expand([1 if i in set(sol) else 0 for i in range(mod.nvars)]) for sol in solutions]] if False else None
        if args.enumerate or args.max_solutions > 0:
            res["all_solutions"] = [g.expand([1 if i in set(sol) else 0 for i in range(mod.nvars)]) for sol in solutions]
    out = HERE / "out" / ("cpsat_%s.json" % args.tag)
    out.write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps({k: v for k, v in res.items() if k not in ("solution", "all_solutions")}, indent=1))


if __name__ == "__main__":
    main()
