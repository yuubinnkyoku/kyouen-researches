#!/usr/bin/env python3
# compare_catalog.py — set-equality comparison of the Node (h,s,c,d)-parameter
# circle catalog (dumped by dump_catalog_node.js) against the independent
# Python Fraction-circumcenter catalog (same construction as verify_stage11.py).
#   python3 compare_catalog.py <m> <node_dump.json> <logfile>
import sys, json
from fractions import Fraction
from itertools import combinations

def build_catalog(m):
    pts = [(x, y) for y in range(4) for x in range(m)]
    circles = {}
    for p, q, r in combinations(pts, 3):
        d = (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])
        if d == 0:
            continue
        ax, ay = p; bx, by = q; cx, cy = r
        d2 = 2*(ax*(by-cy) + bx*(cy-ay) + cx*(ay-by))
        ux = ((ax*ax+ay*ay)*(by-cy) + (bx*bx+by*by)*(cy-ay) + (cx*cx+cy*cy)*(ay-by)) / d2
        uy = ((ax*ax+ay*ay)*(cx-bx) + (bx*bx+by*by)*(ax-cx) + (cx*cx+cy*cy)*(bx-ax)) / d2
        r2 = (ax-ux)**2 + (ay-uy)**2
        circles.setdefault((ux, uy, r2), set()).update([p, q, r])
    fam = set()
    for (ux, uy, r2), _ in circles.items():
        full = frozenset((x, y) for (x, y) in pts if (x-ux)**2 + (y-uy)**2 == r2)
        if len(full) >= 6:
            fam.add(full)
    return fam

m = int(sys.argv[1])
node = json.load(open(sys.argv[2]))
assert node["m"] == m and node["circles"] == len(node["sets"])
node_fam = set(frozenset(map(tuple, s)) for s in node["sets"])
py_fam = build_catalog(m)
only_node = node_fam - py_fam
only_py = py_fam - node_fam
res = {"m": m, "node_circles": len(node_fam), "python_circles": len(py_fam),
       "set_equality": not only_node and not only_py,
       "only_node": len(only_node), "only_python": len(only_py)}
open(sys.argv[3], "w").write(json.dumps(res) + "\n")
print(json.dumps(res))
sys.exit(0 if res["set_equality"] else 1)
