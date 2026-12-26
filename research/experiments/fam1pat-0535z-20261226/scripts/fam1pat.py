#!/usr/bin/env python3
# famscan.py - independent fam1 scan: M=(t^2+9)(b^2+9) INERT-FREE, k=3 class shapes.
# Third independent path (JS family scan + JS census + Python indep by 0541z; this is a fresh Python reimplementation).
# New focus: G-type (I-pure / R-pure / mixed) vs Dx=3 realization.
import sys, json
from math import isqrt

BOUND = int(sys.argv[1]) if len(sys.argv) > 1 else 10**8

# --- primes up to sqrt(BOUND) for trial division ---
LIM = isqrt(BOUND) + 2
_sv = bytearray([1]) * (LIM + 1)
primes = []
for i in range(2, LIM + 1):
    if _sv[i]:
        primes.append(i)
        for j in range(i * i, LIM + 1, i):
            _sv[j] = 0

def factor(n):
    f = {}
    for p in primes:
        if p * p > n: break
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

# --- Cornacchia / Tonelli-Shanks: Gaussian prime pi with a^2+b^2=p, a,b>0 ---
def sqrtm1(p):
    # find s with s^2 = -1 mod p (p = 1 mod 4)
    if p % 4 != 1: return None
    # find quadratic non-residue z
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1: z += 1
    # Tonelli-Shanks for x^2 = -1  (p-1 = 2^k q)
    q, k = p - 1, 0
    while q % 2 == 0: q //= 2; k += 1
    # x = z^q, compute sqrt of (p-1) = -1
    m, c, t, r = k, pow(z, q, p), pow(p - 1, q, p), pow(1, q, p)
    while t != 1:
        i = 0; t2 = t
        while t2 != 1: t2 = t2 * t2 % p; i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c = i, b * b % p
        t, r = t * c % p, r * b % p
    return r

_gpcache = {}
def gprime(p):
    if p in _gpcache: return _gpcache[p]
    s = sqrtm1(p)
    a, b = p, s
    while b * b > p:
        a, b = b, a % b
    res = (b, int(isqrt(p - b * b)))
    _gpcache[p] = res
    return res

