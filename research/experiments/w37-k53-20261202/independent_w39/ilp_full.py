"""Full exact ILP: minimum blocking set of W(3,9) over ALL 820 points (HiGHS, time limited).

Also solves the same problem with the extra cut sum(S) <= target, i.e. asks for a
blocking set of size at most `target` (feasibility problem, no proof value on timeout).

usage: python ilp_full.py [secs] [target]
"""
import json
import sys
import time

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix, vstack

D = np.load("w39.npz")
n, m = int(D["n"]), int(D["m"])
A = np.unpackbits(D["A"], axis=1)[:, :n].astype(np.int32)
secs = float(sys.argv[1]) if len(sys.argv) > 1 else 280.0
target = int(sys.argv[2]) if len(sys.argv) > 2 else 0

out = {}
if target:
    Amat = vstack([csr_matrix(A), csr_matrix(np.ones((1, n), dtype=np.int32))])
    lb = np.concatenate([np.ones(m), [-np.inf]])
    ub = np.concatenate([np.full(m, np.inf), [float(target)]])
    tag = f"full_le{target}"
else:
    Amat = csr_matrix(A)
    lb = np.ones(m)
    ub = np.full(m, np.inf)
    tag = "full_min"

t0 = time.time()
r = milp(np.ones(n), integrality=np.ones(n), bounds=Bounds(0, 1),
         constraints=LinearConstraint(Amat, lb=lb, ub=ub),
         options={"time_limit": secs, "mip_rel_gap": 0.0, "disp": False, "presolve": True})
el = time.time() - t0
res = {"tag": tag, "status": str(r.status), "message": str(r.message),
       "seconds": round(el, 1)}
S = None
if r.x is not None:
    S = np.nonzero(np.round(r.x).astype(bool))[0]
    cov = A[:, S].sum(axis=1)
    res["objective"] = int(len(S))
    res["all_lines_covered"] = bool((cov > 0).all())
    res["max_line_coverage"] = int(cov.max())
if r.fun is not None:
    res["fun"] = float(r.fun)
res["dual_bound"] = None
if r.mip_dual_bound is not None:
    res["dual_bound"] = float(r.mip_dual_bound)
if getattr(r, "mip_gap", None) is not None:
    res["mip_gap"] = float(r.mip_gap)
print(json.dumps(res), flush=True)
if S is not None and res.get("all_lines_covered"):
    json.dump({"k": int(len(S)), "tag": tag, "point_indices": [int(s) for s in S],
               "point_coordinates_F9": [[int(c) for c in D["P"][s]] for s in S]},
              open(f"full_sol_{tag}.json", "w"))
    print("saved full_sol_" + tag + ".json", flush=True)
json.dump(res, open(f"ilp_full_{tag}.json", "w"), indent=1)
out[tag] = res
