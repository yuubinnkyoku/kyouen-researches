#!/usr/bin/env python3
"""Independent rich-curve catalog verifier (circles + lines) for the N x N grid.

Method (deliberately different from the JS catalog generator):
- Circles: circumcenter + squared radius via exact Fractions, keyed by the
  rational (cx, cy, r2) triple. A grid point lies on the circle iff the squared
  distance equals r2 exactly.
- Lines: ax + by + c = 0 with gcd reduction and canonical sign, enumerated from
  point PAIRS (not triples).
A curve is rich iff it contains >= 4 grid points. The verifier compares the
full family of rich curves (as point sets) with the JSON catalog produced by
the JS generator and reports any difference.
"""
import json
import sys
from fractions import Fraction
from math import gcd
from itertools import combinations

def main():
    N = int(sys.argv[1])
    catalog_path = sys.argv[2]
    pts = [(x, y) for y in range(N) for x in range(N)]
    NP = N * N

    circles = {}   # (cx, cy, r2) Fractions -> set of point indices
    lines = {}      # (a, b, c) -> set of point indices

    # --- lines from pairs ---
    for i, j in combinations(range(NP), 2):
        x1, y1 = pts[i]; x2, y2 = pts[j]
        a = y2 - y1; b = x1 - x2; c = x2 * y1 - x1 * y2
        g = gcd(gcd(abs(a), abs(b)), abs(c))
        if g: a //= g; b //= g; c //= g
        if a < 0 or (a == 0 and b < 0): a, b, c = -a, -b, -c
        key = (a, b, c)
        lines.setdefault(key, set()).add(i)
        lines[key].add(j)

    # --- circles from triples (non-collinear) ---
    for i, j, k in combinations(range(NP), 3):
        x1, y1 = pts[i]; x2, y2 = pts[j]; x3, y3 = pts[k]
        d = 2 * (x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2))
        if d == 0:
            continue  # collinear
        ux = Fraction((x1*x1 + y1*y1) * (y2 - y3) + (x2*x2 + y2*y2) * (y3 - y1) + (x3*x3 + y3*y3) * (y1 - y2), d)
        uy = Fraction((x1*x1 + y1*y1) * (x3 - x2) + (x2*x2 + y2*y2) * (x1 - x3) + (x3*x3 + y3*y3) * (x2 - x1), d)
        r2 = (x1 - ux) ** 2 + (y1 - uy) ** 2
        key = (ux, uy, r2)
        s = circles.setdefault(key, set())
        s.add(i); s.add(j); s.add(k)

    # collect all grid points on each circle (full membership test)
    rich = set()  # frozenset of point indices
    for key, s in circles.items():
        ux, uy, r2 = key
        for p, (x, y) in enumerate(pts):
            if (x - ux) ** 2 + (y - uy) ** 2 == r2:
                s.add(p)
        if len(s) >= 4:
            rich.add(frozenset(s))
    for key, s in lines.items():
        if len(s) >= 4:
            rich.add(frozenset(s))

    # --- compare with JS catalog ---
    cat = json.load(open(catalog_path))
    js_rich = set(frozenset(r['pts']) for r in cat['rich'])
    print(f'N={N}: python rich curves={len(rich)}  js rich curves={len(js_rich)}')
    only_py = rich - js_rich
    only_js = js_rich - rich
    print(f'only in python: {len(only_py)}  only in js: {len(only_js)}')
    if only_py:
        for s in list(only_py)[:5]: print('  py-only:', sorted(s))
    if only_js:
        for s in list(only_js)[:5]: print('  js-only:', sorted(s))
    # quad sum check
    qs = sum(len(s) * (len(s) - 1) * (len(s) - 2) * (len(s) - 3) // 24 for s in rich)
    print(f'sum C(|C|,4): python={qs}  js={cat["quadSum"]}  match={qs == cat["quadSum"]}')
    # coverage check
    covered = set()
    for s in rich: covered |= s
    print(f'points on no rich curve: {NP - len(covered)}')
    ok = (not only_py) and (not only_js) and qs == cat['quadSum'] and len(covered) == NP
    print('VERDICT:', 'MATCH' if ok else 'MISMATCH')
    sys.exit(0 if ok else 1)

main()
