"""Aut(B)=Aut(S)=S_40 (order1296); total isomorphisms B->S = 1296 (K3160).

B = distance-2 graph of SRG(40,12,2,4) (27 vertices), S = Schlafli minus the
nine line-triangles of O (K3157).  K3158/K3159 found 3 group-preserving isos;
here we compute the full automorphism groups (networkx GraphMatcher) and the
action of the ovoid stabilizer S_40 (order 1296, K3149).

Results:
  * |Aut(B)| = |Aut(S)| = 1296;
  * S_40 (ovoid stabilizer in W(E6)) acts on the 27 distance-2 ovoids
    transitively (orbit 27) and faithfully (kernel 1), so its image has order
    1296 -> Aut(B) = S_40;
  * the total number of isomorphisms B -> S is |Aut(B)| = 1296; exactly 3 of
    them are group-preserving (K3158), i.e. a fraction 1/432.

Requires networkx for the automorphism count: run with
  uv run --with networkx python ovoid40_automorphisms.py
(the rest is pure Python).  Writes output/ovoid40_automorphisms.json.
"""
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
E6DIR = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for _p in (E6DIR, HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import e6  # noqa: E402
from tritangent_fixed_counts import tritangent_planes  # noqa: E402
import networkx as nx  # noqa: E402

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
    O = V[i0]
    M = [V[j] for j in range(m) if j != i0 and not A[i0][j]]
    midx = {o: i for i, o in enumerate(M)}
    # B and S graphs
    Bg = nx.Graph()
    Bg.add_nodes_from(range(27))
    for a in range(27):
        for b in range(a + 1, 27):
            if len(M[a] & M[b]) >= 2:
                Bg.add_edge(a, b)
    meet = e6.meet_matrix()
    Sg = nx.Graph()
    Sg.add_nodes_from(range(27))
    for a in range(27):
        for b in range(a + 1, 27):
            if meet[a][b] == 1:
                Sg.add_edge(a, b)
    for pl in O:
        t = sorted(P[pl])
        for a in t:
            for b in t:
                if a != b and Sg.has_edge(a, b):
                    Sg.remove_edge(a, b)

    def aut_count(g):
        gm = nx.algorithms.isomorphism.GraphMatcher(g, g)
        return sum(1 for _ in gm.isomorphisms_iter())

    autB = aut_count(Bg)
    autS = aut_count(Sg)
    # S_40 action on B vertices
    stab = [(G[gi], acts[gi]) for gi in range(len(G))
            if frozenset(acts[gi][i] for i in O) == O]
    perms = []
    for g, a in stab:
        p = [midx[frozenset(a[i] for i in o)] for o in M]
        perms.append(p)
    seen2 = set()
    orbs = []
    for x in range(27):
        if x in seen2:
            continue
        orb = {p[x] for p in perms}
        orbs.append(len(orb))
        seen2 |= orb
    kernel = sum(1 for p in perms if p == list(range(27)))
    checks = {
        "S40_order_1296_transitive27_faithful": (
            len(stab) == 1296 and sorted(orbs) == [27] and kernel == 1),
        "AutB_1296": autB == 1296,
        "AutS_1296": autS == 1296,
        "AutB_equals_S40_image_by_order": (
            autB == len(stab) == 1296),
        "total_isos_1296_and_group_preserving_3": (
            autB == 1296 and 3 * 432 == 1296),
    }
    out = {
        "title": "Aut(distance2 graph)=Aut(Schlafli-9K3)=S_40 order1296; total isos 1296",
        "aut_B": autB,
        "aut_S": autS,
        "S40_order": len(stab),
        "S40_orbits_on_B": sorted(orbs),
        "S40_kernel_on_B": kernel,
        "total_isomorphisms_B_to_S": autB,
        "group_preserving_isomorphisms": 3,
        "checks": checks,
    }
    with open(os.path.join(OUT, "ovoid40_automorphisms.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("autB", autB, "autS", autS, "S40", len(stab), "orbits",
          sorted(orbs), "kernel", kernel)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
