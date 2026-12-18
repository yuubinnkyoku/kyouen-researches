#!/usr/bin/env python3
"""
fam20_independent.py — Independent Python verification of the size-20 family
criterion (m = p^2, p = 1 mod 4 prime): failure ⟺ p ≥ 4a ⟺ b^2 >= 15 a^2.

Independent of the JS pipeline and of the exact certifier:
  * (a,b) recomputed from p by direct Gaussian search (u^2 = p - v^2);
  * the 20 points rebuilt from scratch (units x orbits, integer coords);
  * W(X) and D(X) computed BY DEFINITION (min over all C(20,5) subsets of
    max range in original / rotated coords) — the failure predicate is the
    definition W == D (ncut5 = ndiagMin + 1), no witness-window machinery;
  * compared against (i) the published 211-prime table (fail flags, W, D),
    (ii) the criterion b^2 >= 15 a^2, (iii) the W-formula
    min(2B, max(T,B), T+S);
  * chord-value screen: on a dense t-grid, mu(t) = min(2B, max(T,B), T+S)
    coincides with a chord value 2A/2T/2S/2B only near t in {2, phi} or for
    t >= sqrt(15) (float check, support for the hand proof);
  * B-chord witness window count at all published failure primes: the five
    points (±B,S), (0,m), (±A,T) lie in the closed L1 window |x| + |y-S| <= B
    (exact integer arithmetic; hand-proved for t >= sqrt(15)).
"""
import json, math, time, random
from itertools import combinations

def isqrt(n):
    r = math.isqrt(n)
    return r if r * r == n else None

def gauss(p):
    for v in range(1, math.isqrt(p) + 1):
        u2 = p - v * v
        u = isqrt(u2)
        if u is not None and u > v > 0:
            return (u, v)
    raise ValueError(p)

def points20(p):
    u, v = gauss(p)
    a = min(abs(u * u - v * v), 2 * u * v)
    b = max(abs(u * u - v * v), 2 * u * v)
    m = p * p
    A, T = p * a, p * b
    B, S = 2 * a * b, b * b - a * a
    bases = [(m, 0), (A, T), (T, A), (B, S), (S, B)]
    pts = []
    for (x, y) in bases:
        for k in range(4):
            if k == 0: pts.append((x, y))
            elif k == 1: pts.append((-y, x))
            elif k == 2: pts.append((-x, -y))
            else: pts.append((y, -x))
    return pts, (a, b, m, A, T, B, S)

def brute_WD(pts):
    """W, D by definition: min over 5-subsets of max(range) in (x,y) / (x-y,x+y)."""
    uv = [(x - y, x + y) for (x, y) in pts]
    W = None; D = None
    for sub in combinations(range(20), 5):
        i0, i1, i2, i3, i4 = sub
        xs = [pts[i][0] for i in sub]; ys = [pts[i][1] for i in sub]
        rx = max(xs) - min(xs); ry = max(ys) - min(ys)
        w = rx if rx > ry else ry
        if W is None or w < W: W = w
        us = [uv[i][0] for i in sub]; vs = [uv[i][1] for i in sub]
        ru = max(us) - min(us); rv = max(vs) - min(vs)
        d = ru if ru > rv else rv
        if D is None or d < D: D = d
    return W, D

def mu_formula(a, b, m, A, T, B, S):
    return min(2 * B, max(T, B), T + S)

