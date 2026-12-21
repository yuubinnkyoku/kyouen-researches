#!/usr/bin/env python3
# verify_witness.py — catalog-free independent safety verification of a box witness.
# Usage: python3 verify_witness.py <witness.json>   (fields: box [a,b,c], witness [ids])
# Tests every C(w,4) quad with exact Fraction 3D geometry (explicit circumcenter).
# Shares no code with the JS implementation.
import json, sys, itertools
from fractions import Fraction

def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def dot(a, b): return sum(x*y for x, y in zip(a, b))
def sub(a, b): return tuple(x-y for x, y in zip(a, b))
def norm2(a): return dot(a, a)
def collinear4(p1, p2, p3, p4):
    u, v, w = sub(p2, p1), sub(p3, p1), sub(p4, p1)
    return cross(u, v) == (0,0,0) and cross(u, w) == (0,0,0) and cross(v, w) == (0,0,0)
def coplanar4(p1, p2, p3, p4):
    u, v, w = sub(p2, p1), sub(p3, p1), sub(p4, p1)
    return dot(u, cross(v, w)) == 0
def circumcenter3(p1, p2, p3):
    u = sub(p2, p1); v = sub(p3, p1); n = cross(u, v)
    A = [list(u), list(v), list(n)]
    b = [dot(p1,u)+Fraction(norm2(u),2), dot(p1,v)+Fraction(norm2(v),2), Fraction(dot(p1,n))]
    def det3f(M):
        return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])
              - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
              + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
    D = det3f(A)
    if D == 0: raise ValueError('degenerate')
    c = []
    for j in range(3):
        M = [row[:] for row in A]
        for i in range(3): M[i][j] = b[i]
        c.append(det3f(M)/D)
    return tuple(c)
def forbidden_quad(p1, p2, p3, p4):
    if collinear4(p1, p2, p3, p4): return True
    if not coplanar4(p1, p2, p3, p4): return False
    P = [p1, p2, p3, p4]
    for (i, j, k, l) in [(0,1,2,3),(0,1,3,2),(0,2,3,1),(1,2,3,0)]:
        a, bq, cq, d = P[i], P[j], P[k], P[l]
        if cross(sub(bq,a), sub(cq,a)) != (0,0,0):
            try: cc = circumcenter3(a, bq, cq)
            except ValueError: continue
            r2 = norm2(sub(cc, a))
            return norm2(sub(cc, d)) == r2
    return False

j = json.load(open(sys.argv[1]))
a, b, c = j["box"]; W = j["witness"]
pts = [(x, y, z) for z in range(c) for y in range(b) for x in range(a)]
assert len(W) == len(set(W)) and all(0 <= i < len(pts) for i in W), 'bad ids'
P = [pts[i] for i in W]
nviol = sum(1 for comb in itertools.combinations(range(len(P)), 4)
            if forbidden_quad(*[P[i] for i in comb]))
print(json.dumps({'file': sys.argv[1], 'box': j["box"], 'size': len(W),
                  'quads_tested': len(list(itertools.combinations(range(len(P)), 4))),
                  'violations': nviol, 'safe': nviol == 0}, indent=1))
