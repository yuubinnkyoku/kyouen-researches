#!/usr/bin/env python3
# verify_grundy_mask_py.py — 独立Python全マスクDPによるGrundy検証（JS実装と完全独立）。
# Fraction厳密述語で禁止組を列挙し、上位集合マーキングでsafe[]を構築、
# popcount降順にmex DP。g1（単独局面）・g(∅)・g_hist・max_gを再計算してJS結果と照合。
# 使用法: python3 verify_grundy_mask_py.py a b c [grundy_json]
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
    pts = [(x, y, z) for x in range(a) for y in range(b) for z in range(c)]
    n = len(pts)
    assert n <= 24, "mask DP limit"
    quads = [q for q in itertools.combinations(pts, 4) if forbidden(q)]
    N = 1 << n
    safe = bytearray([1]) * N
    safe = bytearray(N)
    for i in range(N):
        safe[i] = 1
    for q in quads:
        fm = 0
        for p in q:
            fm |= 1 << pts.index(p)
        free_bits = [i for i in range(n) if not (fm >> i) & 1]
        for sub_i in range(1 << (n - 4)):
            mask = fm
            k = sub_i
            j = 0
            while k:
                if k & 1:
                    mask |= 1 << free_bits[j]
                k >>= 1
                j += 1
            safe[mask] = 0
    n_safe = sum(safe)
    # popcount降順DP
    g = [0] * N
    g_hist = {}
    max_g = 0
    order = sorted(range(N), key=lambda m: bin(m).count("1"), reverse=True)
    for m in order:
        if not safe[m]:
            continue
        opts = set()
        for i in range(n):
            if not (m >> i) & 1:
                m2 = m | (1 << i)
                if safe[m2]:
                    opts.add(g[m2])
        mex = 0
        while mex in opts:
            mex += 1
        g[m] = mex
        g_hist[mex] = g_hist.get(mex, 0) + 1
        if mex > max_g:
            max_g = mex
    g1 = [g[(1 << i)] for i in range(n)]
    res = {
        "box": [a, b, c], "n": n, "quads": len(quads), "safe_sets": n_safe,
        "g_empty": g[0], "max_g": max_g, "g_hist": dict(sorted(g_hist.items())),
        "g_single": g1, "g_single_uniform": len(set(g1)) == 1,
    }
    print(json.dumps(res))
    if len(sys.argv) > 4:
        js = json.load(open(sys.argv[4]))
        match = (js["safe_sets"] == res["safe_sets"] and js["g_empty"] == res["g_empty"]
                 and {int(k): v for k, v in js["g_hist"].items()} == res["g_hist"]
                 and js["max_g"] == res["max_g"] and js["g_single"] == res["g_single"])
        print("JS-vs-PY MATCH:", match)
        sys.exit(0 if match else 1)

main()
