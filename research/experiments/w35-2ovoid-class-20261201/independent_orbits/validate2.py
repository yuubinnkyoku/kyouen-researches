"""Second validation pass:
  * |Aut(Gamma)| by networkx VF2 for all six examples (independent implementation)
  * closure of the matrix stabiliser sets under multiplication / inverses
  * spectra of the induced graphs
  * pairwise intersection sizes between the six examples
  * explicit check that the stored stabiliser is not conjugate-free ... i.e. that
    the three classes really have different |Stab_Sp| (8, 12, 12).
"""
import itertools
from collections import Counter

import networkx as nx
import numpy as np

import orbits_core as C

stored_json, stored_pts, news, stage = C.load_examples()
ex = [("stored", stored_pts)] + [(f"new{i+1}", news[i]) for i in range(5)]

print("== |Aut(Gamma)|: custom vs networkx ==")
for name, S in ex:
    Sl, loc, adj, edges = C.induced_graph(S)
    G = nx.Graph()
    G.add_nodes_from(range(52))
    G.add_edges_from(edges)
    nx_aut = sum(1 for _ in nx.algorithms.isomorphism.GraphMatcher(G, G).isomorphisms_iter())
    my_aut = len(C.automorphisms(adj))
    spec = np.round(np.linalg.eigvalsh(
        np.array([[1.0 if adj[i] >> j & 1 else 0.0 for j in range(52)] for i in range(52)])), 6)
    print(f"{name:7s} custom={my_aut:3d} networkx={nx_aut:3d} match={my_aut==nx_aut} "
          f"spectrum={sorted(Counter(spec.tolist()).items())}")

print()
print("== stabiliser matrices form a group ==")
def mul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(4)) % 5 for j in range(4))
                 for i in range(4))


for name, S in ex:
    r = C.analyse(S)
    mats = r["matrices"]
    closed = all(mul(A, B) in mats for A in mats for B in mats)
    has_inv = all(C.mat_inv(list(map(list, A))) and
                  tuple(tuple(x) for x in C.mat_inv(list(map(list, A)))) in mats
                  for A in mats)
    ident = tuple(tuple(1 if i == j else 0 for j in range(4)) for i in range(4))
    print(f"{name:7s} |Stab_Sp|={len(mats):3d} closed={closed} inverses={has_inv} "
          f"I_in={ident in mats} -I_in={r['minus_I_in_stab']} "
          f"|Aut(Gamma)|={r['aut_order']}")

print()
print("== pairwise intersections ==")
sets = {n: set(S) for n, S in ex}
names = [n for n, _ in ex]
print("        " + "".join(f"{n:>7s}" for n in names))
for a in names:
    print(f"{a:>7s} " + "".join(f"{len(sets[a] & sets[b]):7d}" for b in names))
