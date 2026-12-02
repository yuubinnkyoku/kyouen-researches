"""Is the perp system (A+8)x = 24*1 (0/1 x) exactly equivalent to '3-ovoid'?

Necessary: every 3-ovoid satisfies it (proved + verified).  Here we ask whether it has
0/1 solutions at all, and if one shows up whether it is a genuine 3-ovoid.  A spurious
0/1 solution would show the linear/perp formulation is strictly weaker than the
line-multiplicity formulation.
"""
import json, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from tight import A, N, ovoid_m, LINES, HERE

M = (A + 8 * np.eye(N)).astype(float)
rhs = 24.0 * np.ones(N)
res = {}
t0 = time.time()
for lim in (30.0, 60.0):
    try:
        r = milp(c=np.zeros(N), constraints=LinearConstraint(M, rhs, rhs),
                 integrality=np.ones(N), bounds=Bounds(0, 1),
                 options=dict(time_limit=lim))
        res[f"limit{int(lim)}"] = dict(status=int(r.status), message=str(r.message),
                                       seconds=round(time.time() - t0, 1))
        print(f"[milp {lim}s] status={r.status} {r.message} ({time.time()-t0:.1f}s)")
        if r.x is not None:
            cand = sorted(int(i) for i in np.nonzero(np.round(r.x))[0])
            res["candidate"] = dict(size=len(cand), is_3ovoid=bool(ovoid_m(cand) == 3),
                                    line_hist={int(k): int(v) for k, v in
                                               zip(*np.unique(
                                                   [sum(1 for p in L if p in set(cand)) for L in LINES],
                                                   return_counts=True))},
                                    points=cand)
            print("[milp] 0/1 solution found: size", len(cand), "3-ovoid?",
                  res["candidate"]["is_3ovoid"], "line histogram",
                  res["candidate"]["line_hist"])
            break
        if r.status == 2:   # infeasible
            break
    except Exception as e:                                    # noqa: BLE001
        res[f"limit{int(lim)}"] = dict(error=repr(e))
        print("[milp] error", repr(e))
        break
res["total_seconds"] = round(time.time() - t0, 1)
(HERE / "perp_system_test.json").write_text(json.dumps(res, indent=1))
print("[done]", json.dumps({k: v for k, v in res.items() if k != "candidate"}, indent=1))