# --- class points (direct enumeration, mirrors k63class.js classPointsRaw) ---
def class_points(fact, w0x, q0=6):
    kx = ((q0 - w0x) % q0 + q0) % q0
    items = []  # (pi, e)
    for p, e in fact.items():
        a, b = gprime(p)
        items.append(((a, b), e))
    t = len(items)
    pts = set()
    f = [0] * t
    while True:
        w = (1, 0)
        for i in range(t):
            pa, pb = items[i][0]
            for _ in range(f[i]): w = (w[0] * pa - w[1] * pb, w[0] * pb + w[1] * pa)
            for _ in range(items[i][1] - f[i]): w = (w[0] * pa + w[1] * pb, -w[0] * pb + w[1] * pa)
        for base in (w, (w[0], -w[1])):
            z = base
            for _ in range(4):
                A, S = z
                if S > 0 and S % q0 == 0 and A % q0 == kx:
                    pts.add((A, S))
                z = (-z[1], z[0])
        i = t - 1
        while i >= 0 and f[i] == items[i][1]: i -= 1
        if i < 0: break
        f[i] += 1
        for j in range(i + 1, t): f[j] = 0
    out = sorted([((A + w0x) // q0, S // q0, A, S) for (A, S) in pts])
    return out

def analyze(pts):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    X = max(xs) - min(xs)
    ysort = sorted(ys, reverse=True)
    T = ysort[0] + ysort[1]
    bb = [x + y for x, y in zip(xs, ys)]
    aa = [x - y for x, y in zip(xs, ys)]
    pi = 0
    for i in range(1, 3):
        if bb[i] > bb[pi]: pi = i
    qi = 0
    for i in range(1, 3):
        if aa[i] < aa[qi]: qi = i
    return dict(X=X, T=T, Dx=X - (xs[pi] - xs[qi]), Dy=T - (ys[pi] + ys[qi]),
                z=aa[pi] - bb[qi], pi=pi, qi=qi)

def gtype(G):
    f = factor(G)
    rs = set(p % 12 for p in f)
    if rs == {5}: return 'I'
    if rs == {1}: return 'R'
    return 'M'

# --- control ---
def control():
    for M, want in [(12325, dict(X=27, T=28, Dx=3, Dy=0, z=-4))]:
        f = factor(M)
        for w0x in (1, 5):
            pts = class_points(f, w0x)
            assert len(pts) == 3, (M, w0x, pts)
            an = analyze(pts)
            ok = all(an[k] == v for k, v in want.items())
            print('control', M, 'w0x', w0x, 'k', len(pts), an, 'OK' if ok else 'FAIL')
            assert ok

control()


# ============================================================
# fam1pat additions (0535z fastlane): Gaussian gcd + verification
# K63-NO4TH / FAM1-I4R1 / FAM1-I1I5 検証器
# ============================================================

def ggcd(a, b, c, d):
    """Gaussian integer gcd of a+bi and c+di (Euclid with rounding)."""
    while (c, d) != (0, 0):
        den = c * c + d * d
        q1 = round((a * c + b * d) / den)
        q2 = round((b * c - a * d) / den)
        a, b, c, d = c, d, a - (q1 * c - q2 * d), b - (q1 * d + q2 * c)
    return a, b

def pat_of(fm):
    """K3353 pattern label (unordered, I in front) or None if >2 distinct primes."""
    ps = sorted(fm.items())
    if len(ps) != 2:
        return None, ps
    (p1, e1), (p2, e2) = ps
    lab = lambda p, e: ('R' if p % 12 == 1 else 'I') + str(e)
    return '|'.join(sorted([lab(p1, e1), lab(p2, e2)])), ps

# --- main verification ---
i4_total = i4_bad = i5_total = i5_bad = 0
bad_records = []
canon = []  # canonical-G census over k=3 I4R1/I1I5 classes (t=4 side)
t = 2
while t * t + 9 <= BOUND // 13:
    if t % 3:
        G = t * t + 9
        b = 2
        while G * (b * b + 9) <= BOUND:
            if b % 3:
                M = G * (b * b + 9)
                fm = factor(M)
                if all(p % 4 == 1 for p in fm):
                    pat, ps = pat_of(fm)
                    if pat in ('I4|R1', 'I1|I5'):
                        (p1, e1), (p2, e2) = ps
                        q = p2
                        if pat == 'I4|R1':
                            wantM, wantS = 625 * q, (25, 25 * q)
                        else:
                            wantM, wantS = 3125 * q, (25, 125 * q)
                        ok = (p1 == 5 and M == wantM
                              and tuple(sorted([G, M // G])) == wantS)
                        if pat == 'I4|R1':
                            i4_total += 1
                            if not ok: i4_bad += 1
                        else:
                            i5_total += 1
                            if not ok: i5_bad += 1
                        if not ok:
                            bad_records.append(dict(M=M, t=t, b=b, pat=pat, fact=ps))
                        # canonical-G census on k=3 classes (only from the t=4 side
                        # to avoid double counting; theorem says t=4 or b=4 anyway)
                        if t == 4:
                            pts = class_points(fm, 1)
                            if len(pts) == 3:
                                an = analyze(pts)
                                cp = None
                                for i in range(3):
                                    for j in range(i + 1, 3):
                                        if abs(pts[i][2] - pts[j][2]) == 18:
                                            cp = (i, j)
                                if cp:
                                    i, j = cp
                                    ga, gb = ggcd(pts[i][2], pts[i][3], pts[j][2], pts[j][3])
                                    Gc = ga * ga + gb * gb
                                    canon.append(dict(M=M, t=t, b=b, pat=pat,
                                                      Dx=an['Dx'], cfg_Dx3=(an['Dx'] == 3),
                                                      canonical_G=Gc, G=G))
            b += 2
    t += 2

# --- I1I1I2 structural check: G in {r, pq, pr, qr, pr^2, qr^2} (25 = r^2 iff r=5) ---
i112_total = i112_bad = 0
t = 2
while t * t + 9 <= BOUND // 13:
    if t % 3:
        G = t * t + 9
        b = 2
        while G * (b * b + 9) <= BOUND:
            if b % 3:
                M = G * (b * b + 9)
                fm = factor(M)
                if all(p % 4 == 1 for p in fm):
                    ps = sorted(fm.items())
                    if len(ps) == 3 and sorted(e for p, e in ps) == [1, 1, 2] and all(p % 12 == 5 for p, _ in ps):
                        r = [p for p, e in ps if e == 2][0]
                        p, q = [pp for pp, e in ps if e == 1]
                        allowed = {p * q, p * r, q * r, p * r * r, q * r * r, r}
                        if r == 5:
                            allowed.add(25)
                        i112_total += 1
                        if G not in allowed:
                            i112_bad += 1
                            bad_records.append(dict(M=M, t=t, b=b, pat='I1|I1|I2', fact=ps))
            b += 2
    t += 2

print('I4R1 instances: %d  violations: %d' % (i4_total, i4_bad), file=sys.stderr)
print('I1I1I2 instances: %d  violations: %d' % (i112_total, i112_bad), file=sys.stderr)
print('I1I5 instances: %d  violations: %d' % (i5_total, i5_bad), file=sys.stderr)
cg = {}
for c in canon:
    key = (c['pat'], c['cfg_Dx3'], c['canonical_G'] == 25)
    cg[key] = cg.get(key, 0) + 1
print('canonical-G census (pat, Dx==3, Gcanon==25):', dict(sorted(cg.items())), file=sys.stderr)
import json
json.dump(dict(bound=BOUND, i4=dict(total=i4_total, bad=i4_bad),
               i112=dict(total=i112_total, bad=i112_bad),
               i5=dict(total=i5_total, bad=i5_bad),
               canonical_census=canon, bad_records=bad_records),
          open('fam1pat-%d.json' % BOUND, 'w'), indent=1)
print('written fam1pat-%d.json' % BOUND, file=sys.stderr)
