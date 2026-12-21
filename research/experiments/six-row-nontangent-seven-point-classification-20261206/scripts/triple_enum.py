#!/usr/bin/env python3
"""Assumption-free independent verification for the 6xm 7-point circle census.

Method: enumerate ALL circles through >= 3 grid points of the 6xm board,
with NO parameterization assumptions, using exact integer arithmetic
(4D generalized cross product of the lifted point vectors).

A circle is the set of (x,y) with A(x^2+y^2)+Bx+Cy+D=0, (A,B,C,D) integers,
A != 0, normalized (gcd=1, A>0).  Point on circle iff dot == 0.

Tangent to horizontal border row y=k (k=0 or 5):
  center cy = -C/(2A), r^2 = (B^2+C^2-4AD)/(4A^2)
  tangent iff cy^2 == r^2  iff  (2kA+C)^2 == B^2 + C^2 - 4AD.
"""
import sys, json
from math import gcd
from itertools import combinations

def norm4(A, B, C, D):
    g = gcd(gcd(abs(A), abs(B)), gcd(abs(C), abs(D)))
    if g == 0:
        return None
    A, B, C, D = A // g, B // g, C // g, D // g
    if A < 0 or (A == 0 and B < 0) or (A == 0 and B == 0 and C < 0):
        A, B, C, D = -A, -B, -C, -D
    return (A, B, C, D)

def cross4(p, q, r):
    """Generalized cross product of three 4-vectors -> 4-vector orthogonal to all."""
    m = [p, q, r]
    def det3(rows):
        return (rows[0][0]*(rows[1][1]*rows[2][2]-rows[1][2]*rows[2][1])
              - rows[0][1]*(rows[1][0]*rows[2][2]-rows[1][2]*rows[2][0])
              + rows[0][2]*(rows[1][0]*rows[2][1]-rows[1][1]*rows[2][0]))
    def minor(cols):
        a = [[m[i][c] for c in cols] for i in range(3)]
        return det3(a)
    return [minor([1, 2, 3]), -minor([0, 2, 3]), minor([0, 1, 3]), -minor([0, 1, 2])]

def count7(m):
    pts = [(x, y) for y in range(6) for x in range(m)]
    lifted = [(x*x + y*y, x, y, 1) for (x, y) in pts]
    seen = set()
    results = {}
    for i, j, k in combinations(range(len(pts)), 3):
        p, q, r = lifted[i], lifted[j], lifted[k]
        v = cross4(p, q, r)
        if v[0] == 0:
            continue  # collinear -> line, not circle
        key = norm4(*v)
        if key in seen:
            continue
        seen.add(key)
        A, B, C, D = key
        cnt = 0
        for L in lifted:
            if L[0]*A + L[1]*B + L[2]*C + L[3]*D == 0:
                cnt += 1
        if cnt == 7:
            # tangent iff some horizontal grid line y=k (k=0..5) is tangent:
            # (2kA+C)^2 == B^2 + C^2 - 4AD   (matches census: occupied row with t=0)
            cat = 'N'
            for k in range(6):
                if (2*k*A + C)**2 == B*B + C*C - 4*A*D:
                    cat = 'T'
                    break
            results[key] = cat
    tang = sum(1 for c in results.values() if c == 'T')
    nontang = sum(1 for c in results.values() if c == 'N')
    return tang, nontang, len(seen)

if __name__ == '__main__':
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    out = {}
    for m in range(lo, hi + 1):
        t, nt, tot = count7(m)
        out[m] = {'tangent': t, 'nontangent': nt, 'circles': tot}
        print(f'm={m} tangent={t} nontangent={nt} circles={tot}', flush=True)
    with open(sys.argv[3], 'w') as f:
        json.dump(out, f)
