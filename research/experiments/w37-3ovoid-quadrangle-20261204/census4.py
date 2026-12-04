"""Clean exact census of induced 4-vertex subgraphs of G = W[S].

The classification uses the degree sequence, which is a complete invariant for
the 9 possible induced subgraphs (e <= 4; e >= 5 is impossible for an m-ovoid
with m >= 2 because every edge lies in exactly one triangle and there is no K4):

  e=0            (0,0,0,0)   E0
  e=1            (1,1,0,0)   E1
  e=2            (2,1,1,0)   P3        (1,1,1,1)  2K2
  e=3            (2,2,1,1)   P4        (3,1,1,1)  K13       (2,2,2,0)  K3K1
  e=4            (3,2,2,1)   paw       (2,2,2,2)  C4
"""

import itertools

TYPES = ["E0", "E1", "P3", "2K2", "P4", "K13", "K3K1", "paw", "C4", "dense"]

KEY = {
    (0, 0, 0, 0): "E0",
    (1, 1, 0, 0): "E1",
    (2, 1, 1, 0): "P3",
    (1, 1, 1, 1): "2K2",
    (2, 2, 1, 1): "P4",
    (3, 1, 1, 1): "K13",
    (2, 2, 2, 0): "K3K1",
    (3, 2, 2, 1): "paw",
    (2, 2, 2, 2): "C4",
}


def census(S, adjmask):
    S = sorted(S)
    n = len(S)
    pos = {v: i for i, v in enumerate(S)}
    am = []
    for v in S:
        m = adjmask[v]
        am.append(sum(1 << pos[u] for u in S if u != v and (m >> u) & 1))
    cnt = {k: 0 for k in TYPES}
    for i, j, k, l in itertools.combinations(range(n), 4):
        quad = (i, j, k, l)
        degs = []
        for x in quad:
            d = 0
            for y in quad:
                if x != y and (am[x] >> y) & 1:
                    d += 1
            degs.append(d)
        key = tuple(sorted(degs, reverse=True))
        t = KEY.get(key)
        if t is None:
            cnt["dense"] += 1
        else:
            cnt[t] += 1
    return cnt
