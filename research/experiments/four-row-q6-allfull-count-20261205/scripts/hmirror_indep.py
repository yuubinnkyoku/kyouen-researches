#!/usr/bin/env python3
"""hmirror_indep.py — fully independent Python implementation for cross-checking
the JS H-invariant census (hmirror_engine.js).

Independence: circles are built from scratch by exact rational circumcenters
of point triples (Fraction arithmetic), NOT by the published algebraic key
method; the census/classification machinery is also an independent rewrite.

Modes:
  catalog                      — catalogs for q=6,7 vs published counts
  census <q> <m>               — full H-invariant census vs JS hfull output
  spot <q> <m> <n>             — n deterministic pseudo-random pairs -> JSONL
  classifyfile <q> <m>          — classify JSONL pairs from stdin (catalog
                                 built ONCE per run)
"""
import json
import os
import sys
from fractions import Fraction
from itertools import combinations

def build_circles(m, thr):
    pts = [(x, y) for y in range(4) for x in range(m)]
    found = {}
    for (x1, y1), (x2, y2), (x3, y3) in combinations(pts, 3):
        d = (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1)
        if d == 0:
            continue
        ax, ay = Fraction(x1), Fraction(y1)
        bx, by = Fraction(x2), Fraction(y2)
        cx, cy = Fraction(x3), Fraction(y3)
        d2 = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
        ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay)
              + (cx * cx + cy * cy) * (ay - by)) / d2
        uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx)
              + (cx * cx + cy * cy) * (bx - ax)) / d2
        r2 = (ax - ux) ** 2 + (ay - uy) ** 2
        on = frozenset((x, y) for (x, y) in pts
                       if Fraction(x * x + y * y) - 2 * (ux * x + uy * y) + (ux * ux + uy * uy) == r2)
        if len(on) >= thr:
            found[on] = True
    return sorted(found.keys(), key=lambda s: sorted(s))

def row_masks(circles):
    out = []
    for c in circles:
        r = [0, 0, 0, 0]
        for (x, y) in c:
            r[y] |= 1 << x
        out.append(r)
    return out

def subsets(m, maxk):
    out = []
    for k in range(maxk + 1):
        for c in combinations(range(m), k):
            v = 0
            for x in c:
                v |= 1 << x
            out.append(v)
    return out

def census(m, q):
    rm = row_masks(build_circles(m, q))
    cap = q - 1
    full = (1 << m) - 1
    subs = subsets(m, cap)
    levels = {}
    for A in subs:
        aP = A.bit_count()
        for B in subs:
            bP = B.bit_count()
            fm0 = fm1 = 0
            safe = True
            for r in rm:
                st = (A & r[0]).bit_count() + (A & r[3]).bit_count() \
                     + (B & r[1]).bit_count() + (B & r[2]).bit_count()
                if st > cap:
                    safe = False
                    break
                if st == cap:
                    fm0 |= r[0]
                    fm1 |= r[1]
            if not safe:
                continue
            sig = str(2 * (aP + bP))
            L = levels.setdefault(sig, {'safe': 0, 'maximal': 0})
            L['safe'] += 1
            add0 = 0 if aP == cap else (~(A | fm0) & full).bit_count()
            add1 = 0 if bP == cap else (~(B | fm1) & full).bit_count()
            if add0 + add1 == 0:
                L['maximal'] += 1
    return levels

