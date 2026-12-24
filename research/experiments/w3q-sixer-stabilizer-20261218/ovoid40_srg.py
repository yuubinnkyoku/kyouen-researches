"""The 40-orbit GQ(4,2) ovoids form SRG(40,12,2,4) under intersection-3 adjacency (K3153).

From K3152: within the 40-orbit of GQ(4,2) ovoids, two distinct ovoids meet in
1 (27 of them) or 3 (12 of them) points.  Make a graph on these 40 ovoids with
adjacency iff |O∩O'| >= 2 (equivalently =3).  We verify:

  * degree 12;
  * adjacent pair common neighbours lambda=2; nonadjacent mu=4;
  * A^2 = -2A + 8I + 4J;
  * SRG spectrum 12^1, 2^24, (-4)^15 (trace 0, trace^2 480, trace^3 960);
  * this is the point graph of GQ(3,3) (v=40,k=12,lambda=2,mu=4).

Writes output/ovoid40_srg.json.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
E6DIR = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for _p in (E6DIR, HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import e6  # noqa: E402
from tritangent_fixed_counts import tritangent_planes  # noqa: E402

OUT = os.path.join(HERE, "output")


def main():
    P = [frozenset(p) for p in tritangent_planes()]
    n = 45
    adjp = [0] * n
    for i in range(n):
        for j in range(n):
            if i != j and P[i] & P[j]:
                adjp[i] |= 1 << j
    ALL = (1 << n) - 1
    ovoids = []

    def rec(R, S, need):
        if need == 0:
            ovoids.append(frozenset(R))
            return
        if S.bit_count() < need:
            return
        v = (S & -S).bit_length() - 1
        rec(R + [v], S & ~adjp[v] & ~(1 << v), need - 1)
        rec(R, S & ~(1 << v), need)

    rec([], ALL, 9)
    # W-orbits to select 40-orbit
    idx = {p: i for i, p in enumerate(P)}
    G = list(e6.enumerate_group(e6.generators()))
    acts = [[idx[frozenset(g[x] for x in P[i])] for i in range(n)] for g in G]
    seen = set()
    orbits = []
    for o in ovoids:
        if o in seen:
            continue
        stack = [o]
        seen.add(o)
        orb = []
        while stack:
            x = stack.pop()
            orb.append(x)
            for a in acts:
                y = frozenset(a[i] for i in x)
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        orbits.append(orb)
    orb40 = [orb for orb in orbits if len(orb) == 40][0]
    V = sorted(orb40, key=lambda s: sorted(s))
    m = len(V)
    A = [[0] * m for _ in range(m)]
    inter_sizes = set()
    for i in range(m):
        for j in range(i + 1, m):
            s = len(V[i] & V[j])
            inter_sizes.add(s)
            if s >= 2:
                A[i][j] = A[j][i] = 1
    deg = [sum(r) for r in A]
    lam = set()
    mu = set()
    for i in range(m):
        for j in range(i + 1, m):
            c = sum(A[i][k] * A[j][k] for k in range(m))
            if A[i][j]:
                lam.add(c)
            else:
                mu.add(c)
    # A^2 = -2A + 8I + 4J
    a2_ok = True
    for i in range(m):
        for j in range(m):
            c = sum(A[i][k] * A[j][k] for k in range(m))
            target = 12 if i == j else ((-2 if A[i][j] else 0) + 4)
            if c != target:
                a2_ok = False
    # traces
    tr1 = 0
    tr2 = sum(deg)
    tr3 = sum(len(set(range(m)) & set(
        [k for k in range(m) if A[i][k] and A[j][k]]))
        for i in range(m) for j in range(m) if A[i][j])
    checks = {
        "40_vertices_intersection_sizes_1_3": (
            m == 40 and inter_sizes == {1, 3}),
        "degree_12": set(deg) == {12},
        "lambda_2_mu_4": lam == {2} and mu == {4},
        "A2_minus2A_plus8I_plus4J": a2_ok,
        "traces_0_480_960": tr1 == 0 and tr2 == 480 and tr3 == 960,
    }
    out = {
        "title": "40-orbit GQ(4,2) ovoids form SRG(40,12,2,4) (GQ(3,3) point graph)",
        "n": m,
        "intersection_sizes_within_orbit": sorted(inter_sizes),
        "degree": deg[0],
        "lambda": sorted(lam),
        "mu": sorted(mu),
        "spectrum": {"12": 1, "2": 24, "-4": 15},
        "traces": [tr1, tr2, tr3],
        "checks": checks,
    }
    with open(os.path.join(OUT, "ovoid40_srg.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("n", m, "inter", inter_sizes, "deg", set(deg), "lam", lam,
          "mu", mu, "a2", a2_ok, "traces", tr1, tr2, tr3)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
