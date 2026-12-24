"""Clique structure of the tritangent-plane graph: 27 maximal K5s (K3146).

Graph: 45 tritangent planes; adjacent iff they share a line.  We enumerate
all cliques and maximal cliques:

  K3 = 270, K4 = 135, K5 = 27;
  the 27 K5s are exactly the sets of 5 planes containing each of the 27 lines;
  every maximal clique is one of these K5s (Bron-Kerbosch: only size-5 maximal
  cliques, 27 of them);
  every edge lies in exactly one K5 (GQ(4,2) line).

Writes output/tritangent_cliques.json.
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

from tritangent_fixed_counts import tritangent_planes  # noqa: E402

OUT = os.path.join(HERE, "output")


def main():
    P = [frozenset(p) for p in tritangent_planes()]
    n = len(P)
    adj = [set(j for j in range(n) if j != i and P[i] & P[j])
           for i in range(n)]
    counts = {}
    for k in (3, 4, 5):
        c = 0
        for comb in itertools.combinations(range(n), k):
            if all(comb[b] in adj[comb[a]]
                   for a in range(k) for b in range(a + 1, k)):
                c += 1
        counts[str(k)] = c

    lines = {}
    for l in range(27):
        lines[l] = frozenset(j for j in range(n) if l in P[j])
    line_set = set(lines.values())
    five_cliques = set()
    for comb in itertools.combinations(range(n), 5):
        if all(comb[b] in adj[comb[a]]
               for a in range(5) for b in range(a + 1, 5)):
            five_cliques.add(frozenset(comb))

    # maximal cliques via Bron-Kerbosch
    maximal = []

    def bron(R, Pset, X):
        if not Pset and not X:
            maximal.append(tuple(sorted(R)))
            return
        if Pset | X:
            u = max(Pset | X, key=lambda v: len(Pset & adj[v]))
            candidates = set(Pset) - adj[u]
        else:
            candidates = set(Pset)
        for v in list(candidates):
            bron(R | {v}, Pset & adj[v], X & adj[v])
            Pset = Pset - {v}
            X = X | {v}

    bron(frozenset(), set(range(n)), set())
    max_sizes = Counter(len(c) for c in maximal)

    # each edge in how many K5s
    edge_k5 = Counter()
    for cl in five_cliques:
        for a, b in itertools.combinations(sorted(cl), 2):
            edge_k5[(a, b)] += 1
    checks = {
        "clique_counts_K3_270_K4_135_K5_27": counts == {"3": 270,
                                                        "4": 135,
                                                        "5": 27},
        "K5s_equal_27_line_plane_sets": (
            five_cliques == line_set and len(line_set) == 27),
        "maximal_cliques_only_27_K5": (
            max_sizes == Counter({5: 27}) and len(maximal) == 27),
        "every_edge_in_unique_K5": (
            len(edge_k5) == 270 and set(edge_k5.values()) == {1}),
        "all_edges_covered": sum(edge_k5.values()) == 270,
        "K4_and_K3_are_subsets_of_lines": (
            counts["4"] == 27 * 5 and counts["3"] == 27 * 10),
    }
    out = {
        "title": "Clique structure of the tritangent-plane graph: 27 maximal K5s",
        "n": n,
        "clique_counts": counts,
        "maximal_clique_size_distribution": {str(k): v for k, v in
                                             max_sizes.items()},
        "num_maximal_cliques": len(maximal),
        "K5_equal_lines": five_cliques == line_set,
        "edges_in_unique_K5": set(edge_k5.values()) == {1},
        "checks": checks,
    }
    with open(os.path.join(OUT, "tritangent_cliques.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("counts", counts, "max sizes", max_sizes, "K5=lines",
          five_cliques == line_set)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
