#!/usr/bin/env python3
# Second (independent) implementation of the all-rows structure census,
# Python/itertools rewrite of census_all_rows.js. Recomputes, for the smaller
# rows, every census metric from the published witness lists and compares
# against the JS census output (census_all_rows.json). Exit nonzero on any
# mismatch. Large rows (n6 k8..k11, n7 k8) are excluded for runtime; the JS
# census covers them and the brute-force verifier covers their counts where
# feasible.
import json, sys
from itertools import combinations

OUTDIR = '/home/user/knowledge/kyouen-research/_s11-20261208/output'
EXDIR = '/home/user/knowledge/kyouen-research/_s11b-20261208/exdir/output'
ROWS = [
    (3, 5, f'{OUTDIR}/maximal_n3_k5.json'),
    (4, 5, f'{OUTDIR}/maximal_n4_k5.json'),
    (4, 6, f'{OUTDIR}/maximal_n4_k6.json'),
    (4, 7, f'{OUTDIR}/maximal_n4_k7.json'),
    (5, 5, f'{OUTDIR}/maximal_n5_k5.json'),
    (5, 6, f'{OUTDIR}/maximal_n5_k6.json'),
    (5, 7, f'{OUTDIR}/maximal_n5_k7.json'),
    (5, 8, f'{OUTDIR}/maximal_n5_k8.json'),
    (5, 9, f'{OUTDIR}/maximal_n5_k9.json'),
    (6, 6, f'{OUTDIR}/maximal_n6_k6.json'),
    (6, 7, f'{OUTDIR}/maximal_n6_k7.json'),
    (7, 7, f'{OUTDIR}/maximal_n7_k7.json'),
]
FN = ['id', 'reflH', 'reflV', 'rot180', 'diag', 'rot90', 'rot270', 'antidiag']

def d4maps(N):
    fs = [lambda x, y: (x, y), lambda x, y: (N - 1 - x, y), lambda x, y: (x, N - 1 - y),
          lambda x, y: (N - 1 - x, N - 1 - y), lambda x, y: (y, x), lambda x, y: (N - 1 - y, x),
          lambda x, y: (y, N - 1 - x), lambda x, y: (N - 1 - y, N - 1 - x)]
    out = []
    for f in fs:
        a = [0] * (N * N)
        for y in range(N):
            for x in range(N):
                u, v = f(x, y)
                a[x + N * y] = u + N * v
        out.append(a)
    return out

def lines3(N):
    seen, lines = set(), []
    for a, b in combinations(range(N * N), 2):
        dx, dy = (b % N) - (a % N), (b // N) - (a // N)
        g = abs(dx) if dy == 0 else (abs(dy) if dx == 0 else __import__('math').gcd(abs(dx), abs(dy)))
        dx //= g; dy //= g
        sx, sy = a % N, a // N
        while 0 <= sx - dx < N and 0 <= sy - dy < N:
            sx -= dx; sy -= dy
        lp, x, y = [], sx, sy
        while 0 <= x < N and 0 <= y < N:
            lp.append(x + N * y); x += dx; y += dy
        if len(lp) < 3:
            continue
        k = tuple(lp)
        if k not in seen:
            seen.add(k); lines.append(lp)
    return lines

def main():
    js = json.load(open(f'{EXDIR}/census_all_rows.json'))['rows']
    fails = 0
    for N, K, path in ROWS:
        d = json.load(open(path))
        cat = json.load(open(f'{OUTDIR}/catalog_n{N}.json'))
        curves = [c['pts'] for c in cat['rich']]
        maps = d4maps(N)
        lines = lines3(N)
        triples = [t for L in lines for t in combinations(L, 3)]
        corners = {0, N - 1, N * (N - 1), N * N - 1}
        key = lambda w: tuple(sorted(w))
        stab, syms, center, collh = {}, {}, 0, {}
        cfgs = set()
        orbit_sum = 0
        for w in d['witnesses']:
            S = set(w)
            # safety + maximality re-verification
            for c in curves:
                assert sum(1 for p in c if p in S) <= 3, f'unsafe {N} {K} {w}'
            for p in range(N * N):
                if p in S:
                    continue
                assert any(sum(1 for q in c if q in S) == 3 for c in curves if p in c), f'nonmax {N} {K} {w}'
            k0 = key(w)
            els = [FN[i] for i in range(8) if key([maps[i][p] for p in w]) == k0]
            stab[len(els)] = stab.get(len(els), 0) + 1
            if len(els) > 1:
                syms['+'.join(els)] = syms.get('+'.join(els), 0) + 1
            orbit_sum += 8 // len(els)
            if N % 2 == 1 and (N * N - 1) // 2 in S:
                center += 1
            c3 = sum(1 for t in triples if all(p in S for p in t))
            collh[c3] = collh.get(c3, 0) + 1
            for mm in maps:
                cfgs.add(key([mm[p] for p in w]))
        tripH, sideH, cornH = {}, {}, {}
        for cs in cfgs:
            cfg = list(cs); S = set(cfg)
            xy = [(p % N, p // N) for p in cfg]
            nc = 0
            for a, b, c in combinations(range(K), 3):
                (x1, y1), (x2, y2), (x3, y3) = xy[a], xy[b], xy[c]
                if (x2 - x1) * (y3 - y1) == (x3 - x1) * (y2 - y1):
                    nc += 1
            sides = sum([any(p % N == 0 for p in cfg), any(p % N == N - 1 for p in cfg),
                         any(p // N == 0 for p in cfg), any(p // N == N - 1 for p in cfg)])
            ncor = sum(1 for p in cfg if p in corners)
            tripH[nc] = tripH.get(nc, 0) + 1
            sideH[sides] = sideH.get(sides, 0) + 1
            cornH[ncor] = cornH.get(ncor, 0) + 1
        j = js[f'n{N}_k{K}']
        checks = {
            'orbits': (len(d['witnesses']), j['orbits']),
            'total': (len(cfgs), j['total_configurations']),
            'orbit_sum': (orbit_sum, j['orbit_size_sum_check']),
            'stab': (stab, {int(k): v for k, v in j['stabilizer_order_census'].items()}),
            'syms': (syms, j['symmetric_types']),
            'center': (center, j['center_member_orbits']),
            'collH': ({int(k): v for k, v in collh.items()}, {int(k): v for k, v in j['collinear_triple_histogram_orbits'].items()}),
            'tripH': ({int(k): v for k, v in tripH.items()}, {int(k): v for k, v in j['triples_histogram_configs'].items()}),
            'sideH': ({int(k): v for k, v in sideH.items()}, {int(k): v for k, v in j['sides_histogram_configs'].items()}),
            'cornH': ({int(k): v for k, v in cornH.items()}, {int(k): v for k, v in j['corners_histogram_configs'].items()}),
        }
        bad = [name for name, (a, b) in checks.items() if a != b]
        print(f'n{N}_k{K}: ' + ('ALL MATCH' if not bad else 'MISMATCH ' + ','.join(bad) + f' py={ {k: checks[k][0] for k in bad} } js={ {k: checks[k][1] for k in bad} }'))
        fails += len(bad)
    sys.exit(1 if fails else 0)

if __name__ == '__main__':
    main()
