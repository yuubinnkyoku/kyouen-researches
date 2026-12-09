#!/usr/bin/env python3
# verify_kirc_witness_curve.py — K1928 kirc_witness_curve_audit.json の独立検証器。
# 検査: (1) coordsがindex変換 (index = x + a*y + a*b*z) と一致
#       (2) 各証人の全C(|S|,4)組が4共線でも4共円でもない（curve-safe）
# 幾何述語は整数厳密（boxlib.js/K1927のTS実装と独立のPython実装）。
# 使用法: python3 verify_kirc_witness_curve.py [kirc_witness_curve_audit.json]
# 状態: bash DB障害中の出版のため本セッションでは未実行（開示済み）。
import json
import sys
from itertools import combinations


def sub(p, q):
    return (p[0] - q[0], p[1] - q[1], p[2] - q[2])


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]


def cross(u, v):
    return (u[1] * v[2] - u[2] * v[1],
            u[2] * v[0] - u[0] * v[2],
            u[0] * v[1] - u[1] * v[0])


def zero(u):
    return u[0] == 0 and u[1] == 0 and u[2] == 0


def collinear4(p1, p2, p3, p4):
    u = sub(p2, p1)
    return zero(cross(u, sub(p3, p1))) and zero(cross(u, sub(p4, p1)))


def coplanar4(p1, p2, p3, p4):
    u, v, w = sub(p2, p1), sub(p3, p1), sub(p4, p1)
    return dot(cross(u, v), w) == 0


def concyclic4(p1, p2, p3, p4):
    if not coplanar4(p1, p2, p3, p4):
        return False
    P = [p1, p2, p3, p4]
    for i in range(4):
        if zero(cross(sub(P[(i + 1) % 4], P[i]), sub(P[(i + 2) % 4], P[i]))):
            return False
    u, v, t = sub(p2, p1), sub(p3, p1), sub(p4, p1)
    uu, vv, uv = dot(u, u), dot(v, v), dot(u, v)
    tt, tu, tv = dot(t, t), dot(t, u), dot(t, v)
    det = 4 * (uu * vv - uv * uv)
    aN = 2 * vv * (uu - uv)
    bN = 2 * uu * (vv - uv)
    return tt * det - 2 * (aN * tu + bN * tv) == 0


def idx2pt(i, a, b):
    x = i % a
    t = i // a
    y = t % b
    z = t // b
    return [x, y, z]


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "kirc_witness_curve_audit.json"
    with open(path) as f:
        data = json.load(f)
    nfail = 0
    for key, rec in sorted(data["witnesses"].items()):
        a, b, c = rec["box"]
        # (1) index変換の一致
        conv = [idx2pt(i, a, b) for i in rec["idx"]]
        if conv != [list(p) for p in rec["coords"]]:
            print("%s: FAIL index/coords mismatch" % key)
            nfail += 1
            continue
        S = [tuple(p) for p in rec["coords"]]
        if len(set(S)) != len(S) or not all(0 <= p[0] < a and 0 <= p[1] < b and 0 <= p[2] < c for p in S):
            print("%s: FAIL duplicate/out-of-box" % key)
            nfail += 1
            continue
        # (2) curve-safety
        lin = circ = 0
        for quad in combinations(S, 4):
            if collinear4(*quad):
                lin += 1
            elif concyclic4(*quad):
                circ += 1
        ok = (lin == 0 and circ == 0 and len(S) == rec["size"])
        if not ok:
            nfail += 1
        print("%s: box=%s size=%d lin=%d circ=%d -> %s" % (key, rec["box"], len(S), lin, circ, "PASS" if ok else "FAIL"))
    print("ALL PASS" if nfail == 0 else "%d FAILURES" % nfail)
    sys.exit(0 if nfail == 0 else 1)


if __name__ == "__main__":
    main()
