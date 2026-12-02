"""Build the complement graphs the max-clique solver consumes, plus the
symmetry-reduced subproblems.

Symmetry reduction (sound, see SUMMARY.md):
  G = Aut(H') contains a group of order |GL(2,q)| acting with two orbits on
  V(H'): the q-1 vertices with u = 0, and the q^2(q-1)-(q-1) others.
  alpha(H') = max(q-1, 1 + alpha(H' - N[v0]))          (v0 = (1,(1,0)))
  because any independent set of size > q-1 uses a vertex of the big orbit and
  the group is transitive on it.  The stabiliser K of v0 has order q and its
  orbits on the remaining q^2(q-1)-q^2 = q^2(q-2) vertices all have size q, so
      alpha(H' - N[v0]) = max over K-orbit reps x of (1 + alpha(M[N_M(x)]))
  with M = H' - N[v0]; i.e. 36 branches for q = 7.
"""
from __future__ import annotations

import json
import sys


def read_graph(path):
    with open(path) as f:
        n, m = map(int, f.readline().split())
        adj = [set() for _ in range(n)]
        for _ in range(m):
            a, b = map(int, f.readline().split())
            adj[a].add(b)
            adj[b].add(a)
    return n, adj


def write_edges(path, n, edges):
    with open(path, "w") as f:
        f.write(f"{n} {len(edges)}\n")
        for a, b in edges:
            f.write(f"{a} {b}\n")


def complement(n, adj, order=None):
    """Return edge list of the complement, relabelled by `order` (a permutation:
    new label of old vertex order[i] is i)."""
    order = order or list(range(n))
    new = {old: i for i, old in enumerate(order)}
    edges = []
    for a in range(n):
        for b in range(a + 1, n):
            if b not in adj[a]:
                edges.append((new[a], new[b]))
    return edges, new


def main(q):
    n, adj = read_graph(f"Hp_q{q}.txt")
    verts = json.load(open(f"Hp_q{q}.json"))
    v0 = [v["v"] for v in verts if v["t"] == 1 and v["u"] == [1, 0]][0]

    # order vertices by decreasing degree in H' (= increasing in complement)
    deg = [len(adj[i]) for i in range(n)]
    order = sorted(range(n), key=lambda i: (-deg[i], i))
    edges, new = complement(n, adj, order)
    write_edges(f"Gc_q{q}.txt", n, edges)

    # M = H' - N[v0] (complement restricted to it), same relabelling
    rest = [i for i in range(n) if i != v0 and i not in adj[v0]]
    rest = sorted(rest, key=lambda x: new[x])
    sub = {old: k for k, old in enumerate(rest)}
    inv_sub = {k: v for v, k in sub.items()}
    medges = []
    for i in range(len(rest)):
        a = rest[i]
        for j in range(i + 1, len(rest)):
            b = rest[j]
            if b not in adj[a]:
                medges.append((sub[a], sub[b]))
    write_edges(f"Gc_q{q}_252.txt", len(rest), medges)

    out = {"q": q, "n": n, "m": len(edges), "v0": v0, "v0_new": new[v0],
           "rest": len(rest), "rest_edges": len(medges),
           "new_of": {str(k): v for k, v in new.items()},
           "rest_of": {str(k): v for k, v in sub.items()},
           "degHp": deg}
    json.dump(out, open(f"comp_q{q}.json", "w"), indent=0)
    print(json.dumps({k: out[k] for k in ("q", "n", "m", "v0", "v0_new", "rest",
                                         "rest_edges")}), flush=True)
    return out


if __name__ == "__main__":
    for q in ([int(a) for a in sys.argv[1:]] or [3, 5, 7]):
        main(q)
