"""Distance-2 subgraph of SRG(40,12,2,4) = Schlafli minus 9 line-triangles (K3156).

Let O be a vertex of the 40-orbit SRG(40,12,2,4)=GQ(3,3) point graph (K3153).
Its 27 distance-2 vertices are the 27 other 40-orbit ovoids O' with
|O ∩ O'| = 1.  These 27 vertices split into 9 groups of 3, indexed by the
intersection point p = O ∩ O' (a tritangent plane of O).

We show that the induced distance-2 graph B (degree 8, 108 edges, 36 triangles)
is isomorphic to the Schlafli graph on the 27 lines with the nine line-triangles
of the planes in O removed (S - 9 K3).  An explicit bijection (witness) is
verified, and it maps each group of 3 (same intersection plane p) onto the 3
lines of p.  Hence every distance-2 ovoid O' corresponds to a line of p.

Writes output/ovoid40_distance2_schlafli_minus_triangles.json.
"""
import json
import os
import sys
from collections import defaultdict, Counter

HERE = os.path.dirname(os.path.abspath(__file__))
E6DIR = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for _p in (E6DIR, HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import e6  # noqa: E402
from tritangent_fixed_counts import tritangent_planes  # noqa: E402

OUT = os.path.join(HERE, "output")

ISO = {0: 0, 4: 7, 9: 8, 8: 3, 24: 9, 13: 4, 17: 10, 20: 5, 22: 11,
       21: 2, 6: 12, 12: 1, 1: 6, 11: 13, 19: 14, 23: 15, 5: 16,
       15: 17, 16: 18, 3: 19, 25: 20, 14: 21, 2: 22, 7: 23, 10: 24,
       26: 25, 18: 26}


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
    m = 40
    A = [[1 if i != j and len(V[i] & V[j]) >= 2 else 0 for j in range(m)]
         for i in range(m)]
    i0 = 0
    rep = V[i0]
    M = [j for j in range(m) if j != i0 and not A[i0][j]]
    # distance2 graph B
    B = [[1 if a != b and A[M[a]][M[b]] else 0 for b in range(27)]
         for a in range(27)]
    # intersection point p of rep with each distance2 ovoid
    pt = {a: sorted(rep & V[M[a]])[0] for a in range(27)}
    groups = defaultdict(list)
    for a, p in pt.items():
        groups[p].append(a)
    # Schlafli minus the line-triangles of rep
    meet = e6.meet_matrix()
    Sg = [[1 if i != j and meet[i][j] == 1 else 0 for j in range(27)]
          for i in range(27)]
    triangles = []
    for pl in sorted(rep):
        t = sorted(P[pl])
        triangles.append(t)
        for a in t:
            for b in t:
                if a != b:
                    Sg[a][b] = 0
    # verify ISO witness
    bijective = sorted(ISO) == list(range(27)) and sorted(ISO.values()) == list(range(27))
    iso_edges = all(B[a][b] == Sg[ISO[a]][ISO[b]]
                    for a in range(27) for b in range(27))
    group_lines = {}
    group_ok = True
    plane_lines = {pl: sorted(P[pl]) for pl in rep}
    line_to_plane = {tuple(v): k for k, v in plane_lines.items()}
    group_to_plane = {}
    for p, g in groups.items():
        lines = sorted(ISO[a] for a in g)
        group_lines[str(p)] = lines
        if tuple(lines) not in line_to_plane:
            group_ok = False
        else:
            group_to_plane[str(p)] = line_to_plane[tuple(lines)]
    # stats
    def stats(G_):
        deg = [sum(r) for r in G_]
        edges = sum(deg) // 2
        tri = sum(1 for a in range(27) for b in range(a + 1, 27)
                  if G_[a][b] for c in range(b + 1, 27)
                  if G_[a][c] and G_[b][c])
        return deg, edges, tri

    degB, edgesB, triB = stats(B)
    degS, edgesS, triS = stats(Sg)
    # traces of B and Sg for k=1,2,3
    def traces(G_):
        tr1 = sum(G_[i][i] for i in range(27))
        tr2 = sum(G_[i][j] * G_[j][i]
                  for i in range(27) for j in range(27))
        tr3 = sum(G_[i][j] * G_[j][k] * G_[k][i]
                  for i in range(27) for j in range(27) for k in range(27))
        return [tr1, tr2, tr3]

    checks = {
        "bijection_iso_edges": bijective and iso_edges,
        "B_and_S_minus_triangles_deg8_108edges_36tri": (
            set(degB) == {8} and edgesB == 108 and triB == 36
            and set(degS) == {8} and edgesS == 108 and triS == 36),
        "traces_match_0_216_216": traces(B) == traces(Sg) == [0, 216, 216],
        "groups_by_intersection_plane_map_to_the_9_plane_triangles": (
            group_ok and sorted(group_to_plane) == sorted(str(p) for p in rep)),
        "nine_groups_of_three": (
            sorted(len(g) for g in groups.values()) == [3] * 9),
        "nine_removed_triangles": len(triangles) == 9,
    }
    out = {
        "title": "Distance-2 subgraph of SRG(40,12,2,4) = Schlafli minus 9 line-triangles",
        "distance2_size": 27,
        "intersection_point_counts": {str(k): v for k, v in
                                      sorted(Counter(pt.values()).items())},
        "groups_by_plane": {str(k): v for k, v in sorted(groups.items())},
        "iso_witness_B_vertex_to_line": {str(k): v for k, v in
                                        sorted(ISO.items())},
        "groups_mapped_to_plane_lines": group_lines,
        "groups_to_plane_permutation": group_to_plane,
        "removed_triangles_lines": triangles,
        "stats_B": {"degree": degB[0], "edges": edgesB, "triangles": triB,
                    "traces": traces(B)},
        "stats_S_minus_tri": {"degree": degS[0], "edges": edgesS,
                              "triangles": triS, "traces": traces(Sg)},
        "checks": checks,
    }
    with open(os.path.join(OUT,
                           "ovoid40_distance2_schlafli_minus_triangles.json"),
              "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("iso", iso_edges, "B", degB[0], edgesB, triB, "S", degS[0],
          edgesS, triS, "traces", traces(B))
    print("groups", group_lines)
    print("group_to_plane", group_to_plane)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
