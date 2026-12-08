#!/usr/bin/env python3
"""Independent re-verification (Python, fresh implementation) of
census_max_rows.js output for the maximum rows n4 k7, n5 k9, n6 k11.

V1: line enumerations (count + triple count) per board.
V2: safety + maximality re-verification of every orbit representative
    against the catalog rich curves.
V3: stabilizer census (explicit coordinate maps, frozensets).
V4: center membership (odd n), orbit collinear-triple histogram.
V5: configuration-level feature histograms (triples / sides / corners)
    over the D4 expansion, and totals.
V6: agreement with the published census JSON, value by value.
"""
import itertools, json, sys
from math import gcd

def line_of(a, b, N):
    (x1, y1), (x2, y2) = a, b
    dx, dy = x2 - x1, y2 - y1
    g = gcd(abs(dx), abs(dy))
    dx, dy = dx // g, dy // g
    x, y = x1, y1
    while 0 <= x - dx < N and 0 <= y - dy < N:
        x, y = x - dx, y - dy
    out = []
    while 0 <= x < N and 0 <= y < N:
        out.append((x, y))
        x, y = x + dx, y + dy
    return tuple(out)

def d4(N):
    f = {
        'id':       lambda x, y: (x, y),
        'reflH':    lambda x, y: (N - 1 - x, y),
        'reflV':    lambda x, y: (x, N - 1 - y),
        'rot180':   lambda x, y: (N - 1 - x, N - 1 - y),
        'diag':     lambda x, y: (y, x),
        'rot90':    lambda x, y: (N - 1 - y, x),
        'rot270':   lambda x, y: (y, N - 1 - x),
        'antidiag': lambda x, y: (N - 1 - y, N - 1 - x),
    }
    return f

def main(census_path, datadir):
    census = json.load(open(census_path))
    rows = census['rows']
    ok = True
    for name, exp in rows.items():
        N = int(name[1:name.index('_')])
        K = int(name.split('_k')[1])
        d = json.load(open(f'{datadir}/maximal_n{N}_k{K}.json'))
        curves = json.load(open(f'{datadir}/catalog_n{N}.json'))['rich']
        curves = [c['pts'] for c in curves]
        W = d['witnesses']
        pts = [(x, y) for y in range(N) for x in range(N)]
        lines = set()
        for a, b in itertools.combinations(pts, 2):
            L = line_of(a, b, N)
            if len(L) >= 3:
                lines.add(L)
        lines = sorted(lines)
        triples = [t for L in lines for t in itertools.combinations(L, 3)]
        # V1
        assert len(lines) == exp['lines_ge3'], (name, 'lines')
        assert len(triples) == exp['collinear_triples_total'], (name, 'triples')
        # V2 + V3 + V4
        F = d4(N)
        def to_xy(w):
            return frozenset((p % N, p // N) for p in w)
        unsafe = nonmax = dup = center = 0
        stab = {}
        sym = {}
        coll_orb = {}
        canon_seen = set()
        cfgs = set()
        for w in W:
            s = to_xy(w)
            for c in curves:
                if sum(1 for p in c if (p % N, p // N) in s) >= 4:
                    unsafe += 1
                    break
            for p in range(N * N):
                if (p % N, p // N) in s:
                    continue
                if not any(sum(1 for q in c if (q % N, q // N) in s) == 3 for c in curves if p in c):
                    nonmax += 1
                    break
            canon = min(tuple(sorted((f(*q) for q in s))) for f in F.values())
            # canonical form as frozenset for dedup
            canon_fs = frozenset(itertools.chain.from_iterable(canon)) if False else None
            imgs = {frozenset(F[nm](*q) for q in s) for nm in F}
            ck = min(sorted(imgs))
            if ck in canon_seen:
                dup += 1
            canon_seen.add(ck)
            els = sorted(nm for nm in F if frozenset(F[nm](*q) for q in s) == s)
            stab[len(els)] = stab.get(len(els), 0) + 1
            if len(els) > 1:
                sym['+'.join(els)] = sym.get('+'.join(els), 0) + 1
            if N % 2 == 1 and (N // 2, N // 2) in s:
                center += 1
            c3 = sum(1 for t in triples if all(p in s for p in t))
            coll_orb[c3] = coll_orb.get(c3, 0) + 1
            cfgs |= imgs
        # V5
        tripH, sideH, cornerH = {}, {}, {}
        corners_pts = {(0, 0), (N - 1, 0), (0, N - 1), (N - 1, N - 1)}
        for cfg in cfgs:
            cl = sorted(cfg)
            nc = 0
            for a, b, c in itertools.combinations(cl, 3):
                if (b[0] - a[0]) * (c[1] - a[1]) == (c[0] - a[0]) * (b[1] - a[1]):
                    nc += 1
            sides = sum([any(q[0] == 0 for q in cl), any(q[0] == N - 1 for q in cl),
                        any(q[1] == 0 for q in cl), any(q[1] == N - 1 for q in cl)])
            corners = sum(1 for q in cl if q in corners_pts)
            tripH[nc] = tripH.get(nc, 0) + 1
            sideH[sides] = sideH.get(sides, 0) + 1
            cornerH[corners] = cornerH.get(corners, 0) + 1
        # V6 value-by-value
        got = {
            'orbits': len(W), 'total_configurations': len(cfgs),
            'reverify': {'unsafe': unsafe, 'nonmax': nonmax, 'orbit_duplicates': dup},
            'stabilizer_order_census': stab, 'symmetric_types': sym,
            'center_member_orbits': center,
            'collinear_triple_histogram_orbits': coll_orb,
            'triples_histogram_configs': tripH,
            'sides_histogram_configs': sideH,
            'corners_histogram_configs': cornerH,
        }
        for key2, want in exp.items():
            if key2 in ('published_orbits', 'published_total', 'run_stats'):
                continue
            if key2 in ('lines_ge3', 'collinear_triples_total'):
                continue
            g = got.get(key2)
            if json.dumps(g, sort_keys=True) != json.dumps(want, sort_keys=True):
                print(f"FAIL {name} {key2}: got={g} want={want}")
                ok = False
            else:
                print(f"OK   {name} {key2}: {json.dumps(g, sort_keys=True)[:120]}")
        assert len(cfgs) == exp['published_total'], (name, 'total vs published')
    print('ALL CHECKS PASSED' if ok else 'CHECKS FAILED')
    sys.exit(0 if ok else 1)

main(sys.argv[1], sys.argv[2])
