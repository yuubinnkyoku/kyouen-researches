#!/usr/bin/env python3
# independent_catalog.py — INDEPENDENT circle catalog for the 4 x m board (q=6).
# Method: all C(4m,3) point triples -> exact Fraction circumcenter (or skip
# collinear triples) -> group all board points on the same circle -> keep
# circles with >= 6 board points.  Completely different from the Node
# generator (which enumerates (h, s, c, d) parameter keys).
# Compares the point-set family with the Node dump (set equality, both ways).
import json, sys
from fractions import Fraction
from itertools import combinations

def catalog(m):
    pts = [(x, y) for y in range(4) for x in range(m)]
    circles = {}
    for p, q, r in combinations(pts, 3):
        # collinear?
        d = (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])
        if d == 0:
            continue
        # circumcenter by Fraction linear algebra
        ax, ay = p; bx, by = q; cx, cy = r
        d2 = 2*(ax*(by-cy) + bx*(cy-ay) + cx*(ay-by))
        ux = ((ax*ax+ay*ay)*(by-cy) + (bx*bx+by*by)*(cy-ay) + (cx*cx+cy*cy)*(ay-by)) / d2
        uy = ((ax*ax+ay*ay)*(cx-bx) + (bx*bx+by*by)*(ax-cx) + (cx*cx+cy*cy)*(bx-ax)) / d2
        r2 = (ax-ux)**2 + (ay-uy)**2
        key = (ux, uy, r2)  # center AND radius^2: concentric circles stay distinct
        circles.setdefault(key, set()).update([p, q, r])
    # add all board points lying on each circle
    fam = set()
    for (ux, uy, r2), members in circles.items():
        full = frozenset((x, y) for (x, y) in pts if (x-ux)**2 + (y-uy)**2 == r2)
        if len(full) >= 6:
            fam.add(full)
    return fam

def main():
    ok_all = True
    for m in (10, 14, 15):
        with open(f"output/catalog_node_m{m}.json") as f:
            node = json.load(f)
        node_fam = set(frozenset(map(tuple, c)) for c in node["circles"])
        py_fam = catalog(m)
        same = node_fam == py_fam
        # structural stats
        sizes = {}
        for c in py_fam:
            sizes[len(c)] = sizes.get(len(c), 0) + 1
        # incidence stats (per board point, over catalog circles)
        inc = {}
        for c in py_fam:
            for p in c:
                inc[p] = inc.get(p, 0) + 1
        maxinc = max(inc.values()) if inc else 0
        print(json.dumps({
            "m": m, "node_circles": len(node_fam), "python_circles": len(py_fam),
            "set_equality": same, "only_node": len(node_fam - py_fam),
            "only_python": len(py_fam - node_fam),
            "size_hist": sizes, "max_point_incidence": maxinc,
            "incidence_hist": {k: sum(1 for v in inc.values() if v == k) for k in sorted(set(inc.values()))},
        }))
        if not same:
            ok_all = False
    print(json.dumps({"independent_catalog": "PASS" if ok_all else "FAIL"}))
    sys.exit(0 if ok_all else 1)

main()
