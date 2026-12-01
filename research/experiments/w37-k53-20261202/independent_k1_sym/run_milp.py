"""Exact MILP on the 294-vertex instance G1 (slices t != 0), two formulations.

  max  : max sum x_v, x_u+x_v <= 1 (edges), x(C) <= 1 (line cliques)
  vc   : min sum y_v, y_u+y_v >= 1 (edges), y(C) >= |C|-1 (line cliques)
         (alpha = |V| - min VC; the two LPs are dual-equivalent, the B&B trees differ)

Usage: python -B run_milp.py MODE SIZE TIME_LIMIT TAG
"""
from __future__ import annotations

import json
import sys
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix

import k1vt as K


def _f(x):
    return None if x is None else float(x)


def _db(res):
    d = getattr(res, "mip_dual_bound", None)
    return None if d is None else float(d)


def solve_vc(inst, time_limit):
    n = inst["n"]
    ri, ci, vv = [], [], []
    b = []
    r = 0
    for (i, j) in inst["edges"]:
        for c in (i, j):
            ri.append(r)
            ci.append(c)
            vv.append(-1.0)
        b.append(-1.0)  # y_i + y_j >= 1  ->  -y_i - y_j <= -1
        r += 1
    for C in inst["cliques"]:
        for c in C:
            ri.append(r)
            ci.append(c)
            vv.append(-1.0)
        b.append(-(len(C) - 1.0))
        r += 1
    A = coo_matrix((vv, (ri, ci)), shape=(r, n)).tocsr()
    t0 = time.time()
    res = milp(c=np.ones(n), constraints=LinearConstraint(A, -np.inf, np.array(b)),
               integrality=np.ones(n), bounds=Bounds(0, 1),
               options={"time_limit": time_limit, "mip_rel_gap": 0.0,
                        "presolve": True, "disp": False})
    dt = time.time() - t0
    out = {"formulation": "min_vertex_cover", "n": n, "rows": r,
           "seconds": round(dt, 2), "status": int(res.status),
           "message": res.message,
           "nodes": int(getattr(res, "mip_node_count", -1) or -1),
           "vc_primal": (None if res.x is None else float(res.fun)),
           "vc_dual": _db(res),
           "gap": _f(getattr(res, "mip_gap", None))}
    if res.x is not None:
        # independent set = complement of the cover
        out["alpha_ge"] = n - out["vc_primal"]
        out["set"] = [i for i in range(n) if res.x[i] < 0.5]
    out["alpha_le"] = None if out["vc_dual"] is None else n - out["vc_dual"]
    return out


def main():
    mode, size, tl, tag = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
    L = K.Local(7)
    if size == "G1":
        keep = [i for i in range(L.m) if L.chart[i][0] != 0]
    elif size == "G2":
        keep = [i for i in range(L.m) if L.chart[i][0] not in (0, 1)]
    else:
        keep = list(range(L.m))
    inst = L.induce(keep)
    print(f"{tag}: |V|={inst['n']} edges={len(inst['edges'])} "
          f"cliques={len(inst['cliques'])} mode={mode} tl={tl}", flush=True)
    if mode == "max":
        out = K.solve_milp(inst, time_limit=tl)
        out["formulation"] = "max_independent_set"
        out["alpha_ge"] = out["objective"]
        out["alpha_le"] = out["dual"]
    else:
        out = solve_vc(inst, tl)
    out.update({"instance": size, "keep": inst["keep"], "verts": inst["verts"],
                "q": 7, "time_limit": tl, "tag": tag})
    if "set" in out:
        # verify the returned set in the instance graph
        out["check"] = K.check_independent(inst, [inst["keep"][i] for i in out["set"]])
        out["witness_board_points"] = [inst["verts"][i] for i in out["set"]]
        out["witness_chart"] = [L.chart[inst["keep"][i]] for i in out["set"]]
    with open(f"milp_{tag}.json", "w") as f:
        json.dump(out, f)
    print(json.dumps({k: out[k] for k in out
                      if k not in ("keep", "verts", "set", "witness_board_points",
                                   "witness_chart", "check")}, indent=1), flush=True)


if __name__ == "__main__":
    main()
