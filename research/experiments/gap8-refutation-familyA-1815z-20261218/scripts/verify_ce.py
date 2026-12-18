#!/usr/bin/env python3
"""Cross-language independent verification of the gap-8 counterexamples.

Independent re-implementation (Python 3, native big ints) of every load-bearing
computation behind the counterexample claim. Shares no code with the JS pipeline.

Usage: verify_ce.py
"""
import json, math, sys
from itertools import product

# ---------------- rung generation: Gaussian divisor enumeration (big int) ----
def factorize(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

def sum_sq(p):
    for a in range(1, math.isqrt(p) + 1):
        b2 = p - a * a
        b = math.isqrt(b2)
        if b * b == b2:
            return a, b
    raise ValueError(p)

def gmul(z1, z2):
    return (z1[0] * z2[0] - z1[1] * z2[1], z1[0] * z2[1] + z1[1] * z2[0])

def gpow(z, e):
    r, b = (1, 0), z
    while e:
        if e & 1:
            r = gmul(r, b)
        b = gmul(b, b)
        e >>= 1
    return r

def rungs_gaussian(m):
    """Type-c coset rungs: x = 0 mod 4, h odd, x^2+h^2 = m^2, x >= 0. Big int."""
    f = factorize(m)
    D = 1
    p1 = []
    for p, e in f.items():
        if p % 4 == 3:
            D *= p ** e
        elif p % 4 == 1:
            p1.append((p, e))
    parts = []
    for p, e in p1:
        a, b = sum_sq(p)
        pi, pic = (a, b), (a, -b)
        parts.append([gmul(gpow(pi, al), gpow(pic, 2 * e - al)) for al in range(2 * e + 1)])
    reps = [(1, 0)]
    for ch in parts:
        reps = [gmul(c, h) for c in reps for h in ch]
    rungs = {}
    for x, y in reps:
        ax, ay = abs(x), abs(y)
        if ax % 4 == 0 and ay % 2 == 1:
            xs, ys = ax * D, ay * D
            if xs in rungs and rungs[xs] != ys:
                raise AssertionError('rung mismatch')
            rungs[xs] = ys
        if ay % 4 == 0 and ax % 2 == 1:
            xs, ys = ay * D, ax * D
            if xs in rungs and rungs[xs] != ys:
                raise AssertionError('rung mismatch')
            rungs[xs] = ys
    # keep only x <= m (all should be)
    out = {}
    for x, h in rungs.items():
        assert x * x + h * h == m * m, (x, h)
        assert x % 4 == 0 and h % 2 == 1
        out[x] = h
    return out

def rungs_direct_scan(m):
    """Independent rung generation: scan x = 0,4,...,m with math.isqrt (exact)."""
    rungs = {}
    x = 0
    while x <= m:
        h2 = m * m - x * x
        h = math.isqrt(h2)
        if h * h == h2 and h % 2 == 1:
            rungs[x] = h
        x += 4
    return rungs

def points_of(rungs):
    pts = []
    for x, h in rungs.items():
        if x == 0:
            pts.append((0, h)); pts.append((0, -h))
        else:
            pts.extend([(x, h), (x, -h), (-x, h), (-x, -h)])
    return pts

# ---------------- pruned exhaustive 5-subset threshold check ----------------
def exists5_both_spreads_below(pts, T0):
    """Is there a 5-subset with BOTH x-spread and y-spread < T0 ?
    Enumerate by x-sorted order with pruning (exhaustive for this question)."""
    n = len(pts)
    P = sorted(pts)
    cnt = 0
    for i in range(n - 4):
        for j in range(i + 1, n - 3):
            if P[j][0] - P[i][0] >= T0: break
            for k in range(j + 1, n - 2):
                if P[k][0] - P[i][0] >= T0: break
                for l in range(k + 1, n - 1):
                    if P[l][0] - P[i][0] >= T0: break
                    for q in range(l + 1, n):
                        if P[q][0] - P[i][0] >= T0: break
                        cnt += 1
                        ys = [P[i][1], P[j][1], P[k][1], P[l][1], P[q][1]]
                        if max(ys) - min(ys) < T0:
                            return True, cnt
    return False, cnt

def span_of(cfg):
    xs = [p[0] for p in cfg]; ys = [p[1] for p in cfg]
    return max(max(xs) - min(xs), max(ys) - min(ys))

def span_rot_of(cfg):
    us = [p[0] - p[1] for p in cfg]; vs = [p[0] + p[1] for p in cfg]
    return max(max(us) - min(us), max(vs) - min(vs))

# ---------------- the three counterexamples ----------------
CES = [
    # m, k, w  (family A: c = 2+2kw, H = w-4k, b = w+4k, s_x = c-4)
    (7125677, 35, 101785),
    (114432865, 19, 3010349),
    (14074311985, 19, 370248451),
]

def main():
    results = []
    for m, k, w in CES:
        rec = {'m': m, 'k': k, 'w': w}
        # 1) rungs two ways
        rg = rungs_gaussian(m)
        rec['rungs_gaussian'] = len(rg)
        rec['all_on_circle'] = True
        if m <= 200000000:  # direct scan feasible (m=7125677, 114432865)
            rd = rungs_direct_scan(m)
            rec['rungs_direct_scan'] = len(rd)
            rec['rungs_identical'] = (rd == rg)
        else:
            rec['rungs_direct_scan'] = 'skipped (m > 2e8, infeasible)'
            rec['rungs_identical'] = 'n/a (gaussian asserted on-circle + parity)'
        # 2) threat config
        c = 2 + 2 * k * w
        H = w - 4 * k
        b = w + 4 * k
        sx = c - 4
        assert c % 4 == 0 and sx % 4 == 0 and H % 2 == 1 and b % 2 == 1
        assert c * c + H * H == m * m, 'c,H not on circle'
        assert sx * sx + b * b == m * m, 'sx,b not on circle'
        # the beyond rung p: the unique B-rung with x > c
        beyond = sorted([x for x in rg if x > c])
        rec['n_beyond'] = len(beyond)
        assert len(beyond) == 1
        p = beyond[0]; hp = rg[p]
        assert p * p + hp * hp == m * m
        cfg = [(c, H), (c, -H), (p, hp), (p, -hp), (sx, -b)]
        rec['threat_cfg'] = cfg
        sc = span_of(cfg); sr = span_rot_of(cfg)
        rec['threat_span'] = sc
        rec['threat_span_rot'] = sr
        rec['span_eq_2w'] = (sc == 2 * w)
        rec['span_rot_eq_2w_plus_4'] = (sr == 2 * w + 4)
        # 3) exhaustive threshold checks (independent of any W/D search code)
        pts = points_of(rg)
        rec['n_points'] = len(pts)
        T0W = 2 * w
        fW, cntW = exists5_both_spreads_below(pts, T0W)
        rec['exists_span_below_2w'] = fW
        rec['subsets_scanned_W'] = cntW
        # D: no config with span_rot < W+4 = 2w+4 (rotated coords)
        rpts = [(x - y, x + y) for x, y in pts]
        T0D = 2 * w + 4
        fD, cntD = exists5_both_spreads_below(rpts, T0D)
        rec['exists_spanrot_below_2w_plus_4'] = fD
        rec['subsets_scanned_D'] = cntD
        # conclusion
        rec['W_eq_2w'] = (not fW) and (sc == 2 * w)
        rec['D_eq_2w_plus_4'] = (not fD) and (sr == 2 * w + 4)
        rec['gap'] = 4 if (rec['W_eq_2w'] and rec['D_eq_2w_plus_4']) else None
        rec['W_mod_4'] = (2 * w) % 4
        rec['COUNTEREXAMPLE'] = bool(rec['W_eq_2w'] and rec['D_eq_2w_plus_4'] and (2 * w) % 4 == 2)
        results.append(rec)
        print(json.dumps(rec))
    ok = all(r['COUNTEREXAMPLE'] for r in results)
    print('ALL THREE COUNTEREXAMPLES CONFIRMED (Python independent):', ok)
    with open(__file__.rsplit('/',1)[0] + '/../outputs/counterexample-verification-python.json', 'w') as f:
        json.dump({'results': results, 'all_confirmed': ok}, f, indent=1)

if __name__ == '__main__':
    main()
