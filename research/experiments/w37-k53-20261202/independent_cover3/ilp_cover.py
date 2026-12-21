"""MILP attempt: 400 binary line variables, Ax = 3 for all 400 points."""
import time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix
from w37lib import build_space

t0 = time.time()
sp = build_space()
rows, cols = [], []
for lid, ps in enumerate(sp["lines"]):
    for p in ps:
        rows.append(p)
        cols.append(lid)
A = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(400, 400))
print("built", time.time() - t0, flush=True)
res = milp(
    c=np.zeros(400),
    constraints=LinearConstraint(A, lb=3, ub=3),
    integrality=np.ones(400),
    bounds=Bounds(0, 1),
    options={"time_limit": 240, "mip_rel_gap": 0.0, "disp": False, "presolve": True},
)
print("status", res.status, res.message, flush=True)
print("fun", res.fun, "runtime", time.time() - t0, flush=True)
if res.x is not None:
    x = np.round(res.x).astype(int)
    print("sum", x.sum(), "nonzero", (x > 0).sum(), flush=True)
    cov = A @ x
    print("cov hist", np.bincount(cov), "cost", ((cov - 3) ** 2).sum(), flush=True)
    if x.sum() == 150 and ((cov - 3) ** 2).sum() == 0:
        np.save("ilp_solution.npy", np.nonzero(x)[0])
        print("SAVED", flush=True)
