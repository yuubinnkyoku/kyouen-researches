#!/usr/bin/env python3
# analyze_doubling2.py — doubling-image analysis for the v2: 2->3 pairs
# (k, 2k) = (84,168),(86,172),...,(100,200).
# 高速レーン 1945z (extends K2598 to the second 9-pair block).
#
# For each source k:
#   - enumerate all reps of the published winner M(k) (first-table q0<=80 +
#     K2549 for q0=62), group by residue mod k, keep primitive classes with
#     >= 5 points, compute exact ncut5 (C(n,5) brute force), and confirm the
#     published first(k) is achieved (winner classes).
#   - for each winner class (residue r = -w0 mod k): the (1+i)-image at 2k
#     splits into exactly 2 candidate residues
#       r1 = (1+i)*r mod 2k,  r2 = ((1+i)*r + (k,k)) mod 2k
#     (z = -w0 + k t  =>  (1+i)z = -(1+i)w0 + k(1+i)t, and (1+i)t mod 2
#     has equal-parity components, so k(1+i)t mod 2k in {(0,0),(k,k)}).
#   - reps of 2M are exactly (1+i)*reps(M) (M odd) — enumerate image class
#     point sets, check primitivity and >=5 points, compute ncut5.
#   - compare min image ncut5 with first(2k) (this session's new values) and
#     with the source first(k).
# For k = 2 mod 4 the published winners have v2=1 (M = 2M'), so images have
# v2 = 2 and are predicted non-primitive at 4 | 2k (one-line proof, K2595).
#
# Usage: python3 analyze_doubling.py --json out.json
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
    """all Gaussian reps (a,b) with a^2+b^2=M, as a set of tuples."""
    fs = factorize(M)
    for p in fs:
        if p % 4 == 3 and fs[p] % 2 == 1:
            return set()
    # build rep lists per prime power
    def prime_power_reps(p, e):
        if p == 2:
            # (1+i)^e, canonical rep; units/conj applied at the end
            z = (1, 0)
            for _ in range(e):
                z = (z[0] - z[1], z[0] + z[1])
            return [z]
        base = cornacchia(p)
        out = [(1, 0)]
        # generate all products pi^a * pibar^(e-a)
        pib = (base[0], -base[1])
        pw = []
        for a in range(e + 1):
            z = (1, 0)
            w = (1, 0)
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
    # close under units and conjugation
    out = set()
    for (a, b) in cur:
        for (x, y) in ((a, b), (-b, a), (-a, -b), (b, -a), (a, -b), (b, a), (-a, b), (-b, -a)):
            out.add((x, y))
    # verify
    for (a, b) in out:
        assert a * a + b * b == M, (a, b, M)
    return out

