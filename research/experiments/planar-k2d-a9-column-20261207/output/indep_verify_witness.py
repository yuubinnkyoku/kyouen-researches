#!/usr/bin/env python3
# Independent second-host witness verifier (session 2026-12-07T10:37Z).
# Method: for every 4-subset of the witness, compute the circumcircle of the
# first three points with exact Fractions and test whether the 4th lies on it;
# also test 4-collinearity (a "line circle" is forbidden too).
# Written from scratch, independent of scripts/verify_witness.py.
# Usage: python3 indep_verify_witness.py <witness.json>   (fields: box [a,b,c], witness [ids])
import json, sys
from fractions import Fraction
from itertools import combinations

w = json.load(open(sys.argv[1]))
a, m, _c = w["box"]
pts = w["witness"]
P = [(p % a, p // a) for p in pts]  # (x, y) on integer grid

def collinear(p, q, r):
    return (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0]) == 0

def on_circle(p, q, r, s):
    # exact test: s on circumcircle of p,q,r (p,q,r non-collinear)
    # circle through p,q,r: x^2+y^2 + Dx + Ey + F = 0
    d1 = Fraction(q[0]-p[0]); e1 = Fraction(q[1]-p[1])
    d2 = Fraction(r[0]-p[0]); e2 = Fraction(r[1]-p[1])
    det = d1*e2 - d2*e1
    if det == 0:
        raise ValueError("degenerate")
    b1 = Fraction(p[0]*p[0]+p[1]*p[1]) - Fraction(q[0]*q[0]+q[1]*q[1])
    b2 = Fraction(p[0]*p[0]+p[1]*p[1]) - Fraction(r[0]*r[0]+r[1]*r[1])
    D = (b1*e2 - b2*e1) / det
    E = (d1*b2 - d2*b1) / det
    # F from point p: F = -p^2 - D*px - E*py
    F = -Fraction(p[0]*p[0]+p[1]*p[1]) - D*p[0] - E*p[1]
    return s[0]*s[0] + s[1]*s[1] + D*s[0] + E*s[1] + F == 0

viol = 0
tested = 0
for quad in combinations(range(len(P)), 4):
    i, j, k, l = quad
    tested += 1
    # any 3 collinear -> line check: are all 4 collinear?
    if collinear(P[i], P[j], P[k]):
        if collinear(P[i], P[j], P[l]):
            viol += 1
            print("LINE violation", [pts[x] for x in quad])
        continue
    if on_circle(P[i], P[j], P[k], P[l]):
        viol += 1
        print("CIRCLE violation", [pts[x] for x in quad])

print(json.dumps({"file": sys.argv[1], "box": w["box"], "size": len(pts),
                  "quads_tested": tested, "violations": viol, "safe": viol == 0}))
sys.exit(0 if viol == 0 else 1)
