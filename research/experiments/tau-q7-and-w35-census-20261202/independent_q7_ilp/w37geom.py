"""W(3,7) geometry, built from coordinates, plus the objects the ILP needs.

Points : 1-dim subspaces of F_7^4, B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2.
Lines  : totally isotropic 2-dim subspaces (8 points each, 400 of them).

Writes geom.npz  (pts int8 [400,4], lines int16 [400,8], spread int16 [50])
       verify.json

Everything here is verified from scratch (no reuse of another experiment's
line list).  Run:  python w37geom.py
"""
import itertools
import json
from pathlib import Path

import numpy as np

Q = 7
OUT = Path(__file__).resolve().parent


def canon(v):
    """Canonical rep of a 1-dim subspace: first nonzero entry set to 1."""
    for c in v:
        c %= Q
        if c:
            inv = pow(int(c), -1, Q)
            return tuple((int(x) * inv) % Q for x in v)
    return None


def B(x, y):
    return (int(x[0]) * int(y[1]) - int(x[1]) * int(y[0])
            + int(x[2]) * int(y[3]) - int(x[3]) * int(y[2])) % Q


# ---------------------------------------------------------------- points
pset = set()
for a in range(Q):
    for b in range(Q):
        for c in range(Q):
            for d in range(Q):
                if (a, b, c, d) == (0, 0, 0, 0):
                    continue
                pset.add(canon((a, b, c, d)))
points = sorted(pset)
n = len(points)
assert n == 400
idx = {p: i for i, p in enumerate(points)}
pts = np.array(points, dtype=np.int16)

# ---------------------------------------------------------------- lines
lineset = set()
for i in range(n):
    for j in range(i + 1, n):
        if B(points[i], points[j]) != 0:
            continue
        span = set()
        for a in range(Q):
            for b in range(Q):
                if a == 0 and b == 0:
                    continue
                span.add(idx[canon(tuple((a * points[i][t] + b * points[j][t]) % Q
                                        for t in range(4)))])
        lineset.add(frozenset(span))
lines = sorted(sorted(s) for s in lineset)
assert len(lines) == 400 and all(len(L) == 8 for L in lines)
lines_a = np.array(lines, dtype=np.int16)

# incidence
inc = np.zeros((400, 400), dtype=np.int8)
for li, L in enumerate(lines):
    inc[li, L] = 1
pt_lines = [[] for _ in range(n)]
for li, L in enumerate(lines):
    for p in L:
        pt_lines[p].append(li)

# ---------------------------------------------------------------- checks
# pair of points on at most one line, collinearity graph srg(400,56,6,8)
pair_mult = {}
for L in lines:
    for a, b in itertools.combinations(L, 2):
        pair_mult[(a, b)] = pair_mult.get((a, b), 0) + 1
max_pair_mult = max(pair_mult.values())
lam_set, mu_set = set(), set()
# collinearity graph = orthogonality graph
G = np.zeros((400, 400), dtype=bool)
for i in range(n):
    for j in range(i + 1, n):
        if B(points[i], points[j]) == 0:
            G[i, j] = G[j, i] = True
deg = G.sum(axis=1)
lam_cnt = {}
mu_cnt = {}
for i in range(n):
    for j in range(i + 1, n):
        cn = int((G[i] & G[j]).sum())
        if G[i, j]:
            lam_cnt[cn] = lam_cnt.get(cn, 0) + 1
        else:
            mu_cnt[cn] = mu_cnt.get(cn, 0) + 1

# ---------------------------------------------------------------- spread
# exact-cover backtracking: 50 pairwise disjoint lines covering all 400 points
line_mask = [sum(1 << p for p in L) for L in lines]


def build_spread():
    target = (1 << 400) - 1
    chosen = []

    def rec(covered):
        if covered == target:
            return list(chosen)
        # most-constrained uncovered point
        best_opts = None
        for p in range(400):
            if covered >> p & 1:
                continue
            opts = [li for li in pt_lines[p] if not (line_mask[li] & covered)]
            if best_opts is None or len(opts) < len(best_opts):
                best_opts = opts
                if not opts:
                    break
        if not best_opts:
            return None
        for li in best_opts:
            chosen.append(li)
            r = rec(covered | line_mask[li])
            if r is not None:
                return r
            chosen.pop()
        return None

    return rec(0)


spread = build_spread()
if spread is not None:
    spread = sorted(spread)
assert spread is not None and len(spread) == 50
cov = np.zeros(400, dtype=np.int8)
for li in spread:
    for p in lines[li]:
        cov[p] += 1
assert cov.min() == 1 and cov.max() == 1

# ---------------------------------------------------------------- symmetry
# transvections t_a(x) = x + B(x,a) a  (a != 0) generate Sp(4,7); orbit of point 0
def transvection_on_point(p, a):
    bxp = B(p, a)
    v = [(p[t] + bxp * a[t]) % Q for t in range(4)]
    return idx[canon(v)]

a_vecs = [v for v in itertools.product(range(Q), repeat=4) if any(v)]
orbit = {0}
frontier = [0]
while frontier:
    nxt = []
    for p in frontier:
        for a in a_vecs:
            r = transvection_on_point(points[p], a)
            if r not in orbit:
                orbit.add(r)
                nxt.append(r)
    frontier = nxt

# every transvection is an automorphism of the incidence structure: sample check
import random
random.seed(1)
line_set = set(frozenset(L) for L in lines)
auto_ok = True
for _ in range(30):
    a = a_vecs[random.randrange(len(a_vecs))]
    for L in random.sample(lines, 5):
        img = frozenset(transvection_on_point(points[p], a) for p in L)
        if img not in line_set:
            auto_ok = False

ver = {
    "q": Q,
    "form": "B(x,y) = x0*y1-x1*y0+x2*y3-x3*y2 over F_7",
    "n_points": n,
    "n_lines": len(lines),
    "points_per_line": 8,
    "lines_per_point": sorted({len(v) for v in pt_lines}),
    "pairs_on_more_than_one_line_max": max_pair_mult,
    "collinear_pairs": len(pair_mult),
    "srg_degree": sorted(set(deg.tolist())),
    "lambda_values_adjacent": sorted(lam_cnt),
    "mu_values_nonadjacent": sorted(mu_cnt),
    "spread_size": len(spread),
    "spread_covers_each_point_once": True,
    "point_orbits_under_transvections": [len(orbit)],
    "symmetry_break_x0_valid": len(orbit) == 400,
    "transvections_preserve_lines_sampled": auto_ok,
}
print(json.dumps(ver, indent=2))
np.savez(OUT / "geom.npz", pts=pts, lines=lines_a,
         spread=np.array(spread, dtype=np.int16))
(OUT / "verify.json").write_text(json.dumps(ver, indent=2), encoding="utf-8")
print("wrote geom.npz, verify.json; spread =", spread[:8], "...")
