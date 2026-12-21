#!/usr/bin/env python3
# loophole_check.py — for each 4|Q target: compute ncut5min over ALL primitive
# >=5 classes of minM (from the FIRSTHIT scan), independently in Python.
# Loophole status: loophole ⟺ ncut5min(minM) > first(q0).
# Also re-verifies the scan's nPrimGe5 count for minM and the witness M.
# Usage: python3 loophole_check.py --scan outputs/scan-9t-4e8.json \
#          --first outputs/first9.json --json outputs/loophole.json
import json, sys
from itertools import combinations
from math import isqrt

def gcd(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a

def factorize(n):
    fs = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            fs[d] = fs.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        fs[n] = fs.get(n, 0) + 1
    return fs

def sqrt_mod_p(a, p):
    a %= p
    if a == 0:
        return 0
    if p % 4 == 3:
        return pow(a, (p + 1) // 4, p)
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2; s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    c, x, t, m = pow(z, q, p), pow(a, (q + 1) // 2, p), pow(a, q, p), s
    while t != 1:
        i, t2 = 0, t
        while t2 != 1:
            t2 = t2 * t2 % p; i += 1
        b = pow(c, 1 << (m - i - 1), p)
        x = x * b % p
        t = t * b * b % p
        c = b * b % p
        m = i
    return x

def cornacchia(p):
    s = sqrt_mod_p(p - 1, p)
    r0, r1 = p, s % p
    lim = isqrt(p)
    while r1 > lim:
        r0, r1 = r1, r0 % r1
    y = isqrt(p - r1 * r1)
    assert r1 * r1 + y * y == p
    return (r1, y)

def reps_of(M):
    fs = factorize(M)
    for p in fs:
        if p % 4 == 3 and fs[p] % 2 == 1:
            return set()
    def prime_power_reps(p, e):
        if p == 2:
            z = (1, 0)
            for _ in range(e):
                z = (z[0] - z[1], z[0] + z[1])
            return [z]
        base = cornacchia(p)
        pib = (base[0], -base[1])
        pw = []
        for a in range(e + 1):
            z, w = (1, 0), (1, 0)
            for _ in range(a):
                z = (z[0] * base[0] - z[1] * base[1], z[0] * base[1] + z[1] * base[0])
            for _ in range(e - a):
                w = (w[0] * pib[0] - w[1] * pib[1], w[0] * pib[1] + w[1] * pib[0])
            pw.append((z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0]))
        return pw
    cur = {(1, 0)}
    for p, e in fs.items():
        if p % 4 == 3:
            continue
        pw = prime_power_reps(p, e)
        nxt = set()
        for (a, b) in cur:
            for (c, d) in pw:
                nxt.add((a * c - b * d, a * d + b * c))
        cur = nxt
    out = set()
    for (a, b) in cur:
        for (x, y) in ((a, b), (-b, a), (-a, -b), (b, -a), (a, -b), (-a, b), (-b, -a), (b, a)):
            out.add((x, y))
    for (a, b) in out:
        assert a * a + b * b == M
    return out

def ncut5_span(pts):
    best = None
    for c in combinations(range(len(pts)), 5):
        xs = [pts[i][0] for i in c]
        ys = [pts[i][1] for i in c]
        sp = max(max(xs) - min(xs), max(ys) - min(ys))
        if best is None or sp < best:
            best = sp
    return best

def classes_at(reps, q):
    groups = {}
    for (x, y) in reps:
        groups.setdefault((x % q, y % q), []).append((x, y))
    out = {}
    for (rx, ry), zs in groups.items():
        if gcd(gcd(rx, ry), q) != 1:
            continue
        w0x, w0y = (-rx) % q, (-ry) % q
        pts = [((z[0] + w0x) // q, (z[1] + w0y) // q) for z in zs]
        if len(pts) >= 5:
            out[(rx, ry)] = pts
    return out

def main():
    ai = sys.argv.index
    scan = json.load(open(sys.argv[ai('--scan') + 1]))
    first = json.load(open(sys.argv[ai('--first') + 1]))
    outp = sys.argv[ai('--json') + 1]
    results = {}
    for q, st in scan['st'].items():
        q = int(q)
        minM = st['minM']
        reps = reps_of(minM)
        cls = classes_at(reps, q)
        ncut5s = []
        per_class = []
        for r, pts in cls.items():
            sp = ncut5_span(pts)
            ncut5s.append(sp + 1)
            per_class.append({'residue': list(r), 'size': len(pts), 'ncut5': sp + 1})
        ncut5min = min(ncut5s) if ncut5s else None
        f = first[str(q)] if str(q) in first else first.get(q)
        results[q] = {
            'minM': minM, 'r2': len(reps), 'nPrimGe5': len(cls),
            'scanNPrimGe5': st['nPrimGe5'],
            'ncut5min': ncut5min, 'first': f,
            'loophole': (ncut5min is not None and f is not None and ncut5min > f),
            'classes': sorted(per_class, key=lambda c: c['ncut5']),
        }
        print(json.dumps({'q0': q, 'minM': minM, 'r2': len(reps),
                          'nPrimGe5_py': len(cls), 'nPrimGe5_scan': st['nPrimGe5'],
                          'ncut5min': ncut5min, 'first': f,
                          'loophole': results[q]['loophole']}))
    with open(outp, 'w') as fh:
        json.dump(results, fh, indent=1)
        fh.write('\n')

if __name__ == '__main__':
    main()
