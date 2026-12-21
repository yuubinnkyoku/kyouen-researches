"""Probe (NOT a proof): is there a 0/1 solution of A x = 3*1 for W(3,7)?

A is the isotropic-line x point incidence matrix (400 x 400).  A 0/1 solution
is exactly a 3-ovoid: every line contains exactly 3 points of S.
"""
import json, os, sys, time
import numpy as np
import scipy.sparse as sp
from scipy.optimize import Bounds, LinearConstraint, milp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "w37-collinearity-isoperimetry-20261204"))
from geom import W  # noqa: E402

t0 = time.time()
w = W(7)
n = len(w.pts)
lines = [list(L) for L in w.iso_idx]
L = len(lines)
assert (n, L) == (400, 400), (n, L)
rows = np.repeat(np.arange(L), [len(x) for x in lines])
cols = np.concatenate([np.array(x) for x in lines])
A = sp.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(L, n))
print(f"built A {A.shape} nnz={A.nnz} in {time.time()-t0:.1f}s", flush=True)

rng = np.random.default_rng(0)
c = rng.choice([-1.0, 1.0], size=n)
res = milp(c=c, constraints=LinearConstraint(A, np.full(L, 3.0), np.full(L, 3.0)),
           integrality=np.ones(n), bounds=Bounds(np.zeros(n), np.ones(n)),
           options={"time_limit": 300, "disp": False, "mip_rel_gap": 0.0})
print("status:", res.status, res.message, flush=True)
print("fun:", res.fun, "seconds:", round(time.time()-t0, 1), flush=True)
if res.x is not None:
    x = np.round(res.x).astype(int)
    S = [int(i) for i in range(n) if x[i]]
    loads = [len(set(L_) & set(S)) for L_ in lines]
    print("size:", len(S), "load histogram:", {v: loads.count(v) for v in sorted(set(loads))}, flush=True)
    if len(S) == 150 and set(loads) == {3}:
        os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
        with open(os.path.join(HERE, "output", "milp_solution.json"), "w") as f:
            json.dump({"points": S}, f)
        print("SOLUTION WRITTEN", flush=True)
