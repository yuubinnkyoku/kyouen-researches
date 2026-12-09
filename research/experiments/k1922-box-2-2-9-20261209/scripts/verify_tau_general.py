#!/usr/bin/env python3
# verify_tau_general.py — guard τ証人の独立検証（任意箱・任意τ）。Fraction厳密述語（JS実装と独立）。
# verify_tau4_py.py（(2,2,9)限定）の一般化。Addendum 5で(2,3,6)/(3,3,4)のτ証人に使用。
# 検査: V1 S安全・V2 S極大・V3 pブロック三つ組数bの再導出・V4 τの全組合せ厳密再計算・
#       V5 G=∩三つ組（二分法: |G|∈{0,1,3}かつτ=1⟺G≠∅の整合）。
# 使用法: python3 verify_tau_general.py a b c path/to/guard.json [tau_key ...]
#         （tau_key省略時はJSON内の全tau_witnessesを検証）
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

def main():
    a, b, c = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    guard = json.load(open(sys.argv[4]))
    keys = sys.argv[5:] or sorted(guard['tau_witnesses'].keys(), key=int)
    pts = [(x, y, z) for x in range(a) for y in range(b) for z in range(c)]
    allq = [q for q in itertools.combinations(pts, 4) if forbidden(q)]
    print(f"box=({a},{b},{c}) n={len(pts)} forbidden_quads={len(allq)}")
    assert len(allq) == guard['quads'], "quads count mismatch vs guard JSON"
    all_ok = True
    for key in keys:
        wit = guard['tau_witnesses'][key]
        S = [tuple(p) for p in wit['S']]
        p = tuple(wit['p'])
        Sset = set(S)
        assert p not in Sset
        bad = [q for q in allq if set(q) <= Sset]
        print(f"[tau={key}] V1 S safe:", "PASS" if not bad else f"FAIL {bad[:2]}")
        ext = [q for q in pts if q not in Sset and not any(set(f) <= (Sset | {q}) for f in allq)]
        print(f"[tau={key}] V2 S maximal:", "PASS" if not ext else f"FAIL {ext[:3]}")
        triples = []
        for f in allq:
            fs = set(f)
            if p in fs and (fs - {p}) <= Sset:
                triples.append(tuple(sorted(fs - {p})))
        v3 = len(triples) == wit['b']
        print(f"[tau={key}] V3 b={len(triples)} (JS said {wit['b']}):", "PASS" if v3 else "FAIL")
        stones = sorted({x for t in triples for x in t})
        tau = None
        for r in range(1, len(stones) + 1):
            if any(all(set(hs) & set(t) for t in triples) for hs in itertools.combinations(stones, r)):
                tau = r
                break
        v4 = tau == int(key)
        print(f"[tau={key}] V4 tau={tau} (JS said {key}):", "PASS" if v4 else "FAIL")
        G = set(triples[0])
        for t in triples:
            G &= set(t)
        v5 = len(G) in (0, 1, 3) and (tau == 1) == (len(G) > 0)
        print(f"[tau={key}] V5 |G|={len(G)} (dichotomy consistent):", "PASS" if v5 else "FAIL")
        ok = not bad and not ext and v3 and v4 and v5
        print(f"[tau={key}] WITNESS", "VERIFIED" if ok else "REJECTED")
        all_ok = all_ok and ok
    print("ALL TAU WITNESSES", "VERIFIED" if all_ok else "REJECTED")
    sys.exit(0 if all_ok else 1)

main()
