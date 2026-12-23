import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "w37-3ovoid-plane-20261205"))
import numpy as np
import wplane
from extend_cnf import plane_lines_cache
from scipy.optimize import milp, LinearConstraint, Bounds

HERE = os.path.dirname(os.path.abspath(__file__))
fix = json.load(open(os.path.join(HERE, "output", "dual_q7_m2.json")))
fixed = set(fix["solution"])
q = fix["q"]; m = 4
geo = wplane.build(q)
nl = len(geo["iso_lines"])
free = [i for i in range(nl) if i not in fixed]
n = geo["n"]
pl = plane_lines_cache(geo)

A = np.zeros((n, len(free)), dtype=int)
for ri, L in enumerate(free):
    for p in geo["iso_lines"][L]:
        A[p, ri] = 1
B = np.zeros((n, len(free)), dtype=int)
for ri, L in enumerate(free):
    for pi in range(n):
        if L in pl[pi]:
            B[pi, ri] = 1

constraints = [LinearConstraint(A, 2, 2), LinearConstraint(B, 2, 2)]
integrality = np.ones(len(free))
bounds = Bounds(0, 1)
c = np.zeros(len(free))

t0 = time.time()
res = milp(c=c, constraints=constraints, integrality=integrality, bounds=bounds,
           options={"disp": True, "time_limit": 120})
print("status", res.status, res.message)
print("wall", round(time.time()-t0,2))
print("fun", res.fun)
if res.x is not None:
    sel = [free[i] for i in range(len(free)) if res.x[i] > 0.5]
    print("selected", len(sel))
    Y = set(fixed) | set(sel)
    prof = {}
    for p in range(n):
        k = sum(1 for li in geo["lines_through"][p] if li in Y)
        prof[k] = prof.get(k,0)+1
    print("profile", prof)
    plprof = {}
    for pi in range(n):
        k = sum(1 for L in pl[pi] if L in Y)
        plprof[k] = plprof.get(k,0)+1
    print("plane profile", plprof)
