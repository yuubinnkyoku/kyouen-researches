#!/usr/bin/env python3
# verify_tau4_py.py — (2,2,9)のτ=4証人をPython厳密述語で独立検証する。
# 検査: V1 S安全・V2 S極大・V3 pブロック（b=5三つ組の再導出）・
#       V4 τ=4の再計算（全組合せでmin hittingを厳密に）・V5 |G|=0・二分法整合。
import itertools, json, sys
from fractions import Fraction

def cross3(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def sub(a, b):
    return (a[0]-b[0], a[1]-b[1], a[2]-b[2])
def dot(a, b):
    return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def zero3(a):
    return a[0] == 0 and a[1] == 0 and a[2] == 0
def collinear4(p1, p2, p3, p4):
    u = sub(p2, p1)
    return zero3(cross3(u, sub(p3, p1))) and zero3(cross3(u, sub(p4, p1)))
def concyclic4(p1, p2, p3, p4):
    if dot(cross3(sub(p2, p1), sub(p3, p1)), sub(p4, p1)) != 0:
        return False
    pts = [p1, p2, p3, p4]
    for i in range(4):
        if zero3(cross3(sub(pts[(i+1) % 4], pts[i]), sub(pts[(i+2) % 4], pts[i]))):
            return False
    u, v, t = sub(p2, p1), sub(p3, p1), sub(p4, p1)
    uu, vv, uv = dot(u, u), dot(v, v), dot(u, v)
    det = Fraction(4*(uu*vv - uv*uv))
    a = Fraction(2*vv*(uu - uv)) / det
    b = Fraction(2*uu*(vv - uv)) / det
    o = tuple(p1[i] + a*u[i] + b*v[i] for i in range(3))
    def d2(q):
        s = sub(q, o)
        return s[0]*s[0] + s[1]*s[1] + s[2]*s[2]
    return d2(p4) == d2(p1)
def forbidden(q):
    return collinear4(*q) or concyclic4(*q)

a, b, c = 2, 2, 9
pts = [(x, y, z) for x in range(a) for y in range(b) for z in range(c)]
n = len(pts)
allq = [q for q in itertools.combinations(pts, 4) if forbidden(q)]
print(f"quads={len(allq)}")

wit = json.load(open('../output/guard_2_2_9.json'))['tau_witnesses']['4']
S = [tuple(p) for p in wit['S']]
p = tuple(wit['p'])
Sset = set(S)
assert p not in Sset
# V1 safety
bad = [q for q in allq if set(q) <= Sset]
print("V1 S safe:", "PASS" if not bad else f"FAIL {bad[:2]}")
# V2 maximality
ext = [q for q in pts if q not in Sset and not any(set(f) <= (Sset | {q}) for f in allq)]
print("V2 S maximal:", "PASS" if not ext else f"FAIL {ext[:3]}")
# V3 blocking triples of p (independent re-derivation)
triples = []
for f in allq:
    fs = set(f)
    if p in fs and (fs - {p}) <= Sset:
        triples.append(tuple(sorted(fs - {p})))
print(f"V3 b={len(triples)} (JS said {wit['b']}):", "PASS" if len(triples) == wit['b'] else "FAIL")
# V4 exact min hitting
stones = sorted({x for t in triples for x in t})
tau = None
for r in range(1, len(stones) + 1):
    found = [hs for hs in itertools.combinations(stones, r)
             if all(set(hs) & set(t) for t in triples)]
    if found:
        tau = r
        break
print(f"V4 tau={tau} (JS said 4):", "PASS" if tau == 4 else "FAIL")
# V5 G
G = set(triples[0])
for t in triples:
    G &= set(t)
print(f"V5 |G|={len(G)} (expect 0):", "PASS" if len(G) == 0 else "FAIL")
print("TAU4 WITNESS", "VERIFIED" if (not bad and not ext and tau == 4 and len(G) == 0) else "REJECTED")
