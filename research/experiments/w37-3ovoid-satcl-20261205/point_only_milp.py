"""MILP (HiGHS via scipy.optimize.milp) on the point-only m=4 system.

Plane rows are redundant (Aq = C Ap, C*1 = 1), so only 400 point rows remain.
"""
import argparse, json, os, sys, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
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

Ap = np.zeros((n, F))
for k, L in enumerate(free):
    for p in geo["iso_lines"][L]:
        Ap[p, k] = 1.0

ap = argparse.ArgumentParser()
ap.add_argument("--time", type=float, default=120.0)
a = ap.parse_args()

c = np.zeros(F)  # feasibility
integrality = np.ones(F)
bounds = Bounds(np.zeros(F), np.ones(F))
constraints = LinearConstraint(Ap, np.full(n, 2.0), np.full(n, 2.0))
t0 = time.time()
res = milp(c=c, integrality=integrality, bounds=bounds, constraints=constraints,
           options={"time_limit": a.time, "presolve": True})
wall = round(time.time() - t0, 2)
rec = {"method": "HiGHS MILP point-only", "status": int(res.status), "message": str(res.message),
       "wall_s": wall}
if res.x is not None:
    x = np.round(res.x).astype(int)
    sel = [free[i] for i in range(F) if x[i] == 1]
    full = sorted(list(fixed | set(sel)))
    pt = [0] * n; plc = [0] * n
    for L in full:
        for p in geo["iso_lines"][L]:
            pt[p] += 1
        for pi in range(n):
            if L in pl[pi]:
                plc[pi] += 1
    ok_pt = all(v == 4 for v in pt); ok_pl = all(v == 4 for v in plc)
    rec.update({"found": True, "selected_free": sel, "point_ok": ok_pt, "plane_ok": ok_pl,
                "valid_4cover": bool(ok_pt and ok_pl)})
    if ok_pt and ok_pl:
        json.dump({"q": q, "m": 4, "fix": "output/dual_q7_m2.json", "solution": full,
                   "free_selected": sel, "validated_4cover": True},
                  open(os.path.join(HERE, "output", "final_m4_cover.json"), "w"), indent=1)
json.dump(rec, open(os.path.join(HERE, "output", "point_only_milp.json"), "w"), indent=1)
print("status", rec["status"], rec["message"], "wall", wall, flush=True)
if rec.get("found"):
    print("valid_4cover", rec["valid_4cover"], flush=True)
