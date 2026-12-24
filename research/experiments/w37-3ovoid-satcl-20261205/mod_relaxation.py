"""0/1-constrained modular relaxations of the m=4 system (new obstruction route).

Exact: find x in {0,1}^300 with A x = 2*1 (800 rows, each row has 6 lines).
mod-3 relaxation: A x = 2*1 (mod 3)  <=> each row sum in {2,5} (since row
   has 6 entries).  Any exact solution satisfies this.
mod-4 relaxation on c = 1-x: each row sum of c in {0,4} (since A c = 4).
If either relaxation is INFEASIBLE, m=4 is infeasible (exact obstruction).
"""
import argparse, json, os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "w37-3ovoid-plane-20261205"))
import wplane
from extend_cnf import plane_lines_cache

fix = json.load(open(os.path.join(HERE, "output", "dual_q7_m2.json")))
fixed = set(fix["solution"]); q = fix["q"]
geo = wplane.build(q); nl = len(geo["iso_lines"])
free = [i for i in range(nl) if i not in fixed]
n = geo["n"]; pl = plane_lines_cache(geo)

rows = []  # list of lists of free-column indices
for p in range(n):
    rows.append([ri for ri, L in enumerate(free) if p in geo["iso_lines"][L]])
for pi in range(n):
    rows.append([ri for ri, L in enumerate(free) if free[ri] in pl[pi]])
print("rows", len(rows), "cols", len(free), "row sizes", set(len(r) for r in rows), flush=True)

def solve(mode, allowed, time_s):
    from ortools.sat.python import cp_model
    model = cp_model.CpModel()
    x = [model.NewBoolVar(f"x{i}") for i in range(len(free))]
    dom = cp_model.Domain.FromValues(allowed)
    for r in rows:
        model.AddLinearExpressionInDomain(sum(x[i] for i in r), dom)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = time_s
    solver.parameters.num_search_workers = 8
    t0 = time.time()
    st = solver.Solve(model)
    wall = round(time.time() - t0, 2)
    sname = solver.StatusName(st)
    rec = {"mode": mode, "allowed_row_sums": allowed, "status": sname, "wall_s": wall}
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        rec["solution"] = [i for i in range(len(free)) if solver.Value(x[i]) == 1]
    return rec

ap = argparse.ArgumentParser()
ap.add_argument("--time", type=float, default=120.0)
a = ap.parse_args()
res = {}
res["mod3"] = solve("mod3", [2, 5], a.time)
print("mod3:", res["mod3"]["status"], res["mod3"]["wall_s"], flush=True)
res["mod4"] = solve("mod4", [0, 4], a.time)
print("mod4:", res["mod4"]["status"], res["mod4"]["wall_s"], flush=True)
json.dump(res, open(os.path.join(HERE, "output", "mod_relaxation.json"), "w"), indent=1)
print("saved", flush=True)
