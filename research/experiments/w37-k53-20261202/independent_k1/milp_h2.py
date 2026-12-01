"""Step 3c: cross-check via the Heisenberg-group structure.

cayley_check.py showed H = Cay(H_3(F_q), S) with S = {(0,w) : w != 0}, where the
vertex (t,u1,u2) is the chart point with normalised coordinates (t,1,u1,u2).
The RIGHT translations of the group are graph automorphisms (adjacency is
g h^{-1} in S), so H is vertex-transitive and every maximum independent set can
be moved to contain any prescribed vertex v.  Hence

    alpha(H) = 1 + alpha(H - N[v])

which is the same reduction that gave K(1) = 1 + alpha(H), one level deeper.
This script verifies the right-translation symmetry and solves the reduced MILP
(343 - 49 = 294 variables) as an independent check of alpha(H).
"""
from __future__ import annotations

import json
import time

import numpy as np

import solver
import w37 as W

OUT = __file__.rsplit("\\", 1)[0]
Q = 7
TIME_LIMIT = 900.0

pts, idx, LINES, adj, info = W.build(Q)
p0 = idx[(1, 0, 0, 0)]
non, perp, hadj, edges = W.local_graph(adj, 400, p0)
nv = len(non)
pos = {v: i for i, v in enumerate(non)}

# normalised chart coordinates of the H vertices
coords = {}
for i, v in enumerate(non):
    inv1 = pow(int(pts[v][1]), -1, Q)
    coords[i] = ((pts[v][0] * inv1) % Q, (pts[v][2] * inv1) % Q, (pts[v][3] * inv1) % Q)
g = {c: i for i, c in coords.items()}
assert len(g) == nv == Q**3


def mul(x, y):
    t, u2, u3 = x
    s, v2, v3 = y
    return ((t + s - (u2 * v3 - u3 * v2)) % Q, (u2 + v2) % Q, (u3 + v3) % Q)


# right translations are automorphisms: check the edge set for group generators
ok_right = True
for shift in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 3, 5)]:
    img = {i: g[mul(coords[i], shift)] for i in range(nv)}
    for (a, b) in edges:
        if not (hadj[img[a]] >> img[b] & 1):
            ok_right = False
            break
print(f"[group] right translations are automorphisms: {ok_right}", flush=True)
assert ok_right

# reduce: force v = identity (chart (0,0,0)) into the independent set
v0 = g[(0, 0, 0)]
blocked = {v0} | {u for u in range(nv) if hadj[v0] >> u & 1}
rest = [u for u in range(nv) if u not in blocked]
rpos = {u: i for i, u in enumerate(rest)}
redges = [(rpos[a], rpos[b]) for (a, b) in edges if a in rpos and b in rpos]
nr = len(rest)
print(f"[reduce] remove v0 and its {nv - nr - 1} neighbours -> {nr} vertices, "
      f"{len(redges)} edges", flush=True)

# line cliques inside the reduced graph
cliques = []
for L in LINES:
    C = [rpos[pos[v]] for v in L if v in pos and pos[v] in rpos]
    if len(C) >= 3:
        cliques.append(C)

res = solver.max_independent(nr, redges, cliques=cliques, time_limit=TIME_LIMIT)
print(f"[MILP-H2] {json.dumps({k: v for k, v in res.items() if k != 'selected'})}", flush=True)
sel = res["selected"]
# verify the lifted set in H
ok, bad = True, None
for i in range(len(sel)):
    for j in range(i + 1, len(sel)):
        if (hadj[rest[sel[i]]] >> rest[sel[j]]) & 1:
            ok, bad = False, (sel[i], sel[j])
alpha_h2 = 1 + len(sel) if ok else None
print(f"[MILP-H2] independent: {ok}; alpha(H) >= 1 + {len(sel)} = {alpha_h2}", flush=True)

summary = {
    "right_translations_automorphisms": ok_right,
    "reduced_vertices": nr,
    "reduced_edges": len(redges),
    "milp": {k: v for k, v in res.items() if k != "selected"},
    "alpha_H_lower_from_reduction": alpha_h2,
    "alpha_H_if_optimal": alpha_h2 if res["status"] == 0 else None,
    "verified_independent": ok,
    "time_limit": TIME_LIMIT,
}
with open(OUT + "\\milp_h2.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=1, sort_keys=True)
print("[done]", json.dumps({k: summary[k] for k in
      ("reduced_vertices", "alpha_H_lower_from_reduction", "alpha_H_if_optimal")}), flush=True)
