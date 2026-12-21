#!/usr/bin/env python3
# catalog_check.py - independent verification of a 3D box forbidden-quad catalog.
# For EVERY 4-subset of the box points, decides forbidden (4 collinear or 4
# concyclic) with a geometry pipeline independent of quad_geometry.js
# (which uses rank + 3x3 minors of the augmented matrix):
#   3D collinearity via cross products;
#   coplanarity via triple product;
#   circumcenter solved explicitly in 3D (Cramer-type particular solution
#   C0 = (a*(u3 x n) + b*(n x u2))/|n|^2 with a=|u2|^2/2, b=|u3|^2/2, n=u2 x u3),
#   then the 4th point is on the circle iff 2*C0.u4 = |u4|^2 (exact Fractions).
# Compares the resulting forbidden-quad set with the catalog bidirectionally.
# Usage: python3 catalog_check.py cat.json
import json, sys, itertools
from fractions import Fraction

cat = json.load(open(sys.argv[1]))
a, b, c = cat["box"]
pts = [(x, y, z) for z in range(c) for y in range(b) for x in range(a)]
N = len(pts)
assert N == cat["n_points"], "point count mismatch"

def cross(u, v):
    return (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
def dot(u, v):
    return u[0]*v[0]+u[1]*v[1]+u[2]*v[2]

def forbidden4(p1, p2, p3, p4):
    u2 = tuple(p2[i]-p1[i] for i in range(3))
    u3 = tuple(p3[i]-p1[i] for i in range(3))
    u4 = tuple(p4[i]-p1[i] for i in range(3))
    n = cross(u2, u3)
    if n == (0, 0, 0):
        # p1,p2,p3 collinear: all four collinear iff u4 parallel too
        return cross(u2, u4) == (0, 0, 0)
    if dot(n, u4) != 0:
        return False  # non-coplanar -> no common circle
    # coplanar, p1p2p3 non-collinear: explicit circumcenter (Fraction-exact)
    aa = Fraction(dot(u2, u2), 2)
    bb = Fraction(dot(u3, u3), 2)
    nn = dot(n, n)
    w = cross(u3, n)
    v = cross(n, u2)
    C0 = tuple((aa*w[i] + bb*v[i]) / nn for i in range(3))
    return 2*dot(C0, u4) == dot(u4, u4)

mine = set()
tested = 0
for comb in itertools.combinations(range(N), 4):
    tested += 1
    if forbidden4(pts[comb[0]], pts[comb[1]], pts[comb[2]], pts[comb[3]]):
        mine.add(comb)
theirs = set(tuple(sorted(q)) for q in cat["quads"])
assert len(theirs) == cat.get("n_forbidden_quads", len(theirs)), "catalog quad count field mismatch"
only_mine = mine - theirs
only_theirs = theirs - mine
print(json.dumps({
    "box": cat["box"], "n_points": N, "subsets_tested": tested,
    "python_forbidden": len(mine), "catalog_forbidden": len(theirs),
    "only_in_python": len(only_mine), "only_in_catalog": len(only_theirs),
    "sets_equal": (not only_mine) and (not only_theirs)
}, indent=1))
