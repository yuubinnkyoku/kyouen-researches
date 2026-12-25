"""Bounded HiGHS MILP probe on the full 400-line 2-cover system.

Minimize overlap with Y0 (and optionally a random tie/objective).
"""
import json
import os
import sys
import time

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
import scipy.sparse as sp

HERE = os.path.dirname(os.path.abspath(__file__))
geo_txt = open(os.path.join(HERE, "instance.txt")).read().splitlines()
# rows 801..1200 are the point -> lines-through incidence rows
through = [list(map(int, l.split())) for l in geo_txt[801:1201]]
Y0 = set(json.load(open(os.path.join(HERE, "seeds.json")))["Y0"])
limit = float(sys.argv[1]) if len(sys.argv) > 1 else 25.0
mode = sys.argv[2] if len(sys.argv) > 2 else "min_overlap"
A = lil_matrix((400, 400), dtype=float)
for p in range(400):
    for li in through[p]:
        A[p, li] = 1.0
A = A.tocsr()
c = np.array([1.0 if i in Y0 else 0.0 for i in range(400)])
if mode == "random":
    rng = np.random.default_rng(12345)
    c = rng.integers(-5, 6, size=400).astype(float)
constraints = LinearConstraint(A, np.full(400, 2.0), np.full(400, 2.0))
t0 = time.time()
res = milp(c=c, constraints=constraints, integrality=np.ones(400),
           bounds=Bounds(np.zeros(400), np.ones(400)),
           options={"time_limit": limit, "disp": False, "mip_rel_gap": 0.0})
elapsed = time.time() - t0
rec = {"mode": mode, "limit_s": limit, "elapsed_s": round(elapsed, 3),
       "status": int(res.status), "message": res.message,
       "fun": None if res.fun is None else float(res.fun),
       "mip_gap": None if getattr(res, "mip_gap", None) is None else float(res.mip_gap)}
if res.x is not None:
    S = sorted(i for i in range(400) if res.x[i] > 0.5)
    rec["selected_size"] = len(S)
    rec["overlapY0"] = len(set(S) & Y0)
    rec["solution"] = S
    rec["is_binary"] = bool(np.all(np.isclose(res.x, 0) | np.isclose(res.x, 1)))
    # verify loads independently
    loads = [sum(1 for li in through[p] if li in set(S)) for p in range(400)]
    rec["load_profile"] = {str(k): loads.count(k) for k in sorted(set(loads))}
    rec["all_loads_2"] = rec["load_profile"] == {"2": 400}
out = os.path.join(HERE, f"milp_{mode}.json")
json.dump(rec, open(out, "w"), indent=1)
print({k: v for k, v in rec.items() if k != "solution"})