def classify_with(rm, m, q, A, B):
    cap = q - 1
    full = (1 << m) - 1
    fm0 = fm1 = 0
    safe = True
    for r in rm:
        st = (A & r[0]).bit_count() + (A & r[3]).bit_count() \
             + (B & r[1]).bit_count() + (B & r[2]).bit_count()
        if st > cap:
            safe = False
        if st == cap:
            fm0 |= r[0]
            fm1 |= r[1]
    if not safe:
        return {'safe': False, 'maximal': False, 'add0': [], 'add1': []}
    add0 = [] if A.bit_count() == cap else [x for x in range(m) if not (A >> x) & 1 and not (fm0 >> x) & 1]
    add1 = [] if B.bit_count() == cap else [x for x in range(m) if not (B >> x) & 1 and not (fm1 >> x) & 1]
    return {'safe': True, 'maximal': add0 == [] and add1 == [], 'add0': add0, 'add1': add1}

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    if mode == 'catalog':
        expect6 = {6: 17, 7: 24, 8: 35, 9: 46, 10: 61, 11: 76, 12: 95, 13: 114, 14: 137, 15: 162, 16: 191}
        ok = True
        out = []
        for m in range(6, 17):
            nc = len(build_circles(m, 6))
            good = nc == expect6[m]
            ok = ok and good
            out.append({'q': 6, 'm': m, 'NC': nc, 'expect': expect6[m], 'ok': good})
        for m in range(7, 17):
            nc = len(build_circles(m, 7))
            good = nc == m - 3
            ok = ok and good
            out.append({'q': 7, 'm': m, 'NC': nc, 'expect': m - 3, 'ok': good})
        print(json.dumps({'calib': 'PASS' if ok else 'FAIL', 'catalogs': out}))
        sys.exit(0 if ok else 1)
    if mode == 'census':
        q = int(sys.argv[2]); m = int(sys.argv[3])
        levels = census(m, q)
        js_path = os.environ.get('JS_OUT', f'output/h_q{q}_m{m}.json')
        js = json.load(open(js_path))
        ok = True
        for sig, L in levels.items():
            f = js['levels'].get(sig)
            if f is None or f['safe'] != L['safe'] or f['maximal'] != L['maximal']:
                ok = False
                print(f'MISMATCH S={sig}: py={L} js={f}', file=sys.stderr)
        for sig, f in js['levels'].items():
            if sig not in levels and f['safe'] > 0:
                ok = False
                print(f'MISSING-IN-PY S={sig} js safe={f["safe"]}', file=sys.stderr)
        tot_safe = sum(L['safe'] for L in levels.values())
        tot_max = sum(L['maximal'] for L in levels.values())
        print(json.dumps({'q': q, 'm': m, 'pySafe': tot_safe, 'pyMax': tot_max,
                          'jsSafe': js['safeTotal'], 'jsMax': js['maximalTotal'],
                          'match': 'PASS' if ok else 'FAIL'}))
        sys.exit(0 if ok else 1)
    if mode == 'spot':
        q = int(sys.argv[2]); m = int(sys.argv[3]); n = int(sys.argv[4])
        state = (m * 1000003 + q * 9176 + 12345) & 0xFFFFFFFF
        full = (1 << m) - 1
        cap = q - 1
        pairs = []
        while len(pairs) < n:
            state = (1103515245 * state + 12345) & 0x7FFFFFFF
            A = state & full
            state = (1103515245 * state + 12345) & 0x7FFFFFFF
            B = state & full
            if A.bit_count() <= cap and B.bit_count() <= cap:
                pairs.append((A, B))
        for A, B in pairs:
            print(json.dumps({'A': format(A, 'x'), 'B': format(B, 'x')}))
        sys.exit(0)
    if mode == 'classifyfile':
        q = int(sys.argv[2]); m = int(sys.argv[3])
        rm = row_masks(build_circles(m, q))  # built ONCE
        for line in sys.stdin:
            o = json.loads(line)
            A, B = int(o['A'], 16), int(o['B'], 16)
            c = classify_with(rm, m, q, A, B)
            print(json.dumps({'A': o['A'], 'B': o['B'], 'pySafe': c['safe'],
                              'pyMax': c['maximal'], 'pyAdd0': c['add0'], 'pyAdd1': c['add1']}))
        sys.exit(0)
    print('unknown mode', file=sys.stderr)
    sys.exit(2)

if __name__ == '__main__':
    main()
