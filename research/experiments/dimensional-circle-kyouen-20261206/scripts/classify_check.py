#!/usr/bin/env python3
# classify_check.py — machine verification of the SPLIT CLASSIFICATION theorem for
# boxes B(2,b,c) = {0,1} x {0..b-1} x {0..c-1}  (x in {0,1}).
#
# THEOREM (split classification).  A 4-set Q of distinct points of B(2,b,c) is
# forbidden (4 concyclic or 4 collinear in 3D) iff exactly one of:
#   (P) Q lies inside one x-slice and is a forbidden quad of the planar b x c grid
#        (planar circle or planar line with >= 4 grid points);
#   (C) |Q cap slice0| = |Q cap slice1| = 2, and writing the two slice-0 points
#       (0,y1,z1),(0,y2,z2) and the two slice-1 points (1,y3,z3),(1,y4,z4):
#       the projected pairs lie on PARALLEL lines of the (y,z) grid with common
#       primitive direction d=(dy,dz), and
#           (y1+y2)*dy + (z1+z2)*dz == (y3+y4)*dy + (z3+z4)*dz   (*)
#       (equal sums of the along-line coordinates, scaled to integers).
#
# Proof sketch (hand): a circle lies in a plane Pi; Pi meets the parallel planes
# x=0, x=1 in parallel lines (or Pi is x=const => all 4 points in one slice).
# A circle meets a line in <= 2 points, so the split is 4+0, 0+4 or 2+2 (never 3+1).
# A 3D line meets x=0 in <= 1 point unless it lies in a slice, so collinear quads
# are planar.  For the 2+2 case the two chords lie on the parallel lines; the
# circle center is on both perpendicular bisectors, which are parallel lines;
# they coincide iff the along-line coordinates of the two chord midpoints are
# equal, i.e. v1+v2 = v3+v4 with v = p.e2, e2 = d/|d|; multiplying by |d| gives (*).
# Coplanarity is automatic (two parallel 3D lines span a plane), and with the
# common bisector line the equidistance |C-p1|=|C-p3| is a linear equation in the
# remaining coordinate with nonzero coefficient (a != b), so (*) is also sufficient.
#
# This script checks BOTH inclusions on a concrete box, with geometry code that
# shares nothing with the JS implementation:
#   [A] catalog \u2286 classification: every quad of the JS 3D catalog (direct 3D
#       geometry) has split 4+0 / 0+4 (then it must be a planar forbidden quad of
#       the b x c grid, re-tested by an independent Fraction planar test) or 2+2
#       (then the projected pairs must be parallel and satisfy (*)).
#   [B] classification \u2286 catalog: the set of all (P) quads (built by an
#       independent Python planar catalog of the b x c grid, lifted to both
#       slices) plus all (C) quads (all 2+2 combos with parallel projections
#       satisfying (*)) equals the JS catalog quad set exactly.
#
# Usage: python3 classify_check.py <catalog.json>
# Output: JSON report on stdout.

import json, sys, itertools
from fractions import Fraction

cat = json.load(open(sys.argv[1]))
a, b, c = cat["box"]
assert a == 2, 'classification theorem is for x in {0,1} boxes'
N = cat["n_points"]

def pid(x, y, z):
    return x + a * (y + b * z)
