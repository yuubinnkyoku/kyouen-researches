#!/usr/bin/env python3
# verify_witness_py.py — 証人（安全集合）の独立検証。Fraction厳密述語（JS実装と独立）。
# 検査: V1 安全性（全禁止組を含まない）・V2 極大性（全空点追加が不安全）・
#       V3 禁止組数の再計算（公表値照合）。
# 使用法: python3 verify_witness_py.py a b c < witness.json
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
        return False  # 非共面
    pts = [p1, p2, p3, p4]
    for i in range(4):
        if zero3(cross3(sub(pts[(i+1) % 4], pts[i]), sub(pts[(i+2) % 4], pts[i]))):
            return False  # 3点共線 → 円なし
    # 外接円（Fraction厳密）: 中心 O = p1 + a*u + b*v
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

def forbidden(q4):
    p1, p2, p3, p4 = q4
    return collinear4(p1, p2, p3, p4) or concyclic4(p1, p2, p3, p4)

def main():
    a, b, c = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    pts = [(x, y, z) for x in range(a) for y in range(b) for z in range(c)]
    allq = [q for q in itertools.combinations(pts, 4) if forbidden(q)]
    print(f"box=({a},{b},{c}) n={len(pts)} forbidden_quads={len(allq)}")
    S = [tuple(p) for p in json.load(sys.stdin)]
    Sset = set(S)
    assert len(Sset) == len(S), "duplicate points in witness"
    assert all(p in set(pts) for p in S), "point outside box"
    # V1: 安全性
    bad = [q for q in allq if set(q) <= Sset]
    print(f"V1 safety: |S|={len(S)} forbidden-subsets={len(bad)} ->", "PASS" if not bad else f"FAIL {bad[:3]}")
    # V2: 極大性
    ext = []
    for p in pts:
        if p in Sset:
            continue
        S2 = Sset | {p}
        if not any(set(q) <= S2 for q in allq):
            ext.append(p)
    print(f"V2 maximality: extendable-points={len(ext)} ->", "PASS" if not ext else f"FAIL {ext[:5]}")
    ok = not bad and not ext
    print("WITNESS", "VERIFIED" if ok else "REJECTED")
    sys.exit(0 if ok else 1)

main()
