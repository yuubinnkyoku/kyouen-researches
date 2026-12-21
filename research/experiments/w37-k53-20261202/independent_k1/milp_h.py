"""Step 3 (main): exact MILP for alpha(H), hence K(1) = 1 + alpha(H) for W(3,7).

H = induced graph on the 343 points not collinear with p0 = (1,0,0,0).
Every partial ovoid either avoids p0 (then it is an independent set of
G - p0, which contains H's neighbourhood structure) or contains p0, in which
case the rest lies in H.  Aut(W(3,7)) is transitive on points (verified by
transvection orbits in board_check.py), so K(1) = 1 + alpha(H).

Rows: x_u + x_v <= 1 for the 8232 edges of H, plus the valid clique
inequalities x(C) <= 1 for the 8-cliques C = L cap V(H) coming from lines L.
"""
from __future__ import annotations

import json

import numpy as np
from scipy.optimize import linprog

import solver
import w37 as W

OUT = __file__.rsplit("\\", 1)[0]
Q = 7
TIME_LIMIT = 1100.0

pts, idx, LINES, adj, info = W.build(Q)
W.check_srg(info, Q)
p0 = idx[(1, 0, 0, 0)]
non, perp, hadj, edges = W.local_graph(adj, 400, p0)
nv = len(non)
pos = {v: i for i, v in enumerate(non)}
print(f"[H] {nv} vertices, {len(edges)} edges, degree {sorted({h.bit_count() for h in hadj})}", flush=True)

# line cliques inside H
cliques = []
sizes = {}
for L in LINES:
    C = [pos[v] for v in L if v in pos]
    sizes[len(C)] = sizes.get(len(C), 0) + 1
    if len(C) >= 3:
        cliques.append(C)
print(f"[H] line intersections with H by size: {dict(sorted(sizes.items()))}; "
      f"{len(cliques)} clique rows of size >= 3", flush=True)

# ---------------- LP relaxations (context) ----------------
def lp_bound(use_cliques):
    rows, r = [], 0
    for (a, b) in edges:
        rows += [(r, a, 1.0), (r, b, 1.0)]
        r += 1
    ub = [1.0] * r
    if use_cliques:
        for C in cliques:
            for v in C:
                rows.append((r, v, 1.0))
            ub.append(1.0)
            r += 1
    A = solver._matrix(rows, nv)
    res = linprog(-np.ones(nv), A_ub=A, b_ub=np.array(ub), bounds=[(0, 1)] * nv, method="highs")
    return -res.fun, res.status


lp_edge, st1 = lp_bound(False)
lp_cliq, st2 = lp_bound(True)
print(f"[LP-H] edge relaxation optimum = {lp_edge!r} (status {st1})", flush=True)
print(f"[LP-H] edge+line-clique relaxation optimum = {lp_cliq!r} (status {st2})", flush=True)

# ---------------- exact MILP ----------------
res = solver.max_independent(nv, edges, cliques=cliques, time_limit=TIME_LIMIT)
print(f"[MILP-H] {json.dumps({k: v for k, v in res.items() if k != 'selected'})}", flush=True)
alpha = res.get("value")
sel = res.get("selected", [])
ok, bad = solver.verify_independent(sel, hadj)
print(f"[MILP-H] reported solution independent in H: {ok} (size {len(sel)})", flush=True)
if not ok:
    raise SystemExit("MILP solution invalid")

bound = res.get("upper_bound_on_value")
K_lb = 1 + len(sel)
K_ub = 1 + int(np.ceil(bound)) if bound else 43

# witness lifted to the board and verified there
witness = [p0] + [non[v] for v in sel]
assert solver.verify_independent(witness, adj)[0], "witness not a partial ovoid in W(3,7)"
print(f"[witness] {len(witness)} pairwise non-collinear points of W(3,7); K(1) >= {K_lb}", flush=True)

# ---------------- per-k feasibility / infeasibility ----------------
per_k = []
if res["status"] == 0:
    targets = [len(sel), len(sel) + 1, len(sel) + 2]
else:
    targets = [len(sel) + 1, int(np.ceil(bound)) if bound else len(sel) + 2]
for k in targets:
    out = solver.feasible_with_at_least(nv, edges, k, cliques=cliques, time_limit=300.0)
    per_k.append(out)
    print(f"[per-k] k={k}: status={out['status']} feasible={out['feasible']} "
          f"({out['seconds']}s) {out['message']}", flush=True)
    if out["feasible"] and out["selected"]:
        ok2, _ = solver.verify_independent(out["selected"], hadj)
        assert ok2

summary = {
    "board": info,
    "p0": list(pts[p0]),
    "perp_size": len(perp),
    "H_vertices": nv,
    "H_edges": len(edges),
    "H_degree": 48,
    "clique_rows": len(cliques),
    "lp_edge_optimum": float(lp_edge),
    "lp_edge_clique_optimum": float(lp_cliq),
    "milp": {k: v for k, v in res.items() if k != "selected"},
    "alpha_H": len(sel) if res["status"] == 0 else None,
    "alpha_H_best": len(sel),
    "K1_lower_bound": K_lb,
    "K1_upper_bound": K_ub,
    "K1_exact": K_lb if res["status"] == 0 and K_lb == K_ub else None,
    "witness_indices": sorted(witness),
    "witness_coordinates": [list(pts[i]) for i in sorted(witness)],
    "H_selection": sel,
    "per_k": [{k: v for k, v in o.items() if k != "selected"} for o in per_k],
    "time_limit": TIME_LIMIT,
}
with open(OUT + "\\milp_h.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=1, sort_keys=True)
print("[done]", json.dumps({k: summary[k] for k in
      ("alpha_H", "alpha_H_best", "K1_lower_bound", "K1_upper_bound", "K1_exact")}), flush=True)
