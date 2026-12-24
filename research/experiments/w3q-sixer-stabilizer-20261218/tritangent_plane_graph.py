"""Tritangent-plane collinearity graph is SRG(45,12,3,3) (K3131).

Vertices = 45 tritangent planes (3-line sets); two planes are adjacent when
they share a line.  We verify:

  * each of the 27 lines lies in exactly 5 tritangent planes;
  * every vertex has degree 12;
  * adjacent planes have lambda=3 common neighbours, nonadjacent mu=3;
  * A^2 = 9 I + 3 J  (equiv. k=12, lambda=mu=3);
  * edges = 270, triangles = 270;
  * trace A=0, trace A^2=540, trace A^3=1620, consistent with spectrum
    12^1, 3^20, (-3)^24.

The graph is the point graph of the generalized quadrangle GQ(2,4)
(45 points, 27 lines of size 3).  Writes output/tritangent_plane_graph.json.
"""
import json
import os
import sys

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
    assert n == 45
    adj = [set() for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if P[i] & P[j]:
                adj[i].add(j)
                adj[j].add(i)
    deg = [len(x) for x in adj]
    # line multiplicities
    line_mult = {}
    for plane in P:
        for line in plane:
            line_mult[line] = line_mult.get(line, 0) + 1
    # lambda / mu
    lam = set()
    mu = set()
    for i in range(n):
        for j in range(i + 1, n):
            c = len(adj[i] & adj[j])
            if j in adj[i]:
                lam.add(c)
            else:
                mu.add(c)
    # A^2 = 9I + 3J check
    a2_ok = True
    for i in range(n):
        for j in range(n):
            c = len(adj[i] & adj[j])
            target = 12 if i == j else 3
            if c != target:
                a2_ok = False
    edges = sum(deg) // 2
    # triangles: sum over edges of common neighbours /3
    tri_edges = sum(len(adj[i] & adj[j]) for i in range(n) for j in adj[i] if i < j)
    triangles = tri_edges // 3
    # traces from adjacency powers
    tr1 = 0  # no loops
    tr2 = sum(deg)  # trace(A^2) = sum_i (A^2)_{ii} = sum_i deg(i)
    # trace(A^3) = sum_{i,j} A_{ij} (A^2)_{ji}; each ordered edge has 3 common nbrs
    tr3 = sum(len(adj[i] & adj[j]) for i in range(n) for j in adj[i])
    checks = {
        "45_planes_27_lines": n == 45 and len(line_mult) == 27,
        "each_line_in_5_planes": set(line_mult.values()) == {5},
        "regular_degree_12": set(deg) == {12},
        "lambda_3_mu_3": lam == {3} and mu == {3},
        "A2_equals_9I_plus_3J": a2_ok,
        "edges_270_triangles_270": edges == 270 and triangles == 270,
        "traces_0_540_1620": tr1 == 0 and tr2 == 540 and tr3 == 1620,
    }
    out = {
        "title": "Tritangent-plane collinearity graph is SRG(45,12,3,3)",
        "n": n,
        "line_multiplicities": sorted(set(line_mult.values())),
        "degree": deg[0],
        "lambda": sorted(lam),
        "mu": sorted(mu),
        "edges": edges,
        "triangles": triangles,
        "traces_A_A2_A3": [tr1, tr2, tr3],
        "spectrum_expected": {"12": 1, "3": 20, "-3": 24},
        "checks": checks,
    }
    with open(os.path.join(OUT, "tritangent_plane_graph.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("degree", set(deg), "lam", lam, "mu", mu, "edges", edges,
          "triangles", triangles, "traces", tr1, tr2, tr3)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
