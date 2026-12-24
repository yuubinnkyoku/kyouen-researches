"""Local and distance-2 subconstituents of the 40-orbit SRG(40,12,2,4) (K3155).

In the SRG(40,12,2,4) = GQ(3,3) point graph on the 40-orbit ovoids (K3153),
fix a vertex.  Its 12 neighbours form 4 disjoint K3 (the 4 lines through the
point of GQ(3,3)); the 27 distance-2 vertices induce a connected 8-regular
graph with 108 edges, 36 triangles and common-neighbour distribution
{0:27, 1:108, 3:216} (so it is not strongly regular).

Writes output/ovoid40_subconstituents.json.
"""
import json
import os
import sys
from collections import Counter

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
    idx = {p: i for i, p in enumerate(P)}
    G = list(e6.enumerate_group(e6.generators()))
    acts = [[idx[frozenset(g[x] for x in P[i])] for i in range(n)] for g in G]
    seen = set()
    orb40 = None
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
        if len(orb) == 40:
            orb40 = orb
    V = sorted(orb40, key=lambda s: sorted(s))
    m = len(V)
    A = [[1 if i != j and len(V[i] & V[j]) >= 2 else 0 for j in range(m)]
         for i in range(m)]
    i0 = 0
    N = [j for j in range(m) if A[i0][j]]
    M = [j for j in range(m) if j != i0 and not A[i0][j]]
    # local components
    seen2 = set()
    comps = []
    for v in N:
        if v in seen2:
            continue
        st = [v]
        seen2.add(v)
        c = []
        while st:
            x = st.pop()
            c.append(x)
            for y in N:
                if y not in seen2 and A[x][y]:
                    seen2.add(y)
                    st.append(y)
        comps.append(sorted(c))
    degN = sorted(sum(A[x][y] for y in N) for x in N)
    degM = [sum(A[x][y] for y in M) for x in M]
    edgesM = sum(degM) // 2
    # connectedness of M
    seen3 = {M[0]}
    st = [M[0]]
    while st:
        x = st.pop()
        for y in M:
            if y not in seen3 and A[x][y]:
                seen3.add(y)
                st.append(y)
    triM = 0
    for i, a in enumerate(M):
        for b in M[i + 1:]:
            if A[a][b]:
                triM += sum(1 for c in M if A[a][c] and A[b][c])
    triM //= 3
    commonM = Counter()
    for i, a in enumerate(M):
        for b in M[i + 1:]:
            c = sum(1 for z in M if A[a][z] and A[b][z])
            commonM[c] += 1
    checks = {
        "local_4_components_K3": (
            sorted(len(c) for c in comps) == [3, 3, 3, 3]
            and degN == [2] * 12),
        "distance2_27_8_regular_108_edges": (
            len(M) == 27 and set(degM) == {8} and edgesM == 108),
        "distance2_connected": len(seen3) == 27,
        "distance2_triangles_36": triM == 36,
        "distance2_common_0x27_1x108_3x216": (
            dict(commonM) == {0: 27, 1: 108, 3: 216}),
    }
    out = {
        "title": "Subconstituents at a vertex of the 40-orbit SRG(40,12,2,4)",
        "vertex": i0,
        "local_components": comps,
        "local_degrees": degN,
        "distance2_size": len(M),
        "distance2_degrees": degM,
        "distance2_edges": edgesM,
        "distance2_connected": len(seen3) == 27,
        "distance2_triangles": triM,
        "distance2_common_neighbor_distribution": dict(commonM),
        "checks": checks,
    }
    with open(os.path.join(OUT, "ovoid40_subconstituents.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("local", comps, "degN", set(degN), "M", len(M), set(degM),
          edgesM, "conn", len(seen3), "tri", triM, "common", dict(commonM))
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
