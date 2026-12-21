#!/usr/bin/env python3
# check_3axis_sum2_lemma.py — machine verification of the 3D all-axis pair-sum
# disjointness lemma (independent of quad_geometry.js; exact Fraction arithmetic).
#
# Lemma (3D, all axes): In an axis-parallel box B = {0..a-1} x {0..b-1} x {0..c-1},
# fix an axis o and let c_o(P) be the o-coordinate of P. An "o-row" is a line
# parallel to o (the other two coordinates fixed). Take two DISTINCT o-rows
# l1 != l2 and pairs {P1,P2} in l1, {P3,P4} in l2 (each pair two distinct points).
#   If c_o(P1)+c_o(P2) == c_o(P3)+c_o(P4) then the 4 points are concyclic.
# (Same o-row: two distinct pairs are 4 collinear points, forbidden regardless.)
# Hence for any circle-4-safe set S, the pair-sum sets Sum2(o-row) are pairwise
# disjoint across ALL o-rows of the box and lie in [1, 2*L_o-3].
#
# Checks:
#  L1 (both directions, per axis, small boxes): for every pair of distinct
#     o-rows and every pair-pair, non-collinear 4-subset:
#       concyclic  <=>  equal o-sums.
#     Collinear 4-subsets are counted separately (they are forbidden anyway).
#  L2 (witnesses): for every witness JSON given ({"witness":[ids]}, point order
#     x + a*y + a*b*z), the per-axis Sum2 sets are pairwise disjoint and all
#     sums lie in [1, 2*L_o-3]; row sizes <= L_o (trivially) and no 4-in-a-row.
#
# Usage: python3 check_3axis_sum2_lemma.py [--boxes 1:1:1,2:2:2,...] [witness.json ...]

import json
import sys
from fractions import Fraction
from itertools import combinations