def class_points(reps, q, rx, ry):
    """points ((z + w0)/q) for z in reps with z mod q == (rx, ry); w0 = (-rx,-ry) mod q"""
    w0x = (-rx) % q
    w0y = (-ry) % q
    pts = []
    for (x, y) in reps:
        if x % q == rx % q and y % q == ry % q:
            pts.append(((x + w0x) // q, (y + w0y) // q))
    return pts

def ncut5(pts):
    best = None
    for c in combinations(range(len(pts)), 5):
        xs = [pts[i][0] for i in c]
        ys = [pts[i][1] for i in c]
        sp = max(max(xs) - min(xs), max(ys) - min(ys))
        if best is None or sp < best:
            best = sp
    return best  # span; ncut5 = span + 1

def classes_at(reps, q, min_pts=5):
    """all primitive classes with >= min_pts points; returns dict residue -> points"""
    groups = {}
    for (x, y) in reps:
        groups.setdefault((x % q, y % q), []).append((x, y))
    out = {}
    for (rx, ry), zs in groups.items():
        if gcd(gcd(rx, ry), q) != 1:
            continue
        pts = class_points(zs, q, rx, ry)
        if len(pts) >= min_pts:
            out[(rx, ry)] = pts
    return out

def main():
    src = {
        84: (169, 58003465), 86: (62, 8192210), 88: (127, 32846125),
        90: (122, 31195034), 92: (110, 25456925), 94: (64, 11568050),
        96: (161, 78043205), 98: (61, 12510002), 100: (169, 84184477),
    }
    first2k = {168: 0, 172: 0, 176: 0, 180: 0, 184: 0, 188: 0, 192: 0, 196: 0, 200: 0}  # pending values updated below if needed
    try:
        d = json.load(open('outputs/first9-168-200.json'))
        first2k = {int(k): v for k, v in d.items()}
    except Exception:
        pass
    results = {}
    for k, (fk, M) in src.items():
        q2 = 2 * k
        reps = reps_of(M)
        cls = classes_at(reps, k)
        winners = []
        for r, pts in cls.items():
            sp = ncut5(pts)
            if sp + 1 == fk:
                winners.append((r, pts, sp))
        rec = {'k': k, 'M': M, 'first_k': fk, 'r2': len(reps),
               'nClassesPrimGe5': len(cls), 'nWinnerClasses': len(winners),
               'images': [], 'notes': []}
        if not winners:
            rec['notes'].append('NO winner class at M — first(k) must come from another M (loophole-type)')
        for (rx, ry), pts, sp in winners:
            # image residues at 2k
            irs = []
            base = ((rx - ry) % q2, (rx + ry) % q2)  # (1+i)*(rx,ry) = (rx-ry, rx+ry)
            for off in ((0, 0), (k % q2, k % q2)):
                r1 = ((base[0] + off[0]) % q2, (base[1] + off[1]) % q2)
                if r1 not in [x[0] for x in irs]:
                    irs.append((r1, off))
            for (r1, off) in irs:
                prim = gcd(gcd(r1[0], r1[1]), q2) == 1
                entry = {'srcResidue': [rx, ry], 'imgResidue': [r1[0], r1[1]],
                         'offset': list(off), 'primitive': prim}
                if prim:
                    if M % 2 == 1:
                        # reps of 2M are exactly the unit orbit of (1+i)*reps(M)
                        reps2 = set()
                        for (a, b) in reps:
                            z = (a - b, a + b)  # (1+i)(a,b)
                            for (x, y) in ((z[0], z[1]), (-z[1], z[0]), (-z[0], -z[1]), (z[1], -z[0]),
                                           (z[0], -z[1]), (-z[0], z[1]), (z[1], z[0]), (-z[1], -z[0])):
                                reps2.add((x, y))
                        for (a, b) in reps2:
                            assert a * a + b * b == 2 * M
                    else:
                        reps2 = reps_of(2 * M)
                    pts2 = class_points(list(reps2), q2, r1[0], r1[1])
                    entry['nPoints'] = len(pts2)
                    if len(pts2) >= 5:
                        sp2 = ncut5(pts2)
                        entry['ncut5'] = sp2 + 1
                        entry['vs_first2k'] = (sp2 + 1) - first2k[q2]
                        entry['vs_src'] = (sp2 + 1) - fk
                    else:
                        entry['ncut5'] = None
                else:
                    g = gcd(gcd(r1[0], r1[1]), q2)
                    entry['gcd'] = g
                rec['images'].append(entry)
        results[k] = rec
    out = {'first2k': first2k, 'results': results}
    with open(sys.argv[sys.argv.index('--json') + 1], 'w') as fh:
        json.dump(out, fh, indent=1)
        fh.write('\n')
    # compact print
    for k, rec in results.items():
        imgs = rec['images']
        prims = [i for i in imgs if i['primitive']]
        ok5 = [i for i in prims if i.get('nPoints', 0) >= 5]
        best = min([i['ncut5'] for i in ok5], default=None)
        print(json.dumps({
            'k': k, 'M': rec['M'], 'r2': rec['r2'], 'winners': rec['nWinnerClasses'],
            'imgCandidates': len(imgs), 'imgPrim': len(prims),
            'imgPrimGe5': len(ok5), 'bestImgNcut5': best,
            'first_2k': first2k[2 * k], 'first_k': rec['first_k'],
        }))

if __name__ == '__main__':
    main()
