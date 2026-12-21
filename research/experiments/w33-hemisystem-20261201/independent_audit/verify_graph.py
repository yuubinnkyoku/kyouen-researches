"""Independent re-check of the induced collinearity graph invariants.

Brute-force 4-cycle census (4-subsets inducing a C4), BFS diameter, and the
trace formula tr(A^4) = 8*C4 + 2m + sum d(d-1) + sum_{edges}(d_i+d_j-2),
for each of the 432 hemisystems rebuilt from scratch.
"""

import itertools
import json
import os
from collections import deque

import verify_w33 as V

HERE = os.path.dirname(os.path.abspath(__file__))


def graph_stats(H, orth, n):
    Hs = sorted(H)
    m = len(Hs)
    adj = [set() for _ in range(m)]
    for i in range(m):
        for j in range(m):
            if i != j and orth[Hs[i]][Hs[j]]:
                adj[i].add(j)
    edges = [(i, j) for i in range(m) for j in adj[i] if i < j]
    # 4-cycles: 4-subsets inducing a C4 (degree 2 in the induced subgraph)
    c4 = 0
    for S in itertools.combinations(range(m), 4):
        deg = [sum(1 for j in S if j in adj[i]) for i in S]
        if deg == [2, 2, 2, 2]:
            c4 += 1
    # triangles
    tri = sum(1 for S in itertools.combinations(range(m), 3)
              if all(j in adj[i] for i, j in itertools.combinations(S, 2)))
    # closed 4-walks
    trA4 = 0
    for i in range(m):
        d = len(adj[i])
        trA4 += d * d
        for j in range(m):
            if j != i:
                trA4 += len(adj[i] & adj[j]) ** 2
    formula = 8 * c4 + 2 * len(edges) + sum(len(a) * (len(a) - 1) for a in adj) \
        + sum(len(adj[i]) + len(adj[j]) - 2 for i, j in edges)
    # BFS diameter
    def bfs(src):
        dist = [-1] * m
        dist[src] = 0
        dq = deque([src])
        while dq:
            v = dq.popleft()
            for w in adj[v]:
                if dist[w] < 0:
                    dist[w] = dist[v] + 1
                    dq.append(w)
        return dist

    ecc = [max(bfs(i)) for i in range(m)]
    diameter = max(ecc)
    nonedge_cn = {}
    for i in range(m):
        for j in range(i + 1, m):
            if j not in adj[i]:
                k = len(adj[i] & adj[j])
                nonedge_cn[k] = nonedge_cn.get(k, 0) + 1
    edge_cn = {}
    for i, j in edges:
        k = len(adj[i] & adj[j])
        edge_cn[k] = edge_cn.get(k, 0) + 1
    return {
        "vertices": m,
        "degrees": sorted(len(a) for a in adj),
        "edges": len(edges),
        "triangles": tri,
        "four_cycles_bruteforce": c4,
        "four_cycles_trace_formula": (trA4 - 2 * len(edges)
                                      - sum(len(a) * (len(a) - 1) for a in adj)
                                      - sum(len(adj[i]) + len(adj[j]) - 2 for i, j in edges)) // 8,
        "closed_4_walks": trA4,
        "connected": all(d >= 0 for d in bfs(0)),
        "diameter": diameter,
        "girth": 3 if tri else (4 if c4 else None),
        "edge_common_neighbours": {str(k): v for k, v in sorted(edge_cn.items())},
        "nonedge_common_neighbours": {str(k): v for k, v in sorted(nonedge_cn.items())},
    }


def main():
    pts3, lines3, orth3 = V.build_board(3)
    hemis, _ = V.enum_exact_t(lines3, 40, 2)
    hemis = [frozenset(H) for H in hemis]
    allstats = [graph_stats(H, orth3, 40) for H in hemis]
    keys = list(allstats[0].keys())
    identical = all(all(s[k] == allstats[0][k] for k in keys) for s in allstats)
    # complement pairing
    hset = set(hemis)
    full = frozenset(range(40))
    pairs = sum(1 for H in hemis if tuple(sorted(H)) < tuple(sorted(full - H)))
    out = {
        "all_432_identical": identical,
        "representative": allstats[0],
        "distinct_stats": len({json.dumps(s, sort_keys=True) for s in allstats}),
        "complement_closed": all(full - H in hset for H in hemis),
        "complement_pairs": pairs,
        "self_complementary": sum(1 for H in hemis if H == full - H),
        "n_hemisystems": len(hemis),
    }
    with open(os.path.join(HERE, "verify_graph_output.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print(json.dumps(out, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