def unpack(i):
    x = i % a; y = (i // a) % b; z = i // (a * b)
    return (x, y, z)

# ---------------- independent planar geometry (b x c grid, Fraction) ----------
def planar_forbidden(p1, p2, p3, p4):
    # 4 distinct points of Z^2: collinear or concyclic?  (Fraction-exact)
    u = (p2[0]-p1[0], p2[1]-p1[1]); v = (p3[0]-p1[0], p3[1]-p1[1])
    if u[0]*v[1] - u[1]*v[0] == 0:
        w = (p4[0]-p1[0], p4[1]-p1[1])
        return (u[0]*w[1] - u[1]*w[0] == 0)  # collinear iff p4 on the same line
    # circumcenter of p1,p2,p3 (Fractions), then equidistance to p4
    n1 = p1[0]*p1[0] + p1[1]*p1[1]
    s2 = p2[0]*p2[0] + p2[1]*p2[1] - n1
    s3 = p3[0]*p3[0] + p3[1]*p3[1] - n1
    det = u[0]*v[1] - u[1]*v[0]
    cx = Fraction(v[1]*s2 - u[1]*s3, 2*det)
    cy = Fraction(u[0]*s3 - v[0]*s2, 2*det)
    def r2(p): return (p[0]-cx)**2 + (p[1]-cy)**2
    return r2(p1) == r2(p4)

def planar_catalog(bb, cc):
    # all forbidden quads of the bb x cc grid, from scratch (Fraction geometry)
    pts = [(y, z) for z in range(cc) for y in range(bb)]
    n = len(pts)
    forb = set()
    for comb in itertools.combinations(range(n), 4):
        if planar_forbidden(pts[comb[0]], pts[comb[1]], pts[comb[2]], pts[comb[3]]):
            forb.add(tuple(sorted(comb)))
    return pts, forb

grid_pts, planar_quads = planar_catalog(b, c)

# ---------------- [B] build the classification quad set ----------------------
def prim_dir(p, q):
    # primitive integer direction of the (y,z)-line through grid cells p, q
    def gcd(x, y):
        x, y = abs(x), abs(y)
        while y: x, y = y, x % y
        return x
    dy, dz = q[0]-p[0], q[1]-p[1]
    g = gcd(dy, dz)
    return (dy // g, dz // g)

cls_quads = set()
# (P): lift each planar forbidden quad to slice 0 and slice 1
cell_id = {}   # (y,z) -> index within the b x c grid point list
for i, p in enumerate(grid_pts): cell_id[p] = i
for q in planar_quads:
    for x in (0, 1):
        ids = tuple(sorted(pid(x, grid_pts[i][0], grid_pts[i][1]) for i in q))
        cls_quads.add(ids)
n_typeP = 2 * len(planar_quads)

# (C): all 2+2 combos with parallel projections satisfying (*)
cells = [(y, z) for z in range(c) for y in range(b)]
nC = 0
pairs = list(itertools.combinations(range(len(cells)), 2))
pair_dir = {}
for (i, j) in pairs:
    pair_dir[(i, j)] = prim_dir(cells[i], cells[j])
for (i, j) in pairs:
    (y1, z1), (y2, z2) = cells[i], cells[j]
    d = pair_dir[(i, j)]
    s0 = (y1+y2)*d[0] + (z1+z2)*d[1]
    for (k, l) in pairs:
        d2 = pair_dir[(k, l)]
        if d2 != d and d2 != (-d[0], -d[1]): continue
        (y3, z3), (y4, z4) = cells[k], cells[l]
        s1 = (y3+y4)*d[0] + (z3+z4)*d[1]
        if s0 == s1:
            ids = tuple(sorted((pid(0, y1, z1), pid(0, y2, z2), pid(1, y3, z3), pid(1, y4, z4))))
            cls_quads.add(ids); nC += 1

# ---------------- [A] catalog quads must satisfy the classification ----------
js_quads = set(tuple(sorted(q)) for q in cat["quads"])
bad_split = 0; bad_P = 0; bad_C = 0
type_counts = {'4+0': 0, '0+4': 0, '2+2': 0, 'other': 0}
for q in js_quads:
    pts = [unpack(i) for i in q]
    n0 = sum(1 for p in pts if p[0] == 0)
    if n0 in (0, 4):
        type_counts['4+0' if n0 == 4 else '0+4'] += 1
        # must be a planar forbidden quad of the grid
        gq = tuple(sorted(cell_id[(p[1], p[2])] for p in pts))
        if gq not in planar_quads: bad_P += 1
    elif n0 == 2:
        type_counts['2+2'] += 1
        s0 = [p for p in pts if p[0] == 0]; s1 = [p for p in pts if p[0] == 1]
        d01 = prim_dir((s0[0][1], s0[0][2]), (s0[1][1], s0[1][2]))
        d23 = prim_dir((s1[0][1], s1[0][2]), (s1[1][1], s1[1][2]))
        par = (d01 == d23) or (d01 == (-d23[0], -d23[1]))
        sum0 = (s0[0][1]+s0[1][1])*d01[0] + (s0[0][2]+s0[1][2])*d01[1]
        sum1 = (s1[0][1]+s1[1][1])*d01[0] + (s1[0][2]+s1[1][2])*d01[1]
        if not (par and sum0 == sum1): bad_C += 1
    else:
        type_counts['other'] += 1; bad_split += 1

only_js = js_quads - cls_quads
only_cls = cls_quads - js_quads

report = {
    'box': [a, b, c],
    'js_catalog_quads': len(js_quads),
    'split_types_in_catalog': type_counts,
    'bad_splits_(3plus1)': bad_split,
    'bad_planar_(P)': bad_P,
    'bad_crossing_(C)': bad_C,
    'classification_quads': len(cls_quads),
    'type_P_lifted': n_typeP,
    'type_C_candidates_passing_sum': nC,
    'only_in_js_catalog': len(only_js),
    'only_in_classification': len(only_cls),
    'sets_equal': (only_js == set() and only_cls == set() and bad_split == 0 and bad_P == 0 and bad_C == 0),
}
print(json.dumps(report, indent=1))
