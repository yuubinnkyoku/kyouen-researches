#!/usr/bin/env python3
"""Third-party xcheck of the cap(9,9) >= 18 witness (K2232, 0235z kit).

0434z long-term lane. No code shared with any published implementation
(ablib.js / verify_witness.py / verify_f64.js / hunt18.js all unread).

Axes (all exact, all implemented from scratch here):
  X1  idx <-> [x,y] consistency, distinctness, bounds, colProfile
  X2  Bareiss fraction-free integer determinant det[[x^2+y^2, x, y, 1]]
      (different algorithm from the published Laplace-expansion pin)
  X3  exact rational arithmetic: unique circle through 3 points
      (Fraction Cramer), or line if the triple is collinear; test 4th point
  X4  Ptolemy integer characterization: 4 points cocircular-or-collinear
      iff some diagonal pairing gives Ptolemy equality, checked as
      (pq - rs - tu)^2 == 4*rs*tu  with integer squared distances
  X5  grounding: on the full 5x5 board, X2/X3/X4 agree on ALL C(25,4) quads
      (positive controls included: forbidden quads must exist and be flagged)
  X6  negative controls: planted cocircular quad and planted collinear quad
      are flagged by every axis
"""
import itertools, json, sys
from fractions import Fraction

WITNESS = [[7,0],[3,0],[6,6],[0,6],[5,8],[7,3],[8,4],[5,3],[1,0],[1,2],[0,2],[7,1],[2,7],[6,8],[0,7],[4,5],[8,8],[2,3]]
WITNESS_IDX = [63,27,60,6,53,66,76,48,9,11,2,64,25,62,7,41,80,21]
A, B = 9, 9

