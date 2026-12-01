"""Step 5: comparison - the full 400-variable formulation (all points, max partial
ovoid directly) vs the 343-variable reduced formulation on H.

Variant A: max sum_{p in P} x_p, x_u + x_v <= 1 on all 11200 collinear pairs,
           plus x(L) <= 1 for the 400 lines.
Variant B: same, with x_p0 = 1 fixed (so the optimum is 1 + alpha(H)).

Both are solved with the same HiGHS settings and a time limit, and the reported
solutions are verified directly on the board.
"""
from __future__ import annotations

import json
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix

import solver
import w37 as W

OUT = __file__.rsplit("\\", 1)[0]
Q = 7
TIME_LIMIT = 210.0

pts, idx, LINES, adj, info = W.build(Q)
W.check_srg(info, Q)
p0 = idx[(1, 0, 0, 0)]
pairs = [(i, j) for i in range(400) for j in range(i + 1, 400) if adj[i] >> j & 1]
print(f"[full] {len(pairs)} collinear pairs, {len(LINES)} lines", flush=True)


def run(fix_p0, tl):
    rows, r = [], 0
    for (a, b) in pairs:
        rows += [(r, a, 1.0), (r, b, 1.0)]
        r += 1
    nrows = r
    for L in LINES:
        for v in L:
            rows.append((r, v, 1.0))
        r += 1
    A = coo_matrix(
        ([x[2] for x in rows], ([x[0] for x in rows], [x[1] for x in rows])),
        shape=(r, 400),
    ).tocsr()
    ub = np.ones(r)
    lo = np.zeros(400)
    hi = np.ones(400)
    if fix_p0:
        lo[p0] = hi[p0] = 1.0
    t = time.time()
    res = milp(
        -np.ones(400),
        constraints=LinearConstraint(A, np.full(r, -np.inf), ub),
        integrality=np.ones(400),
        bounds=Bounds(lo, hi),
        options={"time_limit": tl, "mip_rel_gap": 0},
    )
    sec = time.time() - t
    out = {
        "variant": "B_p0_fixed" if fix_p0 else "A_free",
        "status": int(res.status),
        "message": str(res.message),
        "seconds": round(sec, 1),
        "rows": int(r),
        "cols": 400,
    }
    if res.x is not None:
        sel = [int(i) for i in np.flatnonzero(np.round(res.x).astype(int) == 1)]
        out["value"] = int(round(-res.fun))
        out["solution_size"] = len(sel)
        out["solution_valid"] = solver.verify_independent(sel, adj)[0]
        out["solution"] = sel
    if getattr(res, "mip_dual_bound", None) is not None:
        out["upper_bound_on_value"] = float(-res.mip_dual_bound)
        out["mip_dual_bound"] = float(res.mip_dual_bound)
    if getattr(res, "mip_gap", None) is not None:
        out["mip_gap"] = float(res.mip_gap)
    if getattr(res, "mip_node_count", None) is not None:
        out["node_count"] = int(res.mip_node_count)
    print(f"[full] {json.dumps({k: v for k, v in out.items() if k != 'solution'})}", flush=True)
    return out


A = run(False, TIME_LIMIT)
B = run(True, TIME_LIMIT)

summary = {"variant_A_free": A, "variant_B_p0_fixed": B, "time_limit": TIME_LIMIT}
with open(OUT + "\\milp_full.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=1, sort_keys=True)
print("[done]", json.dumps({k: {kk: vv for kk, vv in v.items() if kk != "solution"}
                            for k, v in summary.items() if isinstance(v, dict)}, sort_keys=True), flush=True)
