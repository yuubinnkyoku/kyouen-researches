"""The 40 parallel-class SRG(40,12,2,4) has a GQ(3,3) line system: 40 maximal K4s (K3167).

From K3166 the 40 parallel classes form a SRG(40,12,2,4)=GQ(3,3) point graph
(type-B adjacency).  In a GQ(3,3) point graph the lines are maximal K4s: 40
lines, each point on 4 lines, each line 4 points, every edge in a unique line.

We enumerate all 4-cliques and maximal cliques of the class graph and verify:
40 K4s, no K5, each vertex in 4 K4s, each edge in exactly one K4.

Writes output/ovoid_parallel_class_lines.json.
"""
import itertools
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

    def pattern(i, j):
        A = sorted(parts[i], key=lambda x: sorted(x))
        B = sorted(parts[j], key=lambda x: sorted(x))
        return tuple(sorted(tuple(sorted(len(a & b) for b in B))
                            for a in A))

    Bmat = [[0] * m for _ in range(m)]
    for i in range(m):
        for j in range(i + 1, m):
            if pattern(i, j)[0] == (0, 0, 0, 3, 6):
                Bmat[i][j] = Bmat[j][i] = 1
    # K3,K4,K5 counts
    counts = {}
    for k in (3, 4, 5):
        c = 0
        for comb in itertools.combinations(range(m), k):
            if all(Bmat[comb[a]][comb[b]]
                   for a in range(k) for b in range(a + 1, k)):
                c += 1
        counts[str(k)] = c
    k4s = []
    for comb in itertools.combinations(range(m), 4):
        if all(Bmat[comb[a]][comb[b]]
               for a in range(4) for b in range(a + 1, 4)):
            k4s.append(sorted(comb))
    # each vertex / edge in how many K4s
    vertex_count = Counter(v for cl in k4s for v in cl)
    edge_count = Counter()
    for cl in k4s:
        for a, b in itertools.combinations(cl, 2):
            edge_count[(a, b)] += 1
    # maximal cliques via Bron-Kerbosch
    maximal = []

    def bron(R, Pset, X):
        if not Pset and not X:
            maximal.append(tuple(sorted(R)))
            return
        if Pset | X:
            u = max(Pset | X, key=lambda v: len(Pset & set(
                j for j in range(m) if Bmat[v][j])))
            cand = Pset - set(j for j in range(m) if Bmat[u][j])
        else:
            cand = set(Pset)
        for v in list(cand):
            nbr = set(j for j in range(m) if Bmat[v][j])
            bron(R | {v}, Pset & nbr, X & nbr)
            Pset = Pset - {v}
            X = X | {v}

    bron(frozenset(), set(range(m)), set())
    max_sizes = Counter(len(c) for c in maximal)
    checks = {
        "clique_counts_K3_160_K4_40_K5_0": counts == {"3": 160, "4": 40,
                                                      "5": 0},
        "maximal_cliques_only_40_K4": (
            max_sizes == {4: 40} and len(maximal) == 40),
        "each_vertex_in_4_K4": set(vertex_count.values()) == {4},
        "each_edge_in_unique_K4": (
            len(edge_count) == 240 and set(edge_count.values()) == {1}),
        "40_K4s_cover_all_240_edges": sum(edge_count.values()) == 240,
    }
    out = {
        "title": "GQ(3,3) line system on the 40 parallel classes: 40 maximal K4s",
        "n": m,
        "clique_counts": counts,
        "maximal_clique_size_distribution": {str(k): v for k, v in
                                             max_sizes.items()},
        "num_maximal_cliques": len(maximal),
        "K4s": k4s,
        "vertex_k4_counts": sorted(set(vertex_count.values())),
        "edge_K4_counts": sorted(set(edge_count.values())),
        "checks": checks,
    }
    with open(os.path.join(OUT, "ovoid_parallel_class_lines.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("counts", counts, "max", max_sizes, "vert", set(vertex_count.values()),
          "edge", set(edge_count.values()))
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
