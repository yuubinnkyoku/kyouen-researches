#!/usr/bin/env python3
# k5check.py — 系 Tka（k 一般の構造）の機械検証: m = p^k u のとき
#   |B(m)| = 4k+2, rung はちょうど k+1 本（rung 0 は 2 点・他は各 4 点）、
#   rung 値・高さは類代表 z_j = p^j (c-di)^(k-j) (j = 0..k) の
#   (|Im|, |Re|) で与えられる（c = A^2-B^2, d = 2AB）。
# T3a (k=3, K2645)・T4a (k=4, K2649) の Z[i] 論法は一般 k で同じに
# 像くことの直接確認（k = 2, 3, 4, 5・p ≤ 1000・u ∈ {1, 3}）。
# 構造検証のみ（W/D/failure の解析は含まない・C5 は未着手）。

import math, sys

def sieve_primes(n):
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

def main():
    primes = [p for p in sieve_primes(1000) if p % 4 == 1]
    print("primes 1 mod 4, p <= 1000:", len(primes))
    bad = 0
    for k in (2, 3, 4, 5):
        for p in primes:
            for u in (1, 3):
                A, B = gauss_rep(p)
                g = (A, B); h = (A, -B)
                pts = gen_points([(g, h, 2 * k)])
                # u-scaling: multiply both coordinates by u
                pts = {(x * u, y * u) for (x, y) in pts}
                n = len(pts)
                if n != 4 * k + 2:
                    print("COUNT BAD", k, p, u, n); bad += 1; continue
                cols = {}
                for (x, y) in pts:
                    cols.setdefault(abs(x), []).append(y)
                rungs = sorted(cols)
                if len(rungs) != k + 1:
                    print("RUNGS BAD", k, p, u, len(rungs)); bad += 1; continue
                counts = sorted(len(cols[r]) for r in rungs)
                # rung 0: 2 points (0, ±H0); other rungs: 4 points (±x, ±H)
                if counts[0] != 2 or any(c != 4 for c in counts[1:]):
                    print("PTCOUNT BAD", k, p, u, counts); bad += 1; continue
                # rung/height values must equal (|Im z_j|, |Re z_j|) * u
                c = A * A - B * B; d = 2 * A * B
                zvals = set()
                for j in range(k + 1):
                    z = cmul(cpow((p, 0), j), cpow((c, -d), k - j))
                    zvals.add((abs(z[1]) * u, abs(z[0]) * u))
                got = set()
                for r in rungs:
                    got.add((r, max(abs(y) for y in cols[r])))
                if got != zvals:
                    print("ZVALS BAD", k, p, u); print(" got:", sorted(got)); print(" exp:", sorted(zvals)); bad += 1
        print("k=%d: all %d primes x u in {1,3} checked, bad=%d" % (k, len(primes), bad))
    print("K5CHECK " + ("OK" if bad == 0 else "FAILED (%d)" % bad))

if __name__ == "__main__":
    main()
