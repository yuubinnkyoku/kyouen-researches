import json, os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "w37-3ovoid-plane-20261205"))
import wplane
from extend_cnf import plane_lines_cache
from scipy.optimize import milp, LinearConstraint, Bounds

fix = json.load(open(os.path.join(HERE, "output", "dual_q7_m2.json")))
fixed = set(fix["solution"])
q = fix["q"]; m = 4
geo = wplane.build(q)
nl = len(geo["iso_lines"])
free = [i for i in range(nl) if i not in fixed]
n = geo["n"]
pl = plane_lines_cache(geo)
demand = m - 2

A = np.zeros((n, len(free)), dtype=float)
for ri, L in enumerate(free):
    for p in geo["iso_lines"][L]:
        A[p, ri] = 1.0
B = np.zeros((n, len(free)), dtype=float)
for ri, L in enumerate(free):
    for pi in range(n):
        if L in pl[pi]:
            B[pi, ri] = 1.0
M = np.vstack([A, B])
b = np.full(2*n, demand, dtype=float)

constraints = LinearConstraint(M, b, b)
integrality = np.zeros(len(free))  # LP relaxation
bounds = Bounds(0, 1)
c = np.zeros(len(free))

t0 = time.time()
res = milp(c=c, constraints=constraints, integrality=integrality, bounds=bounds,
           options={"disp": True, "time_limit": 120})
print("status", res.status, res.message)
print("wall", round(time.time()-t0,2))
print("fun", res.fun)
if res.x is not None:
    x = res.x
    print("min/max x", x.min(), x.max())
    print("num frac", int(np.sum((x>1e-9)&(x<1-1e-9))))
    print("sum x", x.sum())
    # save
    np.save(os.path.join(HERE, "output", "lp_x.npy"), x)
    json.dump({"status": str(res.status), "message": res.message, "sum": float(x.sum()),
               "frac": int(np.sum((x>1e-9)&(x<1-1e-9)))},
              open(os.path.join(HERE, "output", "lp_check.json"), "w"), indent=1)
