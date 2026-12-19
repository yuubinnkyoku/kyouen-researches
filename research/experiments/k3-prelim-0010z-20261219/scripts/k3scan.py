#!/usr/bin/env python3
# k3scan.py — k=3 (m = p^3 * u) 予備走査 + 2素数族 (m = p*q*u) 予備走査
# 2026-12-19 高速レーン 0010z セッション。
#
# 対象: type c コセット B(m) = {(x,y) in Z^2 : x^2+y^2 = m^2, x = 0 mod 4} (m 奇)。
# W = 5 点部分集合の min span (span = max(x-range, y-range)),
# D = 回転座標 (x-y, x+y) での同一値, gap = D - W >= 0 (R0), failure ⟺ gap = 0。
#
# P3 族 (m = p^3, u=1): ガウス整数 (A+iB)^j (A-iB)^{6-j} (j=0..6) x 単位
#   で点を生成し、x ≡ 0 mod 4 でフィルタ。予測 (手導出):
#   rung 4 本: x = 0 (高さ H0 = p^3), x1 = 2ABp^2 (H1 = (A^2-B^2)p^2),
#   x2 = 4AB(A^2-B^2)p (H2 = |A^4-6A^2B^2+B^4|p),
#   x3 = |2AB(10A^2B^2-3A^4-3B^4)| (H3 = |(A^2-B^4...)|... 正確には
#   H3 = |(A^2-B^2)(A^4-14A^2B^2+B^4)|)。各 ±x 列は 2 点、n = 14。
#   これを機械検証 (assert) する。
# PQ 族 (m = p*q, p<q distinct 1 mod 4 素数): 同様、n = 18 予測。
#
# 記録: n, rung 構造, W, D, gap, w2 (W ≡ 2 mod 4), failure, (★) 違反
#   (W/2 = rung 高さ), (P3) pos = #{高さ < W/2} (≤ 2 か?), nm = min|W/2 - 高さ|,
#   failure の W mod 8 / mod 16, W 勝者部分集合の列パターン。
# 決定的 (順序固定・set は sorted で正規化)。

import math, sys, json
from itertools import combinations
from fractions import Fraction

P3MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
PQMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 200

def sieve(n):
    s = bytearray([1]) * (n + 1); s[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(range(i*i, n+1, i)))
    return [i for i in range(n + 1) if s[i]]

def gauss_rep(p):
    B = 1
    while 2 * B * B < p:
        a2 = p - B * B; a = math.isqrt(a2)
        if a * a == a2 and math.gcd(a, B) == 1:
            return (a, B)
        B += 1
    raise ValueError("no rep for %d" % p)

def cmul(z, w): return (z[0]*w[0] - z[1]*w[1], z[0]*w[1] + z[1]*w[0])
def cpow(z, n):
    r = (1, 0)
    for _ in range(n): r = cmul(r, z)
    return r

def gen_points(factors):
    # factors: list of (g, h, k) -> points of prod g^j h^(k-j), j=0..k, over all factors, x units
    # returns set of (x, y) with x % 4 == 0 (before u scaling)
    term = [(1, 0)]
    for (g, h, k) in factors:
        nt = []
        for (a, b) in term:
            for j in range(k + 1):
                nt.append(cmul((a, b), cmul(cpow(g, j), cpow(h, k - j))))
        term = nt
    pts = set()
    for (a, b) in term:
        for (x, y) in ((a, b), (-b, a), (-a, -b), (b, -a)):
            if x % 4 == 0:
                pts.add((x, y))
    return pts

def span(S):
    xs = [q[0] for q in S]; ys = [q[1] for q in S]
    return max(max(xs) - min(xs), max(ys) - min(ys))

def WD_and_winner(pts):
    rot = [(x - y, x + y) for (x, y) in pts]
    best = None; bw = None
    for idx in combinations(range(len(pts)), 5):
        S = [pts[i] for i in idx]
        v = span(S)
        if best is None or v < best: best, bw = v, idx
    D = None
    for idx in combinations(range(len(rot)), 5):
        S = [rot[i] for i in idx]
        v = span(S)
        if D is None or v < D: D = v
    return best, D, bw