def main():
    t0 = time.time()
    pub = json.load(open('fam20-pmax3000.json'))
    print('published primes:', len(pub))

    # ---- Part 1: full brute force on all 211 published primes ----
    mism_pub_fail = mism_crit = mism_W = mism_D = mism_mu = 0
    fails = []
    boundary = []
    for rec in pub:
        p = rec['p']
        pts, (a, b, m, A, T, B, S) = points20(p)
        W, D = brute_WD(pts)
        fail = (W == D)
        crit = (b * b >= 15 * a * a)
        mu = mu_formula(a, b, m, A, T, B, S)
        if fail != rec['fail']: mism_pub_fail += 1
        if fail != crit:
            mism_crit += 1
            print('CRIT MISMATCH p=%d fail=%s crit=%s (a,b)=%s' % (p, fail, crit, (a, b)))
        if W != rec['W']: mism_W += 1
        if D != rec['D']: mism_D += 1
        if W != mu:
            mism_mu += 1
            print('MU MISMATCH p=%d W=%d mu=%d' % (p, W, mu))
        if fail: fails.append(p)

    print('Part1 211 primes: pubFail mism=%d crit mism=%d W mism=%d D mism=%d mu mism=%d' %
          (mism_pub_fail, mism_crit, mism_W, mism_D, mism_mu))
    print('  failures: %d (published %d)' % (len(fails), sum(1 for r in pub if r['fail'])))

    # ---- Part 2: extension sample (p <= 1e6): brute force vs criterion ----
    ext = json.load(open('fam20-extend-1000000.json'))
    failset = set(ext['failList'])
    random.seed(20261218)
    sample = random.sample(sorted(failset), 120)
    def primes4k1(n):
        sieve = [True] * (n + 1)
        sieve[0] = sieve[1] = False
        for i in range(2, math.isqrt(n) + 1):
            if sieve[i]:
                for j in range(i * i, n + 1, i): sieve[j] = False
        return [p for p in range(5, n + 1) if sieve[p] and p % 4 == 1]
    allp = primes4k1(1000000)
    nonfail_sample = random.sample([p for p in allp if p not in failset], 120)
    mism2 = 0
    for p in sample + nonfail_sample:
        pts, (a, b, m, A, T, B, S) = points20(p)
        W, D = brute_WD(pts)
        fail = (W == D)
        crit = (b * b >= 15 * a * a)
        if fail != crit:
            mism2 += 1
            print('EXT CRIT MISMATCH p=%d' % p)
    print('Part2 extension sample (120 fail + 120 nonfail): mism=%d' % mism2)

    # ---- Part 3: B-chord witness window at all published failure primes ----
    winbad = 0
    for rec in pub:
        if not rec['fail']: continue
        p = rec['p']
        pts, (a, b, m, A, T, B, S) = points20(p)
        # chord pair (+-B, S); window |x| + |y - S| <= B; need >= 5 points of X
        cnt = 0
        for (x, y) in pts:
            if abs(x) + abs(y - S) <= B: cnt += 1
        if cnt < 5:
            winbad += 1
            print('WINDOW SHORT p=%d cnt=%d' % (p, cnt))
    print('Part3 B-chord window at %d failures: short=%d' %
          (sum(1 for r in pub if r['fail']), winbad))

    # ---- Part 4: chord-value screen on t-grid (float, support only) ----
    SQ3, P12, SQ15 = math.sqrt(3), 1 + math.sqrt(2), math.sqrt(15)
    PHI = (1 + math.sqrt(5)) / 2
    hits = {'A': [], 'S': [], 'T': [], 'B': []}
    n = 400000
    for i in range(n):
        t = 1 + (60 - 1) * (i / (n - 1))
        s = math.sqrt(1 + t * t)
        B, T, S, A = 2 * t, t * s, t * t - 1, s
        mu = min(2 * B, max(T, B), T + S)
        for tag, c in (('A', 2 * A), ('S', 2 * S), ('T', 2 * T), ('B', 2 * B)):
            if abs(mu - c) < 1e-9 * max(1.0, c):
                hits[tag].append(t)
    def ranges(ts):
        if not ts: return 'none'
        return '[%.4f, %.4f]' % (min(ts), max(ts))
    print('Part4 chord-value coincidence ranges (float screen):')
    for tag in 'ASTB':
        ts = hits[tag]
        # cluster
        if not ts: print('  2%s: no t' % tag); continue
        cl = [[ts[0], ts[0]]]
        for t in ts[1:]:
            if t - cl[-1][1] < 1e-3: cl[-1][1] = t
            else: cl.append([t, t])
        print('  2%s: %s' % (tag, ', '.join('[%.4f, %.4f]' % (c[0], c[1]) for c in cl)))
    print('elapsed %.1fs' % (time.time() - t0))



if __name__ == '__main__':
    main()
