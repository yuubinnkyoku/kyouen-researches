"""Exact minimum blocking set inside the union of the pencils of k collinear points.

Region = perp(x1) u ... u perp(xk) for x1..xk on one line.  |region| = 91 + (k-1)*81.
Solves exactly with HiGHS.  usage: python ilp_regions2.py k secs
"""
import json
import sys
import time

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix

D = np.load("w39.npz")
n, m = int(D["n"]), int(D["m"])
A = np.unpackbits(D["A"], axis=1)[:, :n].astype(np.int32)
perp = np.unpackbits(D["perp"], axis=1)[:, :n].astype(bool)
LINEPTS = np.array([np.nonzero(A[l])[0] for l in range(m)])

k = int(sys.argv[1]) if len(sys.argv) > 1 else 5
LIM = float(sys.argv[2]) if len(sys.argv) > 2 else 240.0

# a line through point 0, its k first points
l0 = int(np.nonzero(A[:, 0])[0][0])
T = [int(t) for t in LINEPTS[l0][:k]]
cand = np.nonzero(np.any(perp[T], axis=0))[0]
print("T", T, "region", len(cand), flush=True)

# iterated forcing
fixed = np.zeros(len(cand), dtype=bool)
changed = True
while changed:
    changed = False
    sub = A[:, cand]
    cov = (sub @ fixed.astype(np.int32)) > 0
    rows = np.nonzero(~cov)[0]
    for r in rows[sub[rows].sum(axis=1) == 1]:
        j = int(np.argmax(sub[r]))
        if not fixed[j]:
            fixed[j] = True
            changed = True
sub = A[:, cand]
cov = (sub @ fixed.astype(np.int32)) > 0
rest = np.nonzero(~cov)[0]
free = ~fixed
print(f"forced {fixed.sum()} free {free.sum()} lines_left {len(rest)}", flush=True)

t0 = time.time()
info = {"k_pencils": k, "T": T, "size_region": int(len(cand)),
        "forced": int(fixed.sum()), "free_vars": int(free.sum()), "lines_left": int(len(rest))}
if len(rest) == 0:
    info.update({"min": int(fixed.sum()), "status": "forced-all"})
else:
    S = A[np.ix_(rest, cand[free])]
    cons = LinearConstraint(csr_matrix(S), lb=np.ones(S.shape[0]),
                            ub=np.full(S.shape[0], np.inf))
    r = milp(np.ones(S.shape[1]), integrality=np.ones(S.shape[1]), bounds=Bounds(0, 1),
             constraints=cons, options={"time_limit": LIM, "mip_rel_gap": 0.0,
                                        "disp": False, "presolve": True})
    sol = np.zeros(len(cand), dtype=bool)
    sol[fixed] = True
    if r.x is not None:
        sol[np.nonzero(free)[0]] = np.round(r.x).astype(bool)
    Sset = cand[sol]
    ok = bool((A[:, Sset].sum(axis=1) > 0).all())
    info.update({"min": int(len(Sset)) if ok else None, "status": str(r.status),
                 "message": str(r.message), "mip_gap": None if getattr(r, "mip_gap", None) is None else float(r.mip_gap),
                 "fun": None if r.fun is None else float(r.fun),
                 "dual_bound": None if getattr(r, "mip_dual_bound", None) is None else float(r.mip_dual_bound),
                 "feasible_verified": ok})
    if ok:
        json.dump({"k_pencils": k, "T": T, "point_indices": [int(s) for s in Sset],
                   "size": int(len(Sset))}, open(f"pencils_{k}_sol.json", "w"))
info["seconds"] = round(time.time() - t0, 1)
print(json.dumps(info), flush=True)
json.dump(info, open(f"ilp_pencils_{k}.json", "w"), indent=1)
