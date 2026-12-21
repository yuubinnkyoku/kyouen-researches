"""Validate the automorphism counter on graphs with known |Aut|, and cross-check
the stored 2-ovoid's induced graph with networkx VF2."""
import itertools
import networkx as nx
import orbits_core as C


def cycle(n):
    adj = [0] * n
    for i in range(n):
        adj[i] |= 1 << ((i + 1) % n)
        adj[i] |= 1 << ((i - 1) % n)
    return adj


def complete(n):
    adj = [(1 << n) - 1 - (1 << i) for i in range(n)]
    return adj


def petersen():
    # vertices 0..4 outer cycle, 5..9 inner star, spokes i--i+5
    adj = [0] * 10
    for i in range(5):
        for a, b in [(i, (i + 1) % 5), (5 + i, 5 + (i + 2) % 5), (i, 5 + i)]:
            adj[a] |= 1 << b
            adj[b] |= 1 << a
    return adj


def grid(m, n):
    adj = [0] * (m * n)
    for i in range(m):
        for j in range(n):
            v = i * n + j
            for a, b in [(i + 1, j), (i, j + 1)]:
                if a < m and b < n:
                    w = a * n + b
                    adj[v] |= 1 << w
                    adj[w] |= 1 << v
    return adj


cases = [
    ("C_6", cycle(6), 12),
    ("C_52", cycle(52), 104),
    ("K_5", complete(5), 120),
    ("K_8", complete(8), 40320),
    ("Petersen", petersen(), 120),
    ("grid3x3", grid(3, 3), 8),
    ("grid3x4", grid(3, 4), 4),
    ("grid4x5", grid(4, 5), 8),
]
for name, adj, expected in cases:
    autos = C.automorphisms(adj)
    ok = len(autos) == expected
    # verify each is a genuine automorphism
    n = len(adj)
    for sig in autos:
        assert sorted(sig) == list(range(n))
        for u in range(n):
            img_nb = {sig[v] for v in range(n) if adj[u] >> v & 1}
            assert img_nb == {v for v in range(n) if adj[sig[u]] >> v & 1}
    print(f"{name:10s} |Aut|={len(autos):6d} expected {expected:6d} {'OK' if ok else 'MISMATCH'}")

# networkx cross-check on the stored 2-ovoid's induced graph
stored, stored_pts, news, stage = C.load_examples()
Sl, loc, adj, edges = C.induced_graph(stored_pts)
G = nx.Graph()
G.add_nodes_from(range(52))
G.add_edges_from(edges)
gm = list(nx.algorithms.isomorphism.GraphMatcher(G, G).isomorphisms_iter())
print("networkx |Aut(Gamma_stored)| =", len(gm))
mine = C.automorphisms(adj)
print("custom   |Aut(Gamma_stored)| =", len(mine))
print("degrees", sorted({d for _, d in G.degree()}), "edges", G.number_of_edges(),
      "triangles", sum(nx.triangles(G).values()) // 3)
