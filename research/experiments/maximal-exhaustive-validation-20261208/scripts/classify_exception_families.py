#!/usr/bin/env python3
"""Isomorphism classification of the hard points whose blocking-triple family
has NO two disjoint triples (the 50-point exception set of the K1918 census).

Each such family is a 3-uniform hypergraph on stones, pairwise intersecting,
with empty total intersection (tau >= 2). We compute a canonical form under
stone relabeling (brute-force over permutations, families have <= 7 vertices)
and aggregate the isomorphism types.

Result (fixed census data): exactly 4 types, all with tau=2:
  - triangle type    |V|=6, 3 edges {012, 034, 135}                     x34
  - triangle + 1     |V|=7, 4 edges {012, 034, 056, 135}               x10
  - triangle + 2     |V|=7, 5 edges {012, 034, 056, 135, 146}          x4
  - Pasch type       |V|=6, 4 edges {012, 034, 135, 245} (2-regular)    x2

Usage: classify_exception_families.py rho2_analysis.json out.json
"""
import json
import sys
from collections import Counter
from itertools import permutations

def canon(triples):
    verts = sorted(set(s for t in triples for s in t))
    vi = {v: i for i, v in enumerate(verts)}
    edges = [tuple(sorted(vi[s] for s in t)) for t in triples]
    best = None
    for perm in permutations(range(len(verts))):
        pe = tuple(sorted(tuple(sorted(perm[x] for x in e)) for e in edges))
        key = (len(verts), pe)
        if best is None or key < best:
            best = key
    return best

def main():
    d = json.load(open(sys.argv[1]))
    types = Counter()
    rows = []
    for w in d["witnesses"]:
        for h in w["hard_full"]:
            if h["disjoint_pair"]:
                continue
            c = canon(h["triples"])
            types[(c, h["tau"])] += 1
            rows.append({
                "N": w["N"], "K": w["K"], "stones": w["stones"],
                "p": h["p"], "xy": h["xy"], "b": h["b"], "tau": h["tau"],
                "type": {"vertices": c[0], "edges": [list(e) for e in c[1]]},
            })
    out = {
        "census": "isomorphism types of tau>=2 hard points without disjoint blocking-triple pairs",
        "total_exception_points": sum(types.values()),
        "type_counts": [
            {"vertices": c[0], "edges": [list(e) for e in c[1]], "tau": tau, "count": cnt}
            for (c, tau), cnt in sorted(types.items(), key=lambda x: (-x[1], x[0]))
        ],
        "points": rows,
    }
    with open(sys.argv[2], "w") as f:
        json.dump(out, f, indent=1)
    print("exception points:", sum(types.values()))
    for (c, tau), cnt in sorted(types.items(), key=lambda x: -x[1]):
        print(f"  x{cnt} |V|={c[0]} tau={tau} edges={c[1]}")
    # sanity: pairwise intersecting + empty core + tau>=2 for every family
    from itertools import combinations
    for r in rows:
        tr = [set(e) for e in r["type"]["edges"]]
        assert all(not a.isdisjoint(b) for a, b in combinations(tr, 2)), "not pairwise intersecting"
        assert not set.intersection(*tr), "nonempty core"
    print("structural invariants verified (pairwise intersecting, empty core)")

main()
