"""MIP with a symmetry-break (x_{p0} = 1), which is WLOG because Sp(4,7) acts
transitively on the 400 points: if a 0/1 solution exists, one has x_{p0} = 1.
"""
import json
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

from board import build

pts, lines, N, A, checks = build()
n = 400
t0 = time.time()
lo = np.zeros(n)
hi = np.ones(n)
lo[0] = 1.0
hi[0] = 1.0
r = milp(c=np.zeros(n),
         constraints=LinearConstraint(N.astype(float), 3.0, 3.0),
         integrality=np.ones(n), bounds=Bounds(lo, hi),
         options={"time_limit": 90.0, "mip_rel_gap": 0.0, "disp": False})
out = {"status": int(r.status), "message": str(r.message)[:200],
       "fun": (None if r.fun is None else float(r.fun)),
       "seconds": round(time.time() - t0, 2),
       "first_incumbent": None,
       "mip_dual_bound": (None if getattr(r, "mip_dual_bound", None) is None
                          else float(r.mip_dual_bound)),
       "mip_gap": (None if getattr(r, "mip_gap", None) is None else float(r.mip_gap))}
if r.x is not None:
    x = np.round(r.x).astype(np.int64)
    out["first_incumbent"] = {
        "n_ones": int(x.sum()),
        "verified": bool((N @ x == 3).all()),
        "points": np.flatnonzero(x).tolist(),
    }
print(json.dumps(out, indent=2))
with open("mip_fixed.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2)
