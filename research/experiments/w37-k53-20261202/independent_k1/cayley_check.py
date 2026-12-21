"""Step 3b: structure of H.  H's vertices are exactly the chart points with
x1 = 1, i.e. triples (x0, x2, x3) in F_q^3, and collinearity between two chart
points is  x0 - y0 + w(x_u, y_u) = 0  with w(u,v) = u2 v3 - u3 v2.

Test the Heisenberg-group model: with the law
    (t,u)(s,v) = (t + s - w(u,v), u + v),
we have  g h^{-1} = (t - s + w(u,v), u - v),  so two chart points are collinear
iff the first coordinate of g h^{-1} vanishes.  If that holds for all pairs, H is
the Cayley graph Cay(H_3(F_q), S) with S = {(0,w) : w != 0}, hence
vertex-transitive, and alpha(H) = 1 + alpha(H - N[v]) for any v.

Also computes the spectrum of H and the Hoffman bound.
"""
from __future__ import annotations

import json

import numpy as np

import w37 as W

OUT = __file__.rsplit("\\", 1)[0]
res = {}
for Q in (5, 7):
    pts, idx, LINES, adj, info = W.build(Q)
    p0 = idx[(1, 0, 0, 0)]
    # affine chart x1 = 1: chart coordinates (x0/x1, x2/x1, x3/x1)
    chart = [j for j in range(len(pts)) if pts[j][1] != 0]
    assert len(chart) == Q**3, len(chart)
    non, _perp, hadj, edges = W.local_graph(adj, len(pts), p0)
    assert set(non) == set(chart), "H is not the chart x1 != 0"
    coords = {}
    for j in chart:
        inv1 = pow(int(pts[j][1]), -1, Q)
        coords[j] = (
            (pts[j][0] * inv1) % Q,
            (pts[j][2] * inv1) % Q,
            (pts[j][3] * inv1) % Q,
        )
    g = {coords[j]: i for i, j in enumerate(chart)}
    assert len(g) == Q**3

    def mul(x, y):
        t, u2, u3 = x
        s, v2, v3 = y
        return ((t + s - (u2 * v3 - u3 * v2)) % Q, (u2 + v2) % Q, (u3 + v3) % Q)

    def inv(x):
        t, u2, u3 = x
        return ((-t) % Q, (-u2) % Q, (-u3) % Q)

    # 1. Cayley model: adjacency <=> first coordinate of g h^{-1} vanishes
    bad = 0
    for a in range(len(chart)):
        ga = coords[chart[a]]
        for b in range(a + 1, len(chart)):
            gb = coords[chart[b]]
            if (mul(ga, inv(gb))[0] == 0) != bool(adj[chart[a]] >> chart[b] & 1):
                bad += 1

    # 2. left translations are automorphisms (check edge set for generators of G)
    autom = True
    for shift in [(1, 0, 0), (0, 1, 0), (0, 0, 1)]:
        img = {i: g[mul(shift, coords[chart[i]])] for i in range(len(chart))}
        for (a, b) in edges:
            if not (hadj[img[a]] >> img[b] & 1):
                autom = False
                break

    ev = np.linalg.eigvalsh(
        np.array([[1.0 if hadj[i] >> j & 1 else 0.0 for j in range(len(chart))] for i in range(len(chart))])
    )
    k = hadj[0].bit_count()
    hoff = len(chart) * (-ev[0]) / (k - ev[0])
    res[str(Q)] = {
        "H_vertices": len(chart),
        "H_degree": k,
        "H_edges": len(edges),
        "cayley_mismatches": bad,
        "cayley_model": bad == 0,
        "left_translation_automorphism": autom,
        "spectrum_min": float(ev[0]),
        "spectrum_max": float(ev[-1]),
        "spectrum_sum_sq": float((ev**2).sum()),
        "distinct_eigenvalues": sorted({round(float(x), 6) for x in ev}),
        "hoffman_bound_alpha_H": float(hoff),
    }
    print(f"[q={Q}] chart={len(chart)} deg={k} cayley_mismatch={bad} left-trans-aut={autom} "
          f"eigmin={ev[0]:.4f} eigmax={ev[-1]:.4f} hoffman={hoff:.3f} "
          f"distinct={sorted({round(float(x), 6) for x in ev})}", flush=True)

with open(OUT + "\\cayley_check.json", "w", encoding="utf-8") as f:
    json.dump(res, f, indent=1, sort_keys=True)
print("[done]", flush=True)