def bareiss_det(mat):
    """Fraction-free Bareiss elimination. mat: list of int rows, n x n."""
    n = len(mat)
    m = [row[:] for row in mat]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if m[k][k] == 0:
            for i in range(k + 1, n):
                if m[i][k] != 0:
                    m[k], m[i] = m[i], m[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                m[i][j] = (m[i][j] * m[k][k] - m[i][k] * m[k][j]) // prev
            m[i][k] = 0
        prev = m[k][k]
    return sign * m[n - 1][n - 1]

def axis2_forbidden(p1, p2, p3, p4):
    rows = [[x*x + y*y, x, y, 1] for (x, y) in (p1, p2, p3, p4)]
    return bareiss_det(rows) == 0

def cross3(p1, p2, p3):
    return (p2[0]-p1[0])*(p3[1]-p1[1]) - (p2[1]-p1[1])*(p3[0]-p1[0])

def axis3_forbidden(p1, p2, p3, p4):
    # common generalized circle (circle or line) test via exact rationals
    if cross3(p1, p2, p3) != 0:
        # unique circle x^2+y^2+Dx+Ey+F=0 through p1,p2,p3; Cramer with Fractions
        x1, y1 = p1; x2, y2 = p2; x3, y3 = p3
        # equations: D*x + E*y + F = -(x^2+y^2)
        M = [[Fraction(x1), Fraction(y1), Fraction(1)],
             [Fraction(x2), Fraction(y2), Fraction(1)],
             [Fraction(x3), Fraction(y3), Fraction(1)]]
        v = [Fraction(-(x*x + y*y)) for (x, y) in (p1, p2, p3)]
        det = (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])
             - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
             + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
        Dx = (v[0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])
            - M[0][1]*(v[1]*M[2][2]-M[1][2]*v[2])
            + M[0][2]*(v[1]*M[2][1]-M[1][1]*v[2]))
        Dy = (M[0][0]*(v[1]*M[2][2]-M[1][2]*v[2])
            - v[0]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
            + M[0][2]*(M[1][0]*v[2]-v[1]*M[2][0]))
        Dz = (M[0][0]*(M[1][1]*v[2]-v[1]*M[2][1])
            - M[0][1]*(M[1][0]*v[2]-v[1]*M[2][0])
            + v[0]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
        D, E, F = Dx/det, Dy/det, Dz/det
        x4, y4 = p4
        return (Fraction(x4*x4 + y4*y4) + D*x4 + E*y4 + F) == 0
    else:
        # p1,p2,p3 collinear -> common generalized circle exists iff p4 on the line
        return cross3(p1, p2, p4) == 0

def d2(p, q):
    return (p[0]-q[0])**2 + (p[1]-q[1])**2

def axis4_forbidden(p1, p2, p3, p4):
    pts = [p1, p2, p3, p4]
    # 3 diagonal pairings; Ptolemy equality for some pairing iff cocircular or collinear
    for (i, j, k, l) in [(0,1,2,3), (0,1,3,2), (0,2,1,3)]:
        # diagonals (i,k) and (j,l); sides (i,j),(k,l),(i,l),(j,k)
        pq = d2(pts[i], pts[k]) * d2(pts[j], pts[l])
        rs = d2(pts[i], pts[j]) * d2(pts[k], pts[l])
        tu = d2(pts[i], pts[l]) * d2(pts[j], pts[k])
        lhs = pq - rs - tu
        if lhs * lhs == 4 * rs * tu:
            return True
    return False

def main():
    ok = True
    # X1: consistency
    pts = [tuple(p) for p in WITNESS]
    v1a = len(set(pts)) == 18 and all(0 <= x < A and 0 <= y < B for (x, y) in pts)
    idx_from_pts = [x * 9 + y for (x, y) in pts]
    v1b = idx_from_pts == WITNESS_IDX
    from collections import Counter
    colprof = Counter(x for (x, y) in pts)
    v1c = dict(colprof) == {0:3, 1:2, 2:2, 3:1, 4:1, 5:2, 6:2, 7:3, 8:2}
    print(f"X1 idx/coords/distinct/bounds: {'PASS' if v1a else 'FAIL'}; idx==x*9+y: {'PASS' if v1b else 'FAIL'}; colProfile: {'PASS' if v1c else 'FAIL'}")
    ok &= v1a and v1b and v1c

    # X2/X3/X4 on all C(18,4)=3060 quads
    quads = list(itertools.combinations(range(18), 4))
    assert len(quads) == 3060
    f2 = [q for q in quads if axis2_forbidden(*(pts[i] for i in q))]
    f3 = [q for q in quads if axis3_forbidden(*(pts[i] for i in q))]
    f4 = [q for q in quads if axis4_forbidden(*(pts[i] for i in q))]
    v2 = len(f2) == 0; v3 = len(f3) == 0; v4 = len(f4) == 0
    print(f"X2 Bareiss det over 3060 quads: forbidden={len(f2)} -> {'PASS' if v2 else 'FAIL'}")
    print(f"X3 rational circle/line over 3060 quads: forbidden={len(f3)} -> {'PASS' if v3 else 'FAIL'}")
    print(f"X4 Ptolemy integer over 3060 quads: forbidden={len(f4)} -> {'PASS' if v4 else 'FAIL'}")
    ok &= v2 and v3 and v4

    # X5: grounding on full 5x5 board, all C(25,4)=12650 quads, three axes agree
    board = [(x, y) for x in range(5) for y in range(5)]
    gq = list(itertools.combinations(range(25), 4))
    agree = True; nfor = 0
    for q in gq:
        p = [board[i] for i in q]
        a2 = axis2_forbidden(*p); a3 = axis3_forbidden(*p); a4 = axis4_forbidden(*p)
        if not (a2 == a3 == a4):
            agree = False
            print(f"  DISAGREEMENT at {q}: {a2}/{a3}/{a4}")
        if a2: nfor += 1
    print(f"X5 grounding 5x5 board ({len(gq)} quads): 3-axis agreement={'PASS' if agree else 'FAIL'}, forbidden quads found={nfor} (positive control {'present' if nfor > 0 else 'ABSENT'})")
    ok &= agree and nfor > 0

    # X6: negative controls (planted forbidden quads flagged by all axes)
    coc = [(0,0),(0,2),(2,0),(2,2)]      # square: cocircular
    col = [(0,0),(1,1),(2,2),(3,3)]      # collinear
    nc = all(axis2_forbidden(*c) and axis3_forbidden(*c) and axis4_forbidden(*c) for c in [coc, col])
    print(f"X6 negative controls (cocircular square + collinear line flagged by all 3 axes): {'PASS' if nc else 'FAIL'}")
    ok &= nc

    print()
    print("OVERALL:", "XCHECK-0434Z OK" if ok else "FAIL")
    sys.exit(0 if ok else 1)

main()
