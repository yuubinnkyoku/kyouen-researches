"""Step 4b: control data points on the same code path.

q = 2: W(3,2) is the doily (15 points).  q = 3: W(3,3) has 40 points, srg(40,12,2,4).
Both are tiny, so the exact MILP closes immediately and gives K(1) for these
fields, which is useful context for the q = 7 value.
"""
from __future__ import annotations

import json

import solver
import w37 as W

OUT = __file__.rsplit("\\", 1)[0]
res = {}
for Q in (2, 3):
    pts, idx, LINES, adj, info = W.build(Q)
    W.check_srg(info, Q)
    p0 = idx[(1, 0, 0, 0)]
    non, perp, hadj, edges = W.local_graph(adj, len(pts), p0)
    nv = len(non)
    pos = {v: i for i, v in enumerate(non)}
    cliques = []
    for L in LINES:
        C = [pos[v] for v in L if v in pos]
        if len(C) >= 3:
            cliques.append(C)
    out = solver.max_independent(nv, edges, cliques=cliques, time_limit=120.0)
    sel = out["selected"]
    ok = solver.verify_independent(sel, hadj)[0]
    witness = [p0] + [non[v] for v in sel]
    assert solver.verify_independent(witness, adj)[0]
    res[str(Q)] = {
        "points": len(pts),
        "lines": len(LINES),
        "H_vertices": nv,
        "H_edges": len(edges),
        "H_degree": hadj[0].bit_count(),
        "alpha_H": out["value"],
        "alpha_H_status": out["status"],
        "alpha_H_seconds": out["seconds"],
        "K1": 1 + out["value"],
        "witness_size": len(witness),
        "witness_valid": True,
        "tallini_2q_plus_1": 2 * Q + 1,
        "tallini_upper_q2_minus_q_plus_1": Q * Q - Q + 1,
    }
    print(f"[q={Q}] H {nv}v/{len(edges)}e deg {hadj[0].bit_count()}: alpha(H)={out['value']} "
          f"-> K(1)={1 + out['value']}  ({out['seconds']}s, status {out['status']})", flush=True)

with open(OUT + "\\controls_q2_q3.json", "w", encoding="utf-8") as f:
    json.dump(res, f, indent=1, sort_keys=True)
print("[done]", json.dumps(res, sort_keys=True), flush=True)