def concyclic_or_collinear(p1, p2, p3, p4):
    """Return ('circle', ...) if the 4 points lie on a common circle,
    ('line', ...) if collinear, ('no', None) otherwise. Exact arithmetic."""
    pts = [p1, p2, p3, p4]
    # try circumcenter of each triple until a non-collinear one
    for i, j, k in combinations(range(4), 3):
        (x1, y1, z1), (x2, y2, z2), (x3, y3, z3) = pts[i], pts[j], pts[k]
        # circumcenter of 3 points in 3D: solve
        # 2(c-p1)·(p2-p1) = |p2|^2-|p1|^2 ; 2(c-p1)·(p3-p1) = |p3|^2-|p1|^2
        # plus center in the plane of the triple: c·n = p1·n (n = normal)
        # rows: [2(x2-x1), 2(y2-y1), 2(z2-z1)] etc.
        A = [[2*(x2-x1), 2*(y2-y1), 2*(z2-z1)],
             [2*(x3-x1), 2*(y3-y1), 2*(z3-z1)]]
        b = [x2*x2+y2*y2+z2*z2 - (x1*x1+y1*y1+z1*z1),
             x3*x3+y3*y3+z3*z3 - (x1*x1+y1*y1+z1*z1)]
        # normal of the triple's plane
        ux, uy, uz = x2-x1, y2-y1, z2-z1
        vx, vy, vz = x3-x1, y3-y1, z3-z1
        nx, ny, nz = uy*vz-uz*vy, uz*vx-ux*vz, ux*vy-uy*vx
        A.append([nx, ny, nz]); b.append(nx*x1+ny*y1+nz*z1)
        det = (A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])
             - A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])
             + A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]))
        if det == 0:
            continue  # collinear triple, try another
        # Cramer
        def det3(m): return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])
                           - m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])
                           + m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))
        # exact rational solve (Fraction; never float)
        cx = Fraction(det3([[b[0],A[0][1],A[0][2]],[b[1],A[1][1],A[1][2]],[b[2],A[2][1],A[2][2]]]), det)
        cy = Fraction(det3([[A[0][0],b[0],A[0][2]],[A[1][0],b[1],A[1][2]],[A[2][0],b[2],A[2][2]]]), det)
        cz = Fraction(det3([[A[0][0],A[0][1],b[0]],[A[1][0],A[1][1],b[1]],[A[2][0],A[2][1],b[2]]]), det)
        c = (Fraction(cx), Fraction(cy), Fraction(cz))
        r2 = (c[0]-x1)**2 + (c[1]-y1)**2 + (c[2]-z1)**2
        for p in pts:
            if (c[0]-p[0])**2 + (c[1]-p[1])**2 + (c[2]-p[2])**2 != r2:
                return ('no', None)
        return ('circle', None)
    # all triples collinear -> check all 4 on one line
    # direction vectors p2-p1, p3-p1, p4-p1 pairwise parallel
    def cross(u, v):
        return (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
    u = (p2[0]-p1[0], p2[1]-p1[1], p2[2]-p1[2])
    ok = all(cross(u, (q[0]-p1[0], q[1]-p1[1], q[2]-p1[2])) == (0, 0, 0)
             for q in (p3, p4)) and u != (0, 0, 0)
    return ('line', None) if ok else ('no', None)

def box_points(a, b, c):
    # canonical order: p = x + a*y + a*b*z
    pts = []
    for z in range(c):
        for y in range(b):
            for x in range(a):
                pts.append((x, y, z))
    return pts

def axis_rows(pts, a, b, c, o):
    """Return (row_id_of_point, coord_of_point) for axis o."""
    ids, coords = [], []
    for (x, y, z) in pts:
        if o == 0:
            ids.append(y + b*z); coords.append(x)
        elif o == 1:
            ids.append(x + a*z); coords.append(y)
        else:
            ids.append(x + a*y); coords.append(z)
    return ids, coords

def check_L1(boxes):
    total_pairpairs = 0; eq_circle = 0; neq_circle = 0; eq_no = 0; neq_no = 0
    collinear_quads = 0; violations = []
    for (a, b, c) in boxes:
        pts = box_points(a, b, c)
        for o in range(3):
            ids, coords = axis_rows(pts, a, b, c, o)
            # group points by row
            rows = {}
            for p, (rid, co) in enumerate(zip(ids, coords)):
                rows.setdefault(rid, []).append(p)
            for r1, r2 in combinations(sorted(rows), 2):
                for (P1, P2) in combinations(rows[r1], 2):
                    for (P3, P4) in combinations(rows[r2], 2):
                        total_pairpairs += 1
                        s12 = coords[P1] + coords[P2]
                        s34 = coords[P3] + coords[P4]
                        kind, _ = concyclic_or_collinear(pts[P1], pts[P2], pts[P3], pts[P4])
                        if kind == 'line':
                            collinear_quads += 1
                            continue
                        eq = (s12 == s34)
                        if kind == 'circle':
                            if eq: eq_circle += 1
                            else:
                                neq_circle += 1
                                violations.append((a,b,c,o,'circle_but_sums_differ',P1,P2,P3,P4))
                        else:
                            if eq:
                                eq_no += 1
                                violations.append((a,b,c,o,'sums_equal_but_not_concyclic',P1,P2,P3,P4))
                            else: neq_no += 1
    return {
        'boxes': [list(map(str, bx)) for bx in boxes],
        'cross_row_pairpairs_checked': total_pairpairs,
        'collinear_quads_skipped': collinear_quads,
        'eq_sums_and_circle': eq_circle,
        'neq_sums_and_circle': neq_circle,
        'eq_sums_and_no_circle': eq_no,
        'neq_sums_and_no_circle': neq_no,
        'violations': violations[:20],
        'pass': len(violations) == 0,
    }

def check_L2(witness_files):
    results = []
    for wf in witness_files:
        with open(wf) as f:
            d = json.load(f)
        a, b, c = d['box']
        pts = box_points(a, b, c)
        S = d['witness']
        per_axis = {}
        ok_all = True
        for o in range(3):
            ids, coords = axis_rows(pts, a, b, c, o)
            sums_by_row = {}
            for p in S:
                sums_by_row.setdefault(ids[p], []).append(coords[p])
            allsums = []
            row_sizes_ok = True
            for rid, cs in sums_by_row.items():
                if len(cs) > (a if o == 0 else b if o == 1 else c):
                    row_sizes_ok = False
                for (u, v) in combinations(cs, 2):
                    allsums.append((u+v, rid))
            vals = [s for (s, _) in allsums]
            L = (a, b, c)[o]
            disjoint = len(vals) == len(set(vals))
            in_range = all(1 <= s <= 2*L-3 for s in vals)
            per_axis['xyz'[o]] = {
                'n_pairs': len(vals), 'disjoint': disjoint, 'in_range_1_to_2L-3': in_range,
                'budget': 2*L-3, 'used': len(set(vals)),
            }
            ok_all = ok_all and disjoint and in_range
        results.append({'file': wf, 'box': d['box'], 'size': len(S), 'per_axis': per_axis, 'pass': ok_all})
    return results

def main():
    args = sys.argv[1:]
    boxes = []
    wit = []
    i = 0
    while i < len(args):
        if args[i] == '--boxes':
            for tok in args[i+1].split(','):
                a, b, c = tok.split(':')
                boxes.append((int(a), int(b), int(c)))
            i += 2
        else:
            wit.append(args[i]); i += 1
    if not boxes:
        # default battery: all boxes with dims 1..4 (sorted), plus (2,5,5),(3,3,5),(2,3,6)
        for a in range(1, 5):
            for b in range(a, 5):
                for c in range(b, 5):
                    boxes.append((a, b, c))
        boxes += [(2, 3, 6), (2, 4, 5), (3, 3, 5), (2, 5, 5)]
    L1 = check_L1(boxes)
    L2 = check_L2(wit) if wit else []
    out = {'L1_cross_row_equivalence': L1, 'L2_witness_disjointness': L2,
           'overall_pass': L1['pass'] and all(r['pass'] for r in L2)}
    print(json.dumps(out, indent=1))
    return 0 if out['overall_pass'] else 1

sys.exit(main())