def columns_of(pts):
    cols = {}
    for (x, y) in pts: cols.setdefault(x, []).append(y)
    return cols

def analyze(pts, u, tag, meta, recs, agg):
    n = len(pts)
    W, D, bw = WD_and_winner(pts)
    assert D >= W, ("R0 violated", tag, W, D)
    gap = D - W
    cols = columns_of(pts)
    colkeys = sorted(cols)
    heights = {x: max(abs(y) for y in cols[x]) for x in colkeys}
    # rung = distinct |x| (0 は 1 本)
    ax = sorted(set(abs(x) for x in colkeys))
    half = Fraction(W, 2)
    hs = sorted(set(heights.values()))
    pos = sum(1 for h in hs if h < half)
    starviol = any(h == half for h in hs)
    nm = min(abs(half - h) for h in hs)
    w2 = (W % 4 == 2)
    rec = dict(tag=tag, u=u, n=n, rungs=len(ax), W=W, D=D, gap=gap, w2=w2,
               failure=(gap == 0), pos=pos, starviol=starviol, nm=nm.numerator if nm.denominator == 1 else float(nm),
               Wmod8=W % 8, Wmod16=W % 16, meta=meta,
               cols=[[x, heights[x], len(cols[x])] for x in colkeys],
               winner=[sorted(pts[i][0] for i in bw)])
    recs.append(rec)
    agg["n"][n] = agg["n"].get(n, 0) + 1
    agg["rungs"][len(ax)] = agg["rungs"].get(len(ax), 0) + 1
    agg["pos"][pos] = agg["pos"].get(pos, 0) + 1
    if w2: agg["w2"][1] = agg["w2"].get(1, 0) + 1
    if gap == 0:
        agg["fail"][1] = agg["fail"].get(1, 0) + 1
        agg["failWmod8"][W % 8] = agg["failWmod8"].get(W % 8, 0) + 1
    if starviol: agg["starviol"][1] = agg["starviol"].get(1, 0) + 1
    return rec

