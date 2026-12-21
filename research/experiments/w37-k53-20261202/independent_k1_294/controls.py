"""Independent cross-checks with HiGHS (scipy.optimize.milp) and the root
colouring bound of the branch and bound.

* milp_mis(graph) : max sum x  s.t.  x_a + x_b <= 1 for every edge of H
                   (i.e. a maximum independent set of H), solved with HiGHS.
* root_colour(graph_of_complement) : number of colours produced by the greedy
                   sequential colouring used as the B&B bound at the root.

Controls: q = 3 (alpha(H) = 6), q = 5 (alpha(H) = 17, alpha(H') = 16,
alpha(H'') = 15).  These are the calibration values the solver must reproduce.
"""
from __future__ import annotations

import json
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix


def load_graph(path):
    with open(path, encoding="utf-8") as f:
        n, m = map(int, f.readline().split())
        ed = [tuple(int(x) for x in ln.split()) for ln in f if ln.strip()]
    assert len(ed) == m
    return n, ed


def milp_mis(path, timelimit=300.0):
    """Maximum independent set of H, where `path` holds the COMPLEMENT of H.

    The constraints are the edges of H itself: x_a + x_b <= 1 for a ~_H b.
    """
    n, ed = load_graph(path)          # edges of complement(H)
    eset = set(ed)
    h_edges = [(a, b) for a in range(n) for b in range(a + 1, n) if (a, b) not in eset]
    rows, cols = [], []
    for i, (a, b) in enumerate(h_edges):
        rows += [i, i]
        cols += [a, b]
    A = coo_matrix((np.ones(len(rows)), (rows, cols)), shape=(len(h_edges), n)).tocsr()
    res = milp(c=-np.ones(n),
               constraints=LinearConstraint(A, -np.inf, 1.0),
               integrality=np.ones(n),
               bounds=Bounds(0, 1),
               options={"time_limit": timelimit, "mip_rel_gap": 0.0, "disp": False})
    return {"graph": path, "n": n, "H_edges": len(h_edges), "status": int(res.status),
            "alpha_or_bound": None if res.x is None else int(round(-res.fun)),
            "dual_bound": None if res.mip_dual_bound is None else float(-res.mip_dual_bound)}


def greedy_colours(path):
    """Reproduce the B&B root colouring bound on the complement graph."""
    n, ed = load_graph(path)
    adj = [0] * n
    for a, b in ed:
        adj[a] |= 1 << b
        adj[b] |= 1 << a
    cls = []
    for v in range(n):
        placed = False
        for c in cls:
            m = 0
            for u in c:
                m |= 1 << u
            if not (adj[v] & m):
                c.append(v)
                placed = True
                break
        if not placed:
            cls.append([v])
    return len(cls), [len(c) for c in cls]


def main():
    out = {"milp": [], "root_colour_bound": {}}
    for g in ("Gq3.txt", "Gq5.txt", "G294q5.txt", "G252q5.txt"):
        t = time.time()
        r = milp_mis(g, 120.0)
        r["wall"] = round(time.time() - t, 2)
        out["milp"].append(r)
        print(json.dumps(r), flush=True)
    for g in ("G294q7.txt", "G252q7.txt", "G294q7_fib.txt", "G252q7_fib.txt"):
        k, sizes = greedy_colours(g)
        out["root_colour_bound"][g] = {"colours": k, "class_sizes": sorted(sizes, reverse=True)[:10]}
        print(g, "root greedy colouring bound =", k, flush=True)
    with open("controls.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)


if __name__ == "__main__":
    main()
