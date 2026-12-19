#!/usr/bin/env python3
# k4out.py — k=4 アウトオブサンプル検証: p in (2e4, 5e4] (判定式はセンサス後に独立生成)。
# T4a パラメータ化 assert + brute W/D + 予想 C4 判定式 + 全補助チェック。
# k3out.py と同じ構成 (決定的)。
import math, sys, json
from fractions import Fraction
from itertools import combinations

PMIN = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
PMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 50000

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

def WD(pts):
    rot = [(x - y, x + y) for (x, y) in pts]
    best = None; D = None
    for idx in combinations(range(len(pts)), 5):
        v = span([pts[i] for i in idx])
        if best is None or v < best: best = v
    for idx in combinations(range(len(rot)), 5):
        v = span([rot[i] for i in idx])
        if D is None or v < D: D = v
    return best, D

def criterion(A, B):
    A2 = A*A; B2 = B*B; A4 = A2*A2; B4 = B2*B2; A6 = A4*A2; B6 = B4*B2
    P = 9*A6 - 53*A4*B2 + 59*A2*B4 - 7*B6
    Q = 5*A4 - 22*A2*B2 + 5*B4
    R = A4 - 5*A2*B2 + 2*B4
    return (P > 0 and Q < 0) or (Q > 0 and R < 0)

def main():
    primes = [p for p in sieve(PMAX) if p % 4 == 1 and p > PMIN]
    n = 0; nfail = 0; bad = []; starv = 0; posbad = 0; w2bad = 0; mod8bad = 0
    fails = []
    for p in primes:
        A, B = gauss_rep(p)
        pts = sorted(gen_points([((A, B), (A, -B), 8)]))
        if len(pts) != 18:
            bad.append((p, "n=%d" % len(pts))); continue
        # T4a assert
        c = A*A - B*B; d = 2*A*B
        pred = {0: p**4,
                p**3 * d: p**3 * c,
                p**2 * 2*c*d: p**2 * abs(c*c - d*d),
                p * abs(d*(3*c*c - d*d)): p * abs(c*(c*c - 3*d*d)),
                abs(4*c*d*(c*c - d*d)): abs(c**4 - 6*c*c*d*d + d**4)}
        cols = {}
        for (x, y) in pts: cols.setdefault(x, []).append(y)
        got = sorted(set(abs(x) for x in cols))
        if sorted(pred) != got:
            bad.append((p, "cols")); continue
        for x in cols:
            if max(abs(y) for y in cols[x]) != pred[abs(x)]:
                bad.append((p, "height")); break
        else:
            W, D = WD(pts)
            if D < W:
                bad.append((p, "R0")); continue
            cf = criterion(A, B)
            bf = (D == W)
            if cf != bf:
                bad.append((p, "criterion cf=%s bf=%s t=%s" % (cf, bf, Fraction(A, B))))
            if bf:
                nfail += 1
                x3 = p * abs(d*(3*c*c - d*d)); x4 = abs(4*c*d*(c*c - d*d)); x2 = p**2 * 2*c*d
                Q = 5*A**4 - 22*A*A*B*B + 5*B**4
                R = A**4 - 5*A*A*B*B + 2*B**4
                expect = 2*max(x3, x4) if (Q > 0 and R < 0) else 2*x4
                if W != expect or D != W:
                    bad.append((p, "Wvalue W=%d expect=%d" % (W, expect)))
                if W % 8 != 0:
                    mod8bad += 1
                fails.append((A, B, p, W))
            # (star) and (P3) and w2 gap
            heights = set(pred.values())
            half = Fraction(W, 2)
            if any(h == half for h in heights):
                starv += 1
                bad.append((p, "star"))
            if sum(1 for h in heights if h < half) > 2:
                posbad += 1
                bad.append((p, "pos"))
            if W % 4 == 2 and D - W < 4:
                w2bad += 1
                bad.append((p, "w2gap"))
            n += 1
    print("out-of-sample units: %d (p in (%d, %d])" % (n, PMIN, PMAX))
    print("failures: %d" % nfail)
    print("first failures:", fails[:10])
    print("mismatches: %d" % len(bad), bad[:5])
    print("star: %d  pos>2: %d  w2gap<4: %d  failWmod8!=0: %d" % (starv, posbad, w2bad, mod8bad))
    print("K4OUT %s" % ("OK" if not bad and starv == 0 and posbad == 0 and w2bad == 0 and mod8bad == 0 else "FAIL"))

if __name__ == "__main__":
    main()
