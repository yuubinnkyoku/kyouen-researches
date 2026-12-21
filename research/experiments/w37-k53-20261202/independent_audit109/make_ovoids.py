"""Build exact m-ovoids of W(3,q) with a MILP (HiGHS via scipy.optimize.milp).

A y = m*1, y in {0,1}.  Solutions are re-verified in exact integer arithmetic.
"""
import json
import sys
import time
import numpy as np
from pathlib import Path
from scipy.optimize import milp, LinearConstraint, Bounds

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from geom import build  # noqa: E402

pairs = [(3, 1), (3, 2), (5, 2), (5, 3), (5, 4), (7, 2), (7, 4)]
if len(sys.argv) > 1:
    pairs = [(int(sys.argv[1]), int(sys.argv[2]))]

for q, m in pairs:
    g = build(q)
    A, n, nL = g["A"], g["n"], g["nL"]
    t = time.time()
    cons = LinearConstraint(A, lb=np.full(nL, m, dtype=float), ub=np.full(nL, m, dtype=float))
    r = milp(c=np.zeros(n), constraints=[cons], integrality=np.ones(n),
             bounds=Bounds(0, 1), options={"time_limit": 300})
    dt = time.time() - t
    if r.x is None:
        print(f"q={q} m={m}: NO SOLUTION (status {r.status}: {r.message}) {dt:.1f}s")
        continue
    S = np.rint(r.x).astype(np.int64)
    loads = A @ S
    out = {"q": q, "m": m, "status": int(r.status), "size": int(S.sum()),
           "expected_size": m * (q * q + 1),
           "loads_all_equal_m": bool((loads == m).all()),
           "load_hist": {int(k): int(v) for k, v in zip(*np.unique(loads, return_counts=True))},
           "points": [int(i) for i in np.flatnonzero(S)], "seconds": dt}
    (HERE / f"ovoid_q{q}_m{m}.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(f"q={q} m={m}: size={out['size']} (expect {out['expected_size']}) "
          f"all loads == {m}: {out['loads_all_equal_m']} {dt:.1f}s")
