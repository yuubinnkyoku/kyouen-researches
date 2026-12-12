#!/usr/bin/env python3
# saturation_check.py - compat=0 (saturation) check for witnesses:
# for each witness, try adding 1 point in every empty cell; count cells compatible
# with all existing points (no 4-subset concyclic/collinear, via 4x4 determinant).
# A witness with 0 compatible cells is saturated (compat=0, K2162 terminology).
# usage: python3 saturation_check.py <colprof5_output.json> [<json> ...]
import json, sys
from itertools import combinations
from fractions import Fraction

def det4(m):
    def det3(a):
        return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
              - a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
              + a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))
    t = Fraction(0)
    for j in range(4):
        if m[0][j] == 0: continue
        sub = [[m[r][c] for c in range(4) if c != j] for r in range(1,4)]
        t += ((-1)**j) * m[0][j] * det3(sub)
    return t

def compatible(pts, p):
    # is point p compatible with all points (no bad quad among pts+[p])?
    n = len(pts)
    for i in range(n):
        for j in range(i+1, n):
            for k in range(j+1, n):
                m = [[Fraction(x*x+y*y), Fraction(x), Fraction(y), Fraction(1)]
                     for (x, y) in (pts[i], pts[j], pts[k], p)]
                if det4(m) == 0:
                    return False
    return True

for path in sys.argv[1:]:
    d = json.load(open(path))
    a, b = d["a"], d["b"]
    if not d.get("witness"):
        print(f"({a},{b})@{d['T']}: no witness (UNSAT), skipped")
        continue
    pts = [(i % b, i // b) for i in d["witness"]]
    assert len(pts) == d["T"], "witness length mismatch"
    cells = [(x, y) for x in range(b) for y in range(a) if (x, y) not in pts]
    ok = [c for c in cells if compatible(pts, c)]
    verdict = "SATURATED (compat=0)" if not ok else f"extendable: {len(ok)}"
    print(f"({a},{b})@{d['T']}: npts={len(pts)} empty={len(cells)} compat={len(ok)} -> {verdict}")
