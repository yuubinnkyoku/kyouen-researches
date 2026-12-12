#!/usr/bin/env python3
# det_verify.py - independent witness verification via 4x4 determinant det[[x^2+y^2, x, y, 1]] = 0
# (concyclic OR collinear 4-point sets both give determinant 0; standard rank test)
# usage: python3 det_verify.py <json> [<json> ...]   -- files are colprof5/colprof5k2 output JSONs
import json, sys
from fractions import Fraction

def det4(m):
    # 4x4 determinant with Fraction entries, cofactor expansion
    def det3(a):
        return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
              - a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
              + a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))
    total = Fraction(0)
    for j in range(4):
        if m[0][j] == 0: continue
        sub = [[m[r][c] for c in range(4) if c != j] for r in range(1,4)]
        total += ((-1)**j) * m[0][j] * det3(sub)
    return total

def check(a, b, pts):
    n = len(pts)
    bad = 0
    for i in range(n):
        for j in range(i+1, n):
            for k in range(j+1, n):
                for l in range(k+1, n):
                    m = []
                    for (x, y) in (pts[i], pts[j], pts[k], pts[l]):
                        m.append([Fraction(x*x+y*y), Fraction(x), Fraction(y), Fraction(1)])
                    if det4(m) == 0: bad += 1
    return bad

for path in sys.argv[1:]:
    r = json.load(open(path))
    a, b = r["a"], r["b"]
    pts = [(i // b, i % b) for i in r["witness"]]
    # board + duplicate checks
    ok_board = all(0 <= x < a and 0 <= y < b for (x, y) in pts)
    ok_dup = len(set(pts)) == len(pts)
    bad = check(a, b, pts)
    quads = len(pts)*(len(pts)-1)*(len(pts)-2)*(len(pts)-3)//24
    print(f'({a},{b}) T={r["T"]}: npts={len(pts)} board={ok_board} dup_free={ok_dup} quads={quads} detBad={bad} -> {"VALID" if (ok_board and ok_dup and bad==0) else "INVALID"}')
