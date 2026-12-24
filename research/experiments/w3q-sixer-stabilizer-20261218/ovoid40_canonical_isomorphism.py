"""Group-preserving isomorphism: distance2 graph = Schlafli - 9 line-triangles (K3158).

K3157 gave an explicit isomorphism between the distance-2 graph B (27 vertices
= 40-orbit ovoids at |O∩O'|=1) and S = Schlafli minus the nine line-triangles
of O.  That witness permuted the 9 intersection planes (8-cycle + fixed point).

Here we require the isomorphism to be **group-preserving**: each group
p = {O' : O∩O'={p}} (3 vertices) must map to the 3 lines of the same plane p.
A pure-Python backtracking search over the 9 groups (6 permutations each)
finds exactly **3** such group-preserving isomorphisms; we record all three.

Writes output/ovoid40_canonical_isomorphism.json.
"""
import json
import os
import sys
from collections import defaultdict
from itertools import permutations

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
    m = 40
    A = [[1 if i != j and len(V[i] & V[j]) >= 2 else 0 for j in range(m)]
         for i in range(m)]
    i0 = 0
    rep = V[i0]
    M = [j for j in range(m) if j != i0 and not A[i0][j]]
    B = [[1 if a != b and A[M[a]][M[b]] else 0 for b in range(27)]
         for a in range(27)]
    pt = {a: sorted(rep & V[M[a]])[0] for a in range(27)}
    groups = defaultdict(list)
    for a, p in pt.items():
        groups[p].append(a)
    groups = dict(groups)
    meet = e6.meet_matrix()
    Sg = [[1 if i != j and meet[i][j] == 1 else 0 for j in range(27)]
          for i in range(27)]
    for pl in rep:
        t = sorted(P[pl])
        for a in t:
            for b in t:
                if a != b:
                    Sg[a][b] = 0
    plane_lines = {pl: sorted(P[pl]) for pl in rep}
    order = sorted(groups)  # 9 plane labels
    all_isos = []

    def bt(level, mapping, used):
        if level == len(order):
            all_isos.append(dict(mapping))
            return
        p = order[level]
        gverts = groups[p]
        tlines = plane_lines[p]
        for perm in permutations(tlines):
            ok = True
            for a, la in zip(gverts, perm):
                for b, lb in mapping.items():
                    if B[a][b] != Sg[la][lb]:
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                continue
            for a, la in zip(gverts, perm):
                mapping[a] = la
            bt(level + 1, mapping, used)
            for a in gverts:
                del mapping[a]

    bt(0, {}, set())
    # verify all and whether group-preserving
    group_ok = True
    for iso in all_isos:
        for p, g in groups.items():
            if sorted(iso[a] for a in g) != plane_lines[p]:
                group_ok = False
        if not all(B[a][b] == Sg[iso[a]][iso[b]]
                   for a in range(27) for b in range(27)):
            group_ok = False
    checks = {
        "exactly_3_group_preserving_isomorphisms": len(all_isos) == 3,
        "all_are_group_preserving_and_edge_isos": group_ok,
        "three_bijections": all(
            sorted(iso) == list(range(27))
            and sorted(iso.values()) == list(range(27)) for iso in all_isos),
        "nine_groups_of_three": (
            sorted(len(g) for g in groups.values()) == [3] * 9),
    }
    out = {
        "title": "Exactly 3 group-preserving isomorphisms between distance2 graph and Schlafli-9K3",
        "count": len(all_isos),
        "isomorphisms": [{str(k): v for k, v in sorted(iso.items())}
                         for iso in all_isos],
        "groups_by_plane": {str(k): v for k, v in sorted(groups.items())},
        "plane_lines": {str(k): v for k, v in sorted(plane_lines.items())},
        "checks": checks,
    }
    with open(os.path.join(OUT, "ovoid40_canonical_isomorphism.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("count", len(all_isos), "group_ok", group_ok)
    for iso in all_isos:
        print(sorted(iso.items()))
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
