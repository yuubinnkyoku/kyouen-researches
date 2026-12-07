"""Two-level reduction: mu(q) from a maximum independent set on <= 48 vertices.

Let p0 be a point of W(3,q).  Since Sp(4,q) is transitive on points, every cap
is equivalent to one containing p0, so

    mu(q) = 1 + alpha(H),          H = collinearity graph on X = {x : B(p0,x) != 0}

(the points not collinear with p0; a cap containing p0 is p0 plus an
independent set of H).  The transvections tau_v with v in p0^perp fix p0; by
stabiliser.py there is a subgroup of the stabiliser of p0 that is transitive on
X (orbit = |X| for q = 3,5,7).  Hence H is vertex-transitive, and for any
v0 in X

    alpha(H) = 1 + alpha(H[N(v0)]),   mu(q) = 2 + alpha(H[N(v0)]),

where N(v0) = {u in X : B(u,v0) = 0} has 8, 24, 48 points for q = 3, 5, 7.

So the cap number is decided by a maximum independent set on at most 48
vertices.  This script writes the complement (a non-collinearity graph, where a
clique is an independent set) as a graph file for cap_exact --graph.
"""
import json
import os
import subprocess

import stabiliser

HERE = os.path.dirname(os.path.abspath(__file__))
SOLVER = os.path.join(HERE, "cap_exact")


def reduce_model(q):
    pts = stabiliser.points(q)
    p0 = pts[0]
    B = stabiliser.B
    outside = [i for i in range(len(pts)) if B(p0, pts[i], q) != 0]
    v0 = outside[0]
    nbr = [u for u in outside if u != v0 and B(pts[u], pts[v0], q) == 0]
    # graph on nbr with edges for NON-collinearity: a clique is a set of
    # pairwise non-collinear points, i.e. an independent set of H[N(v0)].
    pos = {u: k for k, u in enumerate(nbr)}
    edges = []
    for a in range(len(nbr)):
        for b in range(a + 1, len(nbr)):
            if B(pts[nbr[a]], pts[nbr[b]], q) != 0:
                edges.append((pos[nbr[a]], pos[nbr[b]]))
    return {"q": q, "outside": len(outside), "second_level": len(nbr),
            "edges": edges, "points": [pts[u] for u in nbr]}


def solve(q, tmpdir=None):
    tmpdir = tmpdir or os.path.join(HERE, "output")
    os.makedirs(tmpdir, exist_ok=True)
    m = reduce_model(q)
    path = os.path.join(tmpdir, "second_level_q%d.txt" % q)
    with open(path, "w", newline="\n") as f:
        f.write("%d %d\n" % (m["second_level"], len(m["edges"])))
        for u, v in m["edges"]:
            f.write("%d %d\n" % (u, v))
    out = subprocess.run([SOLVER, "--graph", path], capture_output=True, text=True)
    sol = json.loads(out.stdout)
    return {"q": q, "outside": m["outside"], "second_level": m["second_level"],
            "alpha_second_level": sol["omega"], "complete": sol["complete"],
            "nodes": sol["nodes"],
            "mu": 2 + sol["omega"]}


if __name__ == "__main__":
    import sys

    for q in (int(a) for a in (sys.argv[1:] or ["3", "5", "7"])):
        print(json.dumps(solve(q), sort_keys=True))
