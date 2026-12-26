#!/usr/bin/env python3
"""LP relaxation probes for exact formulations of the fixed-Y0 full residual.

Objective Q = I - 400 = E/2 (integer).  I = sum_p C(L_p,2) = sum over intersecting
selected pairs = number of edges induced by the 100 selected lines in the
free-line collinearity graph (40-regular on 300 vertices, 6000 edges).
E = 2Q exactly for every integer 100-line selection.

All numbers are HiGHS LP relaxation bounds (not integer optima).
"""
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, vstack

from geom import Geom, NP, NFREE

g = Geom()
pairs = []  # (i,j,p)
for p in range(NP):
    a = g.inc[p]
    for u in range(6):
        for v in range(u + 1, 6):
            pairs.append((a[u], a[v], p))
assert len(pairs) == 6000


def solve_lp(nvar, c, ub_rows, eq_rows, lb, ub, name):
    def mat(rows):
        r, cc, vv = [], [], []
        for ri, (idx, val, _b) in enumerate(rows):
            for j, x in zip(idx, val):
                r.append(ri)
                cc.append(j)
                vv.append(x)
        return coo_matrix((vv, (r, cc)), shape=(len(rows), nvar)).tocsc()

    A_ub = mat(ub_rows) if ub_rows else None
    b_ub = np.array([b for _, _, b in ub_rows]) if ub_rows else None
    A_eq = mat(eq_rows) if eq_rows else None
    b_eq = np.array([b for _, _, b in eq_rows]) if eq_rows else None
    bounds = list(zip(lb, ub))
    res = linprog(np.array(c, dtype=float), A_ub=A_ub, b_ub=b_ub, A_eq=A_eq,
                  b_eq=b_eq, bounds=bounds, method="highs")
    obj = float(res.fun) if res.success else None
    out = {"name": name, "success": bool(res.success), "status": int(res.status),
           "message": res.message, "fun": obj,
           "Q_lp": (obj - 400.0) if obj is not None else None}
    if res.success:
        x = res.x
        out["x_min"] = float(x[:NFREE].min())
        out["x_max"] = float(x[:NFREE].max())
    print(json.dumps(out))
    return out


# ---------------------------------------------------------------- variant 1
# chord/load formulation only: x, L, I
nx, nl, ni = NFREE, NP, NP
offL, offI = nx, nx + nl
n1 = nx + nl + ni
c1 = [0.0] * nx + [0.0] * nl + [1.0] * ni
eq1 = []
eq1.append((list(range(nx)), [1.0] * nx, 100.0))
for p in range(NP):
    eq1.append(([offL + p] + list(g.inc[p]), [1.0] + [-1.0] * 6, 0.0))
ub1 = []
for p in range(NP):
    for a in range(1, 6):
        # a*L_p - I_p <= a(a+1)/2
        ub1.append(([offL + p, offI + p], [float(a), -1.0], a * (a + 1) / 2.0))
ub1.append(([offI + p for p in range(NP)], [-1.0] * NP, -400.0))
lb1 = [0.0] * nx + [0.0] * nl + [0.0] * ni
ubv1 = [1.0] * nx + [6.0] * nl + [15.0] * ni
r1 = solve_lp(n1, c1, ub1, eq1, lb1, ubv1, "chords_only")

# ---------------------------------------------------------------- variant 2
# pair-AND formulation only: x, y
ny = len(pairs)
n2 = nx + ny
c2 = [0.0] * nx + [1.0] * ny
eq2 = [(list(range(nx)), [1.0] * nx, 100.0)]
ub2 = []
for eix, (i, j, p) in enumerate(pairs):
    y = nx + eix
    ub2.append(([y, i], [1.0, -1.0], 0.0))
    ub2.append(([y, j], [1.0, -1.0], 0.0))
    ub2.append(([i, j, y], [1.0, 1.0, -1.0], 1.0))
lb2 = [0.0] * n2
ubv2 = [1.0] * n2
r2 = solve_lp(n2, c2, ub2, eq2, lb2, ubv2, "pair_AND_only_noQcut")
# add sum y >= 400
ub2b = ub2 + [([nx + e for e in range(ny)], [-1.0] * ny, -400.0)]
r2b = solve_lp(n2, c2, ub2b, eq2, lb2, ubv2, "pair_AND_only_with_Qge0cut")

# ---------------------------------------------------------------- variant 3
# combined: x, L, I, y  with I_p = sum_{e at p} y_e and chords
offY = nx
offL = offY + ny
offI = offL + nl
n3 = offI + ni
c3 = [0.0] * (n3 - ni) + [1.0] * ni
eq3 = [(list(range(nx)), [1.0] * nx, 100.0)]
for p in range(NP):
    eq3.append(([offL + p] + list(g.inc[p]), [1.0] + [-1.0] * 6, 0.0))
# I_p - sum_{pairs at p} y_e = 0
from collections import defaultdict
pairs_at = defaultdict(list)
for eix, (i, j, p) in enumerate(pairs):
    pairs_at[p].append(nx + eix)
for p in range(NP):
    eq3.append(([offI + p] + pairs_at[p], [1.0] + [-1.0] * 15, 0.0))
ub3 = []
for eix, (i, j, p) in enumerate(pairs):
    y = nx + eix
    ub3.append(([y, i], [1.0, -1.0], 0.0))
    ub3.append(([y, j], [1.0, -1.0], 0.0))
    ub3.append(([i, j, y], [1.0, 1.0, -1.0], 1.0))
for p in range(NP):
    for a in range(1, 6):
        ub3.append(([offL + p, offI + p], [float(a), -1.0], a * (a + 1) / 2.0))
# Q>=0: sum I >= 400  (valid integer CS)
ub3q = ub3 + [([offI + p for p in range(NP)], [-1.0] * NP, -400.0)]
lb3 = [0.0] * n3
ubv3 = [1.0] * nx + [1.0] * ny + [6.0] * nl + [15.0] * ni
r3 = solve_lp(n3, c3, ub3, eq3, lb3, ubv3, "combined_chords_pairAND_noQcut")
r3b = solve_lp(n3, c3, ub3q, eq3, lb3, ubv3, "combined_chords_pairAND_Qge0cut")

# ---------------------------------------------------------------- variant 4
# combined + tangent inequalities in addition to chords + triangle/clique?
# (chords dominate tangents for this 1-D convex cost, skip duplicate)

out = {"pairs": len(pairs), "variants": [r1, r2, r2b, r3, r3b]}
Path("lp_probe.json").write_text(json.dumps(out, indent=1))
