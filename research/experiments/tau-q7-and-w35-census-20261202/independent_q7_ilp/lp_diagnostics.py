"""LP relaxation diagnostics for the W(3,7) blocking-set models.

Answers, exactly and quickly (HiGHS simplex, no integrality):
  * Is the LP relaxation of the k=50/53/54/55/56 model feasible?
  * What is the LP bound  min sum x  s.t.  1 <= A x <= cap, 0<=x<=1 ?
  * Is x = (1/8)1 a fractional blocking set (A x = 1 exactly)?

A feasible LP relaxation at k = 53 (and even at k = 50) is the structural
reason why no LP-based dual bound can refute k = 53 or k = 54.
"""
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

OUT = Path(__file__).resolve().parent
G = np.load(OUT / "geom.npz")
LINES = G["lines"]
N = NL = 400

rows, cols = [], []
for li in range(NL):
    for p in LINES[li]:
        rows.append(li)
        cols.append(int(p))
A = coo_matrix((np.ones(len(rows)), (rows, cols)), shape=(NL, N)).tocsr()
A_ub = coo_matrix(np.vstack([A.toarray(), -A.toarray()])).tocsr()
b_ub_cache = {cap: np.concatenate([np.full(NL, cap), -np.ones(NL)]) for cap in (1, 4, 5, 6, 7)}

out = {"uniform_1_over_8_is_fractional_blocking": bool(
    np.allclose(A @ np.full(N, 1 / 8), 1.0))}

for cap in (1, 4, 5, 6, 7):
    r = linprog(np.ones(N), A_ub=A_ub, b_ub=b_ub_cache[cap],
                bounds=[(0, 1)] * N, method="highs")
    out[f"min_sum_lp_cap{cap}"] = {
        "status": int(r.status),
        "lp_value": None if r.fun is None else round(float(r.fun), 6),
    }
    if r.status == 0:
        print(f"cap={cap}:  min sum x (LP) = {float(r.fun):.4f}")

for k in (50, 53, 54, 55, 56):
    cap = k - 49
    bounds = [(0, 1)] * N
    bounds[0] = (1, 1)
    A_eq = coo_matrix((np.ones(N), (np.zeros(N, dtype=int), np.arange(N))),
                      shape=(1, N)).tocsr()
    r = linprog(np.zeros(N), A_ub=A_ub, b_ub=b_ub_cache[cap],
                A_eq=A_eq, b_eq=np.array([float(k)]),
                bounds=bounds, method="highs")
    out[f"feas_k{k}_cap{cap}"] = {
        "status": int(r.status),
        "meaning": {0: "LP feasible", 2: "LP infeasible", 1: "limit"}.get(int(r.status), "?"),
    }
    if r.status == 0:
        xs = r.x
        load = A @ xs
        print(f"k={k} cap={cap}: LP FEASIBLE  line load in [{load.min():.4f},{load.max():.4f}], "
              f"#nonzero x = {int((xs > 1e-9).sum())}")
    else:
        print(f"k={k} cap={cap}: LP status {r.status} ({r.message[:60]})")

print(json.dumps(out, indent=2))
(OUT / "lp_diagnostics.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
