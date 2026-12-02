"""Independent cross-check of alpha by MILP (HiGHS) on the same graph files.

Usage: python milp_check.py <graphfile> <timelimit>
Prints objective (incumbent = lower bound on alpha) and the dual/mip bound
(upper bound on alpha) as reported by HiGHS.
"""
import sys, json, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

path, tl = sys.argv[1], float(sys.argv[2])
with open(path) as f:
    n, m = [int(x) for x in f.readline().split()]
    E = [tuple(int(x) for x in line.split()) for line in f]
assert len(E) == m
M = lil_matrix((m, n))
for k, (i, j) in enumerate(E):
    M[k, i] = 1.0
    M[k, j] = 1.0
t0 = time.time()
res = milp(-np.ones(n), constraints=[LinearConstraint(M.tocsr(), -np.inf, 1.0)],
           integrality=np.ones(n), bounds=Bounds(0, 1),
           options={"time_limit": tl, "mip_rel_gap": 0.0, "disp": False})
dt = time.time() - t0
out = dict(file=path, n=n, edges=m, status=int(res.status), message=str(res.message),
           incumbent=None if res.fun is None else round(-res.fun, 6),
           dual_bound=None if getattr(res, "mip_dual_bound", None) is None else round(-res.mip_dual_bound, 6),
           wall=round(dt, 1))
print(json.dumps(out), flush=True)
json.dump(out, open(path + ".milp.json", "w"), indent=1)
