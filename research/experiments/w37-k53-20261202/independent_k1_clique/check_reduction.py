"""Verify the two-level symmetry reduction  alpha(H) = max(q-1, 2 + alpha(H'')).

Checks (all computational, q = 5 and 7):
 1. H' = H - N_H[v0] = {t != 0} has q^2(q-1) points;
 2. the q-1 points {u = 0, t != 0} are pairwise non-adjacent (so that case is
    exactly q-1, and H'' excludes them anyway);
 3. for every A in GL(2,q) the map (t,u) -> (det(A) t, A u) is a permutation of
    the chart points that fixes v0, preserves H and preserves adjacency
    (adjacency is t-s+w(u,v) = 0 and w(Au,Av) = det(A) w(u,v), checked on a
    basis for every A, plus random pair spot checks);
 4. the orbit of v1 = (1,e1) under this group is exactly {t != 0, u != 0}.
"""
from __future__ import annotations

import itertools
import json
import random


def run(q):
    def canon(v):
        for x in v:
            if x % q:
                inv = pow(int(x), -1, q)
                return tuple((inv * y) % q for y in v)
        raise ValueError

    def B(x, y):
        return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q

    def w(u, v):
        return (u[0] * v[1] - u[1] * v[0]) % q

    pts = sorted({canon(v) for v in itertools.product(range(q), repeat=4) if any(v)})
    N = len(pts)
    col = [0] * N
    for i in range(N):
        for j in range(i + 1, N):
            if B(pts[i], pts[j]) == 0:
                col[i] |= 1 << j
                col[j] |= 1 << i
    chart, at = {}, {}
    for i in range(N):
        x = pts[i]
        if i != 0 and x[2] != 0:
            inv = pow(x[2], -1, q)
            key = ((x[3] * inv) % q, ((x[0] * inv) % q, (x[1] * inv) % q))
            chart[i] = key
            at[key] = i
    assert len(chart) == q ** 3
    v0 = at[(0, (0, 0))]
    Hp = [i for i in chart if chart[i][0] != 0]
    assert len(Hp) == q * q * (q - 1)
    assert all(not (col[v0] >> i & 1) and i != v0 for i in Hp)

    # 2. the u = 0 part
    u0part = [i for i in Hp if chart[i][1] == (0, 0)]
    assert len(u0part) == q - 1
    assert all(not (col[a] >> b & 1) for a in u0part for b in u0part if a != b)

    # 3./4. GL(2,q) action
    mats = []
    for a, b, c, d in itertools.product(range(q), repeat=4):
        det = (a * d - b * c) % q
        if det:
            mats.append((a, b, c, d, det))
    v1 = at[(1, (1, 0))]
    orbit = set()
    pairchecks = 0
    bad_perm = bad_adj = 0
    pairs = [tuple(sorted(random.Random(12345 + q).sample(range(len(Hp)), 2))) for _ in range(300)]
    rnd = random.Random(7)
    for (a, b, c, d, det) in mats:
        # basis check of w(Au,Av) = det * w(u,v)
        e1, e2 = (1, 0), (0, 1)
        Ae1, Ae2 = ((a) % q, (c) % q), ((b) % q, (d) % q)
        assert w(Ae1, Ae2) == det * w(e1, e2) % q
        assert w(Ae1, Ae1) == 0 and w(Ae2, Ae2) == 0
        # permutation of the chart points
        newpos = {}
        for i, (t, u) in chart.items():
            nu = ((a * u[0] + b * u[1]) % q, (c * u[0] + d * u[1]) % q)
            nt = (det * t) % q
            if (nt, nu) not in at:
                bad_perm += 1
            newpos[i] = at[(nt, nu)]
        if len(set(newpos.values())) != len(chart):
            bad_perm += 1
        # adjacency spot checks on H' pairs
        for (i, j) in pairs:
            x, y = newpos[Hp[i]], newpos[Hp[j]]
            assert (x in chart) and (y in chart)
            if ((col[Hp[i]] >> Hp[j]) & 1) != ((col[x] >> y) & 1):
                bad_adj += 1
            pairchecks += 1
    # the orbit of v1 = (1,e1) under all of GL(2,q)
    orbit = set()
    for (a, b, c, d, det) in mats:
        t, u = chart[v1]
        nu = ((a * u[0] + b * u[1]) % q, (c * u[0] + d * u[1]) % q)
        orbit.add(((det * t) % q, nu))
    target = {(t, (x, y)) for t in range(1, q) for x in range(q) for y in range(q) if (x, y) != (0, 0)}
    rep = {"q": q, "chart": len(chart), "H'": len(Hp), "u=0 part": len(u0part),
           "GL(2,q) matrices": len(mats), "permutation failures": bad_perm,
           "adjacency failures": bad_adj, "pair checks": pairchecks,
           "orbit of v1": len(orbit), "orbit expected": len(target),
           "orbit == {t!=0, u!=0}": orbit == target,
           "alpha(H) = max(%d, 2 + alpha(H''))" % (q - 1):
               sorted(orbit) == sorted(target) and bad_perm == 0 and bad_adj == 0}
    print(json.dumps(rep, indent=1, sort_keys=True), flush=True)
    return rep


out = {}
for q in (5, 7):
    out[str(q)] = run(q)
json.dump(out, open("reduction_check.json", "w", encoding="utf-8"), indent=1, sort_keys=True)
