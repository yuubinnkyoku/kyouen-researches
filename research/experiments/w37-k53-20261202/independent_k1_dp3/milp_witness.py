"""Save a HiGHS incumbent for alpha(H'(7)) as a chart witness, then verify it.

Usage: python milp_witness.py <graphfile> <points.json> <timelimit> [q]
points.json holds the list of (t,u2,u3) in graph vertex order (levels.py writes
it as full_q7.json from the exact B&B; here we rebuild it from the model).
"""
import sys, json, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from model import level_points  # noqa: E402

path, tl = sys.argv[1], float(sys.argv[2])
with open(path) as f:
    n, m = [int(x) for x in f.readline().split()]
    E = [tuple(int(x) for x in line.split()) for line in f]
pts = level_points(7, False)
assert len(pts) == n
M = lil_matrix((m, n))
for k, (i, j) in enumerate(E):
    M[k, i] = 1.0
    M[k, j] = 1.0
t0 = time.time()
res = milp(-np.ones(n), constraints=[LinearConstraint(M.tocsr(), -np.inf, 1.0)],
           integrality=np.ones(n), bounds=Bounds(0, 1),
           options={"time_limit": tl, "mip_rel_gap": 0.0, "disp": False})
S = [i for i in range(n) if res.x is not None and res.x[i] > 0.5]
bad = sum(1 for (i, j) in E if i in set(S) and j in set(S))
out = dict(status=int(res.status), message=str(res.message),
           incumbent=None if res.fun is None else round(-res.fun, 6),
           dual_bound=None if getattr(res, "mip_dual_bound", None) is None else round(-res.mip_dual_bound, 6),
           witness=S, bad_edges=bad, wall=round(time.time() - t0, 1))
print(json.dumps({k: v for k, v in out.items() if k != "witness"}), flush=True)
with open(HERE / "witness_q7_prime.txt", "w") as f:
    f.write("# alpha(H'(7)) witness: 31 points (t,u2,u3) of the fibre model\n")
    f.write("# source: HiGHS incumbent, status %d, %s\n" % (out["status"], out["message"]))
    for i in S:
        f.write("(%d,%d,%d)\n" % pts[i])
Path(HERE / "milp_witness.json").write_text(json.dumps(out, indent=1))
print("wrote", len(S), "points")
