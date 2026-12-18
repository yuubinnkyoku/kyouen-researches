#!/usr/bin/env python3
"""s11 fast lane 2100z: independent Python re-implementation for cross-checking
the Node sweep (sweep.js). Written from the definitions only:

  B(m) = {(x,y) in Z^2 : x^2+y^2 = m^2, x = 0 mod 4}   (m odd -> y odd)
  W(B) = min over 5-subsets S of max(range_x(S), range_y(S))
  D(B) = min over 5-subsets S of max(range(x-y)(S), range(x+y)(S))
  rung at x=r: both (r,+h),(r,-h) in B; heights = {|y| : (x,y) in B}

Checks:
  X1: all classes m <= M (default 20000): W/D/gap/w2/rungs vs the Node calib dump.
  X2: brute C(n,5) third opinion for classes with n <= 18 (default range).
  X3: spot checks at larger m from a dump file (independent recomputation).
  X4: k=1 closed form (Theorem S6) recomputation for all six-point classes.
  X5: (star) test recomputation: W/2 in rung heights, for all w2 classes.
"""
import json
import sys
import math
from itertools import combinations


def isqrt(n):
    return math.isqrt(n)


def factor(m):
    f = {}
    d = 2
    while d * d <= m:
        while m % d == 0:
            f[d] = f.get(d, 0) + 1
            m //= d
        d += 1
    if m > 1:
        f[m] = f.get(m, 0) + 1
    return f


def gauss_pair(p):
    """p = a^2 + b^2 with a odd, b even (p prime 1 mod 4)."""
    for a in range(isqrt(p), 0, -1):
        b2 = p - a * a
        b = isqrt(b2)
        if b * b == b2:
            if a % 2 == 1:
                return (a, b)
            else:
                return (b, a)
    raise ValueError(p)


def cmul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def coset_B(m):
    """All reps of m^2 via Gaussian factorization, deduped by (|Re|,|Im|)."""
    f = factor(m)
    ureal = 1
    zs = [(1, 0)]
    for p, e in f.items():
        if p % 4 == 3:
            ureal *= p ** e
        elif p % 4 == 1:
            a, b = gauss_pair(p)
            powPi = [(1, 0)]
            for _ in range(2 * e):
                powPi.append(cmul(powPi[-1], (a, b)))
            powPib = [(1, 0)]
            for _ in range(2 * e):
                powPib.append(cmul(powPib[-1], (a, -b)))
            nz = []
            for z in zs:
                for s in range(2 * e + 1):
                    nz.append(cmul(cmul(z, powPi[s]), powPib[2 * e - s]))
            zs = nz
    seen = set()
    reps = []
    for z in zs:
        key = (abs(z[0] * ureal), abs(z[1] * ureal))
        if key not in seen:
            seen.add(key)
            reps.append(key)
    pts = []
    for (X, Y) in reps:
        if X % 2 == 0:
            xr, h = X, Y
        else:
            xr, h = Y, X
        if xr == 0:
            pts.append((0, h))
            pts.append((0, -h))
        else:
            pts.extend([(xr, h), (xr, -h), (-xr, h), (-xr, -h)])
    return sorted(pts), reps


def brute_WD(pts):
    """Brute force C(n,5) - third opinion."""
    bestW = bestD = None
    for S in combinations(pts, 5):
        xs = [p[0] for p in S]
        ys = [p[1] for p in S]
        W = max(xs) - min(xs)
        W2 = max(ys) - min(ys)
        sp = max(W, W2)
        us = [p[0] - p[1] for p in S]
        vs = [p[0] + p[1] for p in S]
        D = max(us) - min(us)
        D2 = max(vs) - min(vs)
        sp2 = max(D, D2)
        if bestW is None or sp < bestW:
            bestW = sp
        if bestD is None or sp2 < bestD:
            bestD = sp2
    return bestW, bestD


def feasible(pts, s, k=5):
    n = len(pts)
    for i in range(n):
        x0 = pts[i][0]
        ys = [p[1] for p in pts if x0 <= p[0] <= x0 + s]
        if len(ys) >= k:
            ys.sort()
            lo = 0
            for hi in range(len(ys)):
                while ys[hi] - ys[lo] > s:
                    lo += 1
                if hi - lo + 1 >= k:
                    return True
    return False


def min_span(pts, k=5):
    cand = set()
    n = len(pts)
    for i in range(n):
        for j in range(i + 1, n):
            cand.add(abs(pts[i][0] - pts[j][0]))
            cand.add(abs(pts[i][1] - pts[j][1]))
    cand = sorted(cand)
    lo, hi = 0, len(cand) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if feasible(pts, cand[mid], k):
            hi = mid
        else:
            lo = mid + 1
    return cand[lo]


