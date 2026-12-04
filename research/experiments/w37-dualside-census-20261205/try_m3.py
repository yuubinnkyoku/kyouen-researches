"""q=7 直線側 m=3（BLP により存在）を長時間 ILP で探す。"""
import json, sys, time
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
import geom

q, m, tl = 7, 3, float(sys.argv[1]) if len(sys.argv) > 1 else 480.0
pts, lines, A = geom.incidence(q)
At = [list(c) for c in zip(*A)]
M = np.asarray(At, dtype=float)
P, L = M.shape
best = None
for trial in range(3):
    rng = np.random.RandomState(trial)
    c = rng.rand(L) if trial else np.zeros(L)
    t = time.time()
    res = milp(c, constraints=LinearConstraint(M, m, m), integrality=np.ones(L),
               bounds=Bounds(0, 1),
               options={"time_limit": tl, "mip_rel_gap": 0.0, "presolve": True})
    dt = time.time() - t
    z = np.round(res.x).astype(int) if res.x is not None else None
    ok = bool(z is not None and np.all(M @ z == m) and np.all((z == 0) | (z == 1)))
    print(f"trial {trial}: status={res.status} {dt:.1f}s weight={int(z.sum()) if z is not None else None} verified={ok}", flush=True)
    if ok:
        print("WITNESS", json.dumps({"weight": int(z.sum()), "z": z.tolist()}))
        break
