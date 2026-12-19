#!/usr/bin/env python3
# k3out.py — k=3 予想のアウトオブサンプル検証 (p in (20000, 50000])
# 検証項目 (すべて整数/厳密計算):
#  (a) rung パラメータ化 (x1,H1,x2,H2,x3,H3,H0・各列 2 点・n=14・rung 4)
#  (b) failure ⟺ 2*max(x2,x3) <= min(H0+H1, x1+x3)  [整数判定]
#  (c) failure ⟺ t ∈ (alpha, beta)  [5次式の符号 + 9(t^2-1)^2 vs 12 の厳密比較]
#  (d) failure なら W = D = 2*max(x2,x3)・W ≡ 0 mod 8
#  (e) (★) 違反 0・pos <= 2・w2 gap >= 4
# 決定的。

import math, sys
from itertools import combinations
from fractions import Fraction

PLO = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
PHI = int(sys.argv[2]) if len(sys.argv) > 2 else 50000

def sieve(n):
    s = bytearray([1]) * (n + 1); s[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(range(i*i, n+1, i)))
    return [i for i in range(n + 1) if s[i]]

def gauss_rep(p):
    B = 1
    while 2 * B * B < p:
        a2 = p - B * B; a = math.isqrt(a2)
        if a * a == a2 and math.gcd(a, B) == 1: return (a, B)
        B += 1
    raise ValueError(p)

def cmul(z, w): return (z[0]*w[0] - z[1]*w[1], z[0]*w[1] + z[1]*w[0])
def cpow(z, n):
    r = (1, 0)
    for _ in range(n): r = cmul(r, z)
    return r

def gen_points_p3(p):
    A, B = gauss_rep(p)
    g = (A, B); h = (A, -B)
    pts = set()
    for j in range(7):
        a, b = cmul(cpow(g, j), cpow(h, 6 - j))
        for (x, y) in ((a, b), (-b, a), (-a, -b), (b, -a)):
            if x % 4 == 0: pts.add((x, y))
    return sorted(pts), (A, B)

def span(S):
    xs = [q[0] for q in S]; ys = [q[1] for q in S]
    return max(max(xs) - min(xs), max(ys) - min(ys))

def WD(pts):
    rot = [(x - y, x + y) for (x, y) in pts]
    W = min(span(c) for c in combinations(pts, 5))
    D = min(span(c) for c in combinations(rot, 5))
    return W, D

def main():
    primes = [p for p in sieve(PHI) if p % 4 == 1 and p > PLO]
    n_units = 0; n_fail = 0
    bad = {"param": 0, "crit": 0, "interval": 0, "WD2max": 0, "mod8": 0, "star": 0, "pos": 0, "w2gap": 0}
    for p in primes:
        pts, (A, B) = gen_points_p3(p)
        c = A*A - B*B; d = 2*A*B
        x1 = 2*A*B*p*p; H1 = c*p*p
        x2 = 4*A*B*c*p; H2 = abs(A**4 - 6*A*A*B*B + B**4)*p
        x3 = abs(d*(d*d - 3*c*c)); H3 = abs(c*(c*c - 3*d*d))
        H0 = p**3
        # (a) パラメータ化
        cols = {}
        for (x, y) in pts: cols.setdefault(x, []).append(y)
        got_ax = sorted(set(abs(x) for x in cols))
        ok_param = (len(pts) == 14 and got_ax == sorted({0, x1, x2, x3})
                    and all(len(cols[x]) == 2 for x in cols)
                    and all(max(abs(y) for y in cols[x]) == {0: H0, x1: H1, x2: H2, x3: H3}[abs(x)] for x in cols))
        if not ok_param: bad["param"] += 1
        W, D = WD(pts)
        two_max = 2*max(x2, x3)
        fail = (D == W)
        # (b) 整数判定
        crit = (two_max <= min(H0 + H1, x1 + x3))
        if crit != fail: bad["crit"] += 1
        # (c) 区間判定 (厳密)
        quint = A**5 + 6*A**4*B + 2*A**3*B**2 - 20*A**2*B**3 + A*B**4 + 6*B**5
        t2m1 = Fraction(A*A - B*B, B*B)  # t^2 - 1 > 0
        below_beta = 9*(t2m1)**2 < 12
        in_interval = (quint > 0) and below_beta
        if in_interval != fail: bad["interval"] += 1
        # (d) failure の値検証
        if fail:
            n_fail += 1
            if not (W == two_max and D == two_max): bad["WD2max"] += 1
            if W % 8 != 0: bad["mod8"] += 1
        # (e) (★)・(P3)・w2 gap
        half = Fraction(W, 2)
        hs = {H0, H1, H2, H3}
        if any(h == half for h in hs): bad["star"] += 1
        if sum(1 for h in hs if h < half) >= 3: bad["pos"] += 1
        if W % 4 == 2 and D - W <= 2: bad["w2gap"] += 1
        n_units += 1
    print("out-of-sample units: %d (p in (%d, %d]), failures: %d" % (n_units, PLO, PHI, n_fail))
    print("violations:", bad)
    ok = all(v == 0 for v in bad.values())
    print("K3OUT %s" % ("OK" if ok else "FAIL"))

if __name__ == "__main__":
    main()