def main():
    out = {}
    print("=== k=3 prelim scan: P3 family (m = p^3, u=1) ===")
    primes = [p for p in sieve(P3MAX) if p % 4 == 1]
    recs = []
    agg = {"n": {}, "rungs": {}, "pos": {}, "w2": {}, "fail": {}, "failWmod8": {}, "starviol": {}}
    param_fail = []
    for p in primes:
        A, B = gauss_rep(p)
        pts0 = gen_points([( (A, B), (A, -B), 6 )])
        pts = sorted((x, y) for (x, y) in pts0)
        # 予測パラメータ化の検証 (u=1)
        c = A*A - B*B; d = 2*A*B
        pred = {0: p**3,
                2*A*B*p*p: c*p*p,
                4*A*B*c*p: abs(A**4 - 6*A*A*B*B + B**4)*p,
                abs(d*(d*d - 3*c*c)): abs(c*(c*c - 3*d*d))}
        cols = columns_of(pts)
        got_ax = sorted(set(abs(x) for x in cols))
        if sorted(pred) != got_ax:
            param_fail.append((p, A, B, sorted(pred), got_ax)); continue
        for x in cols:
            h = max(abs(y) for y in cols[x])
            if h != pred[abs(x)]:
                param_fail.append((p, A, B, "height", abs(x), h, pred[abs(x)])); break
        rec = analyze(pts, 1, "P3:%d" % p, dict(p=p, A=A, B=B, t=float(Fraction(A, B))), recs, agg)
        if len(param_fail) > 5: break
    print("P3 units scanned: %d (param mismatches: %d)" % (len(recs), len(param_fail)))
    if param_fail: print("PARAM FAIL SAMPLE:", param_fail[:3])
    print("n hist:", dict(sorted(agg["n"].items())))
    print("rungs hist:", dict(sorted(agg["rungs"].items())))
    print("pos hist:", dict(sorted(agg["pos"].items())))
    print("w2:", agg["w2"].get(1, 0), " failures:", agg["fail"].get(1, 0), " starviol:", agg["starviol"].get(1, 0))
    print("fail W mod 8 hist:", dict(sorted(agg["failWmod8"].items())))
    fails = [r for r in recs if r["failure"]]
    print("first failures:", [(r["meta"]["A"], r["meta"]["B"], r["meta"]["p"], r["W"]) for r in fails[:10]])
    starv = [r for r in recs if r["starviol"]]
    print("star violations:", [(r["meta"]["p"], r["W"]) for r in starv[:10]])
    pos3 = [r for r in recs if r["pos"] >= 3]
    print("pos>=3 count:", len(pos3), "sample:", [(r["meta"]["p"], r["meta"]["t"], r["W"], r["pos"]) for r in pos3[:10]])
    # w2 gap 分布 (修正予想 w2 => gap >= 4)
    w2g = [r["gap"] for r in recs if r["w2"]]
    if w2g: print("w2 gap min:", min(w2g), " gap<=2 w2:", sum(1 for g in w2g if g <= 2))
    # u=3 ホモジェニティ確認 (3 例)
    for p in primes[:3]:
        A, B = gauss_rep(p)
        pts3 = sorted((3*x, 3*y) for (x, y) in gen_points([( (A, B), (A, -B), 6 )]))
        base = [r for r in recs if r["tag"] == "P3:%d" % p]
        if not base: continue
        W3, D3, _ = WD_and_winner(pts3)
        print("u=3 check p=%d: n=%d W=%d (3W=%d) D=%d (3D=%d) ok=%s" % (p, len(pts3), W3, 3*base[0]["W"], D3, 3*base[0]["D"], W3 == 3*base[0]["W"] and D3 == 3*base[0]["D"]))
    out["P3"] = dict(units=len(recs), agg={k: v for k, v in agg.items()}, paramFail=len(param_fail))

    print()
    print("=== PQ family (m = p*q, p<q distinct, u=1) ===")
    pr2 = [p for p in sieve(PQMAX) if p % 4 == 1]
    recs2 = []
    agg2 = {"n": {}, "rungs": {}, "pos": {}, "w2": {}, "fail": {}, "failWmod8": {}, "starviol": {}}
    cnt = 0
    for i in range(len(pr2)):
        for j in range(i + 1, len(pr2)):
            p, q = pr2[i], pr2[j]
            A1, B1 = gauss_rep(p); A2, B2 = gauss_rep(q)
            pts = sorted(gen_points([((A1, B1), (A1, -B1), 2), ((A2, B2), (A2, -B2), 2)]))
            analyze(pts, 1, "PQ:%d*%d" % (p, q), dict(p=p, q=q), recs2, agg2)
            cnt += 1
    print("PQ units scanned: %d" % cnt)
    print("n hist:", dict(sorted(agg2["n"].items())))
    print("rungs hist:", dict(sorted(agg2["rungs"].items())))
    print("pos hist:", dict(sorted(agg2["pos"].items())))
    print("w2:", agg2["w2"].get(1, 0), " failures:", agg2["fail"].get(1, 0), " starviol:", agg2["starviol"].get(1, 0))
    print("fail W mod 8 hist:", dict(sorted(agg2["failWmod8"].items())))
    starv2 = [r for r in recs2 if r["starviol"]]
    print("star violations:", [(r["tag"], r["W"]) for r in starv2[:10]])
    pos3q = [r for r in recs2 if r["pos"] >= 3]
    print("pos>=3 count:", len(pos3q), "sample:", [(r["tag"], r["W"], r["pos"]) for r in pos3q[:10]])
    out["PQ"] = dict(units=cnt, agg={k: v for k, v in agg2.items()})

    with open("k3prelim.json", "w") as f:
        json.dump(dict(P3recs=recs, PQrecs=recs2, summary=out), f, default=str)
    print("K3SCAN OK")

if __name__ == "__main__":
    main()
