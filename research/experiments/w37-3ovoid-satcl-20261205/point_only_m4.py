"""Point-only reduction of m=4 (new structural result).

We proved rank(Ap) = rank(Aq) = rank([Ap;Aq]) = 225 and Aq = C Ap with
C*1 = 1. Hence for any x with Ap x = 2*1, Aq x = C Ap x = 2 C 1 = 2*1.
So the 400 plane constraints are redundant over Q given the 400 point
constraints.  Solve the point-only system with CP-SAT; validate the full
4-cover (points AND planes) independently.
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
n = geo["n"]; pl = plane_lines_cache(geo); F = len(free)

rows = [[ri for ri, L in enumerate(free) if p in geo["iso_lines"][L]] for p in range(n)]
rows_plane = [[ri for ri, L in enumerate(free) if free[ri] in pl[pi]] for pi in range(n)]

ap = argparse.ArgumentParser()
ap.add_argument("--time", type=float, default=120.0)
a = ap.parse_args()

from ortools.sat.python import cp_model
model = cp_model.CpModel()
x = [model.NewBoolVar(f"x{i}") for i in range(F)]
for r in rows:
    model.Add(sum(x[i] for i in r) == 2)
solver = cp_model.CpSolver()
solver.parameters.max_time_in_seconds = a.time
solver.parameters.num_search_workers = 8
t0 = time.time()
st = solver.Solve(model)
wall = round(time.time() - t0, 2)
sname = solver.StatusName(st)
rec = {"method": "CP-SAT point-only (plane rows proved redundant)", "status": sname,
       "wall_s": wall, "cols": F, "point_rows": n}
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    sel = [free[i] for i in range(F) if solver.Value(x[i]) == 1]
    # independent validation of full 4-cover
    pt_count = {p: 0 for p in range(n)}
    for L in fixed | set(sel):
        for p in geo["iso_lines"][L]:
            pt_count[p] += 1
    pl_count = {pi: 0 for pi in range(n)}
    for L in fixed | set(sel):
        for pi in range(n):
            if L in pl[pi]:
                pl_count[pi] += 1
    ok_pt = all(v == 4 for v in pt_count.values())
    ok_pl = all(v == 4 for v in pl_count.values())
    rec.update({"found": True, "selected_free": sel, "total_lines": len(fixed) + len(sel),
                "point_ok": ok_pt, "plane_ok": ok_pl, "valid_4cover": bool(ok_pt and ok_pl)})
    if ok_pt and ok_pl:
        json.dump({"q": q, "m": 4, "fix": "output/dual_q7_m2.json",
                   "solution": sorted(list(fixed | set(sel))),
                   "free_selected": sel, "validated_4cover": True},
                  open(os.path.join(HERE, "output", "final_m4_cover.json"), "w"), indent=1)
else:
    rec["found"] = False
json.dump(rec, open(os.path.join(HERE, "output", "point_only_m4.json"), "w"), indent=1)
print("status", sname, "wall", wall, flush=True)
if rec.get("found"):
    print("valid_4cover", rec["valid_4cover"], "point_ok", rec["point_ok"], "plane_ok", rec["plane_ok"], flush=True)
