#!/usr/bin/env python3
# verify_witness_curve.py — K1927 constructive_results.json の独立検証器。
# 幾何述語はすべて整数厳密演算(浮動小数点不使用)。boxlib.js/TS移植と独立の
# Python実装。検査: (1) 各証人が箱内・相異なる点である (2) 安全性: 証人の全
# C(|S|,4) 組が禁止組でない (3) 極大性: 証人外の全箱点が証人の3点組と禁止組を
# なす (4) 各箱の禁止組総数が記録値(quads_exact)と一致(完全列挙)。
# 使用法: python3 verify_witness_curve.py [constructive_results.json]
# 出力: 各検査 PASS/FAIL + 総合判定 (ALL PASS で終了コード0)。
# 状態: bash実行環境のDB障害中に出版されたため本セッションでは未実行
#       (第三者/次回セッションでの実行を想定・開示済み)。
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
            return False  # 3点共線は円を定めない
    # 外接円上判定(整数): u=B-A, v=C-A, t=D-A
    #   det = 4(|u|^2|v|^2-(u·v)^2), aN = 2|v|^2(|u|^2-u·v), bN = 2|u|^2(|v|^2-u·v)
    #   D on circle <=> |t|^2*det - 2*(aN*(t·u) + bN*(t·v)) == 0
    u, v, t = sub(p2, p1), sub(p3, p1), sub(p4, p1)
    uu, vv, uv = dot(u, u), dot(v, v), dot(u, v)
    tt, tu, tv = dot(t, t), dot(t, u), dot(t, v)
    det = 4 * (uu * vv - uv * uv)
    aN = 2 * vv * (uu - uv)
    bN = 2 * uu * (vv - uv)
    return tt * det - 2 * (aN * tu + bN * tv) == 0


def forbidden(p1, p2, p3, p4):
    return collinear4(p1, p2, p3, p4) or concyclic4(p1, p2, p3, p4)


def points(a, b, c):
    return [(x, y, z) for x in range(a) for y in range(b) for z in range(c)]


def count_quads(P):
    n = len(P)
    cnt = 0
    for i, j, k, l in combinations(range(n), 4):
        if forbidden(P[i], P[j], P[k], P[l]):
            cnt += 1
    return cnt


def verify_witness(box, S, expect_size):
    a, b, c = box
    P = points(a, b, c)
    Pset = set(P)
    S = [tuple(p) for p in S]
    if len(S) != expect_size:
        return False, "size mismatch"
    if len(set(S)) != len(S):
        return False, "duplicate points"
    if not all(p in Pset for p in S):
        return False, "point outside box"
    Sset = set(S)
    # V1: 安全性(全C(|S|,4)組)
    for quad in combinations(S, 4):
        if forbidden(*quad):
            return False, "unsafe (forbidden quad inside S)"
    # V2: 極大性(全追加点が不安全)
    for p in P:
        if p in Sset:
            continue
        blocked = any(forbidden(p, *tri) for tri in combinations(S, 3))
        if not blocked:
            return False, "not maximal (unblocked point %s)" % (p,)
    return True, "safe+maximal"


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "constructive_results.json"
    with open(path) as f:
        data = json.load(f)
    nfail = 0
    # 1) 証人検査
    for key, rec in sorted(data["witnesses"].items()):
        ok, msg = verify_witness(rec["box"], rec["S"], rec["size"])
        status = "PASS" if ok else "FAIL"
        if not ok:
            nfail += 1
        print("%s: box=%s size=%d -> %s [%s]" % (key, rec["box"], rec["size"], status, msg))
    # 2) quads再計算(完全列挙)
    for key, expect in sorted(data["quads_exact"].items()):
        a, b, c = (int(v) for v in key.split(","))
        got = count_quads(points(a, b, c))
        status = "PASS" if got == expect else "FAIL"
        if got != expect:
            nfail += 1
        print("quads(%s): %d (expect %d) -> %s" % (key, got, expect, status))
    print("ALL PASS" if nfail == 0 else "%d FAILURES" % nfail)
    sys.exit(0 if nfail == 0 else 1)


if __name__ == "__main__":
    main()
