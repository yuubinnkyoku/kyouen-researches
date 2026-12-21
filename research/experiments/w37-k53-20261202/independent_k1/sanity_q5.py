"""Step 4 (sanity control): the identical code path on W(3,5) must give K(1) = 18.

Same functions as milp_h.py, q=5: 156 points, srg(156,30,4,6), H on the 125
non-neighbours of p0 (24-regular), exact MILP -> alpha(H) = 17 -> K(1) = 18.
The independently known 18-point witness of the earlier experiment is re-verified.
"""
from __future__ import annotations

import json

import numpy as np
from scipy.optimize import linprog

import solver
import w37 as W

OUT = __file__.rsplit("\\", 1)[0]
Q = 5
TIME_LIMIT = 420.0

pts, idx, LINES, adj, info = W.build(Q)
W.check_srg(info, Q)
p0 = idx[(1, 0, 0, 0)]
non, perp, hadj, edges = W.local_graph(adj, 156, p0)
nv = len(non)
assert nv == 125 and len(edges) == 1500
print(f"[q5] {info}", flush=True)
print(f"[q5] H: {nv} vertices, {len(edges)} edges, degree "
      f"{sorted({h.bit_count() for h in hadj})}", flush=True)

# known witness from research/experiments/w35-close-k1-tau-20261201/independent_k1
w18 = [0, 1, 3, 12, 17, 23, 40, 43, 53, 67, 74, 89, 99, 102, 114, 130, 139, 155]
ok, bad = solver.verify_independent(w18, adj)
print(f"[q5] pre-existing 18-point witness valid: {ok} (bad pair {bad})", flush=True)
assert ok

pos = {v: i for i, v in enumerate(non)}
cliques = []
for L in LINES:
    C = [pos[v] for v in L if v in pos]
    if len(C) >= 3:
        cliques.append(C)
print(f"[q5] {len(cliques)} line-clique rows, sizes "
      f"{sorted({len(c) for c in cliques})}", flush=True)

res = solver.max_independent(nv, edges, cliques=cliques, time_limit=TIME_LIMIT)
print(f"[q5 MILP] {json.dumps({k: v for k, v in res.items() if k != 'selected'})}", flush=True)
assert res["status"] == 0, "q=5 MILP did not close"
alpha = res["value"]
sel = res["selected"]
assert solver.verify_independent(sel, hadj)[0]
K1 = 1 + alpha
print(f"[q5] alpha(H) = {alpha} -> K(1) = {K1} (expected 18)", flush=True)
assert alpha == 17 and K1 == 18

summary = {
    "board": info,
    "H_vertices": nv,
    "H_edges": len(edges),
    "alpha_H": alpha,
    "K1": K1,
    "expected_K1": 18,
    "matches_previous_experiment": K1 == 18,
    "w18_witness_valid": True,
    "milp": {k: v for k, v in res.items() if k != "selected"},
}
with open(OUT + "\\sanity_q5.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=1, sort_keys=True)
print("[done]", json.dumps(summary, sort_keys=True), flush=True)
