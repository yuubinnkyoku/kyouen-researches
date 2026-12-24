"""CP-SAT (OR-Tools) feasibility for the m=4 fixed 2-cover extension.

Same instance as milp_m4.py / exact_cover_m4.py: 300 free lines, 400 point
rows + 400 plane rows, each requiring exactly 2 selected free lines.
CP-SAT is a stronger combinatorial solver than HiGHS for this 0/1 system.

    python cpsat_m4.py --fix output/dual_q7_m2.json --m 4 --time 300
"""

import argparse, json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "w37-3ovoid-plane-20261205"))
import wplane
from extend_cnf import plane_lines_cache

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=0)
    ap.add_argument("--fix", default="")
    ap.add_argument("--m", type=int, default=4)
    ap.add_argument("--time", type=float, default=300.0)
    ap.add_argument("--out", default="")
    a = ap.parse_args()

    fixrec = json.load(open(a.fix))
    fixed = set(fixrec["solution"])
    if not a.q: a.q = fixrec["q"]
    geo = wplane.build(a.q)
    nl = len(geo["iso_lines"])
    free = [i for i in range(nl) if i not in fixed]
    n = geo["n"]
    pl = plane_lines_cache(geo)
    demand = a.m - 2

    from ortools.sat.python import cp_model
    model = cp_model.CpModel()
    x = [model.NewBoolVar(f"x{i}") for i in range(len(free))]
    # point rows
    for p in range(n):
        idx = [ri for ri, L in enumerate(free) if p in geo["iso_lines"][L]]
        model.Add(sum(x[ri] for ri in idx) == demand)
    # plane rows
    for pi in range(n):
        idx = [ri for ri, L in enumerate(free) if L in pl[pi]]
        model.Add(sum(x[ri] for ri in idx) == demand)

    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = a.time
    solver.parameters.num_search_workers = 8
    t0 = time.time()
    status = solver.Solve(model)
    wall = round(time.time() - t0, 2)
    st = solver.StatusName(status)
    rec = {"q": a.q, "m": a.m, "fix": a.fix, "method": "CP-SAT (OR-Tools)",
           "free_lines": len(free), "point_rows": n, "plane_rows": n,
           "demand": demand, "status": st, "wall_s": wall}
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sel = [free[i] for i in range(len(free)) if solver.Value(x[i]) == 1]
        Y = set(fixed) | set(sel)
        prof = {}
        for p in range(n):
            k = sum(1 for li in geo["lines_through"][p] if li in Y)
            prof[k] = prof.get(k, 0) + 1
        plprof = {}
        for pi in range(n):
            k = sum(1 for L in pl[pi] if L in Y)
            plprof[k] = plprof.get(k, 0) + 1
        rec["selected_free"] = len(sel)
        rec["total_size"] = len(Y)
        rec["point_profile"] = {str(k): c for k, c in sorted(prof.items())}
        rec["plane_profile"] = {str(k): c for k, c in sorted(plprof.items())}
        rec["solution"] = sorted(Y)
    if a.out:
        os.makedirs(os.path.dirname(a.out), exist_ok=True)
        json.dump(rec, open(a.out, "w"), indent=1)
    print(json.dumps({k: rec[k] for k in rec if k != "solution"}, indent=1))
    return 0

if __name__ == "__main__":
    sys.exit(main())