def WD(pts):
    W = min_span(pts)
    rot = sorted((x - y, x + y) for (x, y) in pts)
    D = min_span(rot)
    return W, D


def rungs_of(pts):
    rg = {}
    for (x, y) in pts:
        h = abs(y)
        if x in rg:
            assert rg[x] == h
        else:
            rg[x] = h
    return rg


def main():
    mode = sys.argv[1]
    if mode == 'X1':
        calib = sys.argv[2]
        M = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3] != 'X' else 20000
        bruteN = int(sys.argv[4]) if len(sys.argv) > 4 else 14
        node = {}
        for line in open(calib):
            r = json.loads(line)
            node[r['m']] = r
        mism = 0
        checked = 0
        brute_ok = 0
        starv = 0
        k1mm = 0
        k1c = 0
        for m in range(5, M + 1, 2):
            pts, reps = coset_B(m)
            if len(pts) < 5:
                if m in node:
                    print('EXTRA-IN-NODE', m)
                    mism += 1
                continue
            W, D = WD(pts)
            w2 = (W % 4 == 2)
            rg = rungs_of(pts)
            rungs_sorted = sorted(rg.items(), key=lambda t: (-t[0], -t[1]))
            if m not in node:
                print('MISSING-IN-NODE', m)
                mism += 1
                continue
            r = node[m]
            ok = (r['W'] == W and r['D'] == D and r['w2'] == w2 and r['n'] == len(pts))
            node_rungs = sorted([tuple(x) for x in r['rungs']], key=lambda t: -t[0])
            my_rungs = sorted([(x, h) for (x, h) in rg.items() if x >= 0], key=lambda t: -t[0])
            ok = ok and node_rungs == my_rungs
            if not ok:
                print('MISMATCH', m, 'node', r['W'], r['D'], 'py', W, D)
                mism += 1
            checked += 1
            # X2 brute third opinion for small classes
            if len(pts) <= bruteN:
                bW, bD = brute_WD(pts)
                if bW != W or bD != D:
                    print('BRUTE-MISMATCH', m, (W, D), (bW, bD))
                    mism += 1
                brute_ok += 1
            # X4: k=1 closed form
            if len(pts) == 6:
                k1c += 1
                f = factor(m)
                p1 = [p for p in f if p % 4 == 1]
                assert len(p1) == 1 and f[p1[0]] == 1
                p = p1[0]
                u = m // p
                a, b = gauss_pair(p)
                A, Bq = max(a, b), min(a, b)
                Wp = u * max(2 * A * A, 4 * A * Bq)
                Dp = u * (4 * A * Bq + 2 * A * A - 2 * Bq * Bq)
                if W != Wp or D != Dp:
                    print('K1-MISMATCH', m, (W, D), (Wp, Dp))
                    k1mm += 1
            # X5: star test
            if w2:
                half = W // 2
                if half in set(rg.values()):
                    starv += 1
                    print('STAR-VIOLATION', m, W)
        print(json.dumps({'checked': checked, 'mismatches': mism, 'brute_ok': brute_ok,
                          'k1': k1c, 'k1_mismatch': k1mm, 'star_violations': starv}))
    elif mode == 'X3':
        dump = sys.argv[2]
        mism = 0
        checked = 0
        for line in open(dump):
            r = json.loads(line)
            m = r['m']
            pts, reps = coset_B(m)
            assert len(pts) == r['n'], (m, len(pts), r['n'])
            W, D = WD(pts)
            rg = rungs_of(pts)
            ok = (W == r['W'] and D == r['D'] and (W % 4 == 2) == r['w2'])
            my_rungs = sorted([(x, h) for (x, h) in rg.items() if x >= 0], key=lambda t: -t[0])
            node_rungs = sorted([tuple(x) for x in r['rungs']], key=lambda t: -t[0])
            ok = ok and my_rungs == node_rungs
            if not ok:
                print('MISMATCH', m, 'node', r['W'], r['D'], 'py', W, D)
                mism += 1
            checked += 1
            if len(pts) <= 24:
                bW, bD = brute_WD(pts)
                if bW != W or bD != D:
                    print('BRUTE-MISMATCH', m)
                    mism += 1
        print(json.dumps({'spot_checked': checked, 'mismatches': mism}))
    else:
        print('unknown mode')


if __name__ == '__main__':
    main()
