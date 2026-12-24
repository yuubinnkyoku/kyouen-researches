"""The 40 parallel classes form SRG(40,12,2,4), naturally isomorphic to SRG40 (K3166).

K3165 gave 40 parallel classes (partitions of the 45 planes into 5 disjoint
ovoids), each containing exactly one 40-orbit ovoid.  For two distinct classes
we compute the 5x5 block-intersection matrix M_ij=|A_i ∩ B_j|.  There are
exactly two patterns:

  type A (540 pairs): rows  (1,1,1,2,4)^4, (1,2,2,2,2)
  type B (240 pairs): rows  (0,0,0,3,6)^2, (0,0,3,3,3)^3

Define adjacency of two classes by type B.  This graph is SRG(40,12,2,4)
(degree12, lambda2, mu4) and under the natural bijection
class -> its unique 40-orbit ovoid it is exactly the original SRG(40,12,2,4)
on the 40-orbit ovoids: type B <=> the two 40-orbit ovoids intersect in 3,
type A <=> they intersect in 1.

Writes output/ovoid_parallel_class_graph.json.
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
    orb_of = {}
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
        for x in orb:
            orb_of[x] = len(orb)
        if len(orb) == 40:
            orb40 = orb
    V = sorted(orb40, key=lambda s: sorted(s))
    O = V[0]
    stab = [acts[gi] for gi in range(len(G))
            if frozenset(acts[gi][i] for i in O) == O]
    o4 = None
    for o in ovoids:
        if O & o:
            continue
        orb = {frozenset(a[i] for i in o) for a in stab}
        if len(orb) == 4:
            o4 = sorted(orb, key=lambda s: sorted(s))
            break
    base = [O] + o4
    parts = set()
    for a in acts:
        parts.add(frozenset(frozenset(a[i] for i in o) for o in base))
    parts = sorted(parts, key=lambda p: sorted(sorted(x) for x in p))
    m = len(parts)
    o40 = [next(iter([o for o in p if orb_of[o] == 40])) for p in parts]

    def pattern(i, j):
        A = sorted(parts[i], key=lambda x: sorted(x))
        B = sorted(parts[j], key=lambda x: sorted(x))
        return tuple(sorted(tuple(sorted(len(a & b) for b in B))
                            for a in A))

    pat_counts = Counter()
    Bmat = [[0] * m for _ in range(m)]
    rel = Counter()
    for i in range(m):
        for j in range(i + 1, m):
            pt = pattern(i, j)
            pat_counts[pt] += 1
            inter = len(o40[i] & o40[j])
            rel[(pt[0], inter)] += 1
            if pt[0] == (0, 0, 0, 3, 6):
                Bmat[i][j] = Bmat[j][i] = 1
    typeA = ((1, 1, 1, 2, 4), (1, 1, 1, 2, 4), (1, 1, 1, 2, 4),
             (1, 1, 1, 2, 4), (1, 2, 2, 2, 2))
    typeB = ((0, 0, 0, 3, 6), (0, 0, 0, 3, 6), (0, 0, 3, 3, 3),
             (0, 0, 3, 3, 3), (0, 0, 3, 3, 3))
    deg = [sum(r) for r in Bmat]
    lam = set()
    mu = set()
    for i in range(m):
        for j in range(i + 1, m):
            c = sum(Bmat[i][k] * Bmat[j][k] for k in range(m))
            (lam if Bmat[i][j] else mu).add(c)
    checks = {
        "two_patterns_540_typeA_240_typeB": (
            pat_counts.get(typeA) == 540 and pat_counts.get(typeB) == 240
            and len(pat_counts) == 2),
        "typeB_graph_SRG_40_12_2_4": (
            set(deg) == {12} and lam == {2} and mu == {4}),
        "typeB_iff_40orbit_ovoids_intersect3_typeA_intersect1": (
            rel.get((typeA[0], 1)) == 540
            and rel.get((typeB[0], 3)) == 240
            and len(rel) == 2),
        "natural_bijection_class_to_40orbit_is_SRG_isomorphism": (
            len(o40) == 40 and len(set(o40)) == 40),
    }
    out = {
        "title": "The 40 parallel classes form SRG(40,12,2,4), naturally isomorphic to SRG40",
        "num_classes": m,
        "pattern_counts": {"typeA": pat_counts.get(typeA, 0),
                           "typeB": pat_counts.get(typeB, 0)},
        "typeA_rows": [list(r) for r in typeA],
        "typeB_rows": [list(r) for r in typeB],
        "degree": deg[0],
        "lambda": sorted(lam),
        "mu": sorted(mu),
        "checks": checks,
    }
    with open(os.path.join(OUT, "ovoid_parallel_class_graph.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("patterns", pat_counts, "deg", deg[0], "lam", lam, "mu", mu,
          "rel", rel)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
