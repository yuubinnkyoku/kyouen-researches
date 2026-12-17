#!/usr/bin/env python3
# census_3_16.py — full lattice-circle census on n x n boards, n = 3..16 (1720z xcheck XR layer)
# Counts unique circles (>= 3 board lattice points) and maxCircle(n) = max lattice points on one circle.
# Method: enumerate all board triples, integer circle key (L,D,E,F) primitive, L>0;
# multiplicity of a key = C(m,3) where m = # board points on that circle (3 points on a circle
# are never collinear, so every board triple of a circle maps to its key).
# Independent of all published census code.

import sys, json
from math import gcd, isqrt

def census(n):
    xs = []; ys = []; qs = []
    for x in range(n):
        for y in range(n):
            xs.append(x); ys.append(y); qs.append(x * x + y * y)
    N = n * n
    cnt = {}
    _gcd = gcd
    for i in range(N - 2):
        x1 = xs[i]; y1 = ys[i]; q1 = qs[i]
        for j in range(i + 1, N - 1):
            x2 = xs[j]; y2 = ys[j]
            a1 = x2 - x1; b1 = y2 - y1; c1 = q1 - qs[j]
            for k in range(j + 1, N):
                a2 = xs[k] - x1; b2 = ys[k] - y1
                det = a1 * b2 - a2 * b1
                if det == 0: continue
                c2 = q1 - qs[k]
                nd = c1 * b2 - c2 * b1
                ne = a1 * c2 - a2 * c1
                nf = -q1 * det - nd * x1 - ne * y1
                if det < 0:
                    det = -det; nd = -nd; ne = -ne; nf = -nf
                g = _gcd(_gcd(det, nd if nd >= 0 else -nd), _gcd(ne if ne >= 0 else -ne, nf if nf >= 0 else -nf))
                key = (det // g, nd // g, ne // g, nf // g)
                cnt[key] = cnt.get(key, 0) + 1
    # extract m from multiplicity: C(m,3) = mult
    max_mult = 0; max_key = None
    for key, mult in cnt.items():
        if mult > max_mult:
            max_mult = mult; max_key = key
    # solve m(m-1)(m-2)/6 = mult
    m = 1
    while m * (m - 1) * (m - 2) // 6 < max_mult:
        m += 1
    assert m * (m - 1) * (m - 2) // 6 == max_mult, (n, max_mult)
    # verify the max circle by direct point count
    L, D, E, F = max_key
    pts_on = [(x, y) for x in range(n) for y in range(n)
              if L * (x * x + y * y) + D * x + E * y + F == 0]
    assert len(pts_on) == m, (n, m, len(pts_on))
    # every key's multiplicity must be a tetrahedral number (sanity on a sample)
    import random
    random.seed(n)
    sample = random.sample(list(cnt.items()), min(50, len(cnt)))
    for key, mult in sample:
        t = 1
        while t * (t - 1) * (t - 2) // 6 < mult: t += 1
        assert t * (t - 1) * (t - 2) // 6 == mult, (n, key, mult)
    return {'n': n, 'circles': len(cnt), 'maxM': m, 'max_key': max_key, 'max_pts': pts_on}

def main():
    out = {}
    for n in range(3, 17):
        r = census(n)
        out[n] = r
        print(f"n={n}: circles={r['circles']} maxM={r['maxM']} key={r['max_key']}", flush=True)
    with open(sys.argv[1], 'w') as f:
        json.dump(out, f, indent=1)

if __name__ == '__main__':
    main()
