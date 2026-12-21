#!/usr/bin/env python3
# verify_configs_q180.py — independent Python oracle for the merged q0=180
# enumeration output (0230z long lane). No shared code with the Node
# enumeration/merge: points are re-derived by solving the circle equation
# |q0*P - g|^2 = M row-wise over the full box, and minSpan5 is recomputed by
# brute force over all C(n,5) subsets (itertools).
# Usage: python3 verify_configs_q180.py merged.json
import json, sys
from math import isqrt, gcd
from itertools import combinations

def scan_points(q0, gx, gy, s):
    M = gx * gx + gy * gy
    pts = []
    for x in range(-s, s + 1):
        ax = q0 * x - gx
        c = ax * ax + gy * gy - M
        b = -2 * q0 * gy
        A = q0 * q0
        disc = b * b - 4 * A * c
        if disc < 0:
            continue
        r = isqrt(disc)
        if r * r != disc:
            continue
        for num in (-b + r, -b - r):
            if num % (2 * A) != 0:
                continue
            y = num // (2 * A)
            if y < -s or y > s:
                continue
            if [x, y] not in pts:
                pts.append([x, y])
    pts.sort()
    return pts

def brute_min_span5(pts):
    if len(pts) < 5:
        return None
    best = None
    for sub in combinations(range(len(pts)), 5):
        xs = [pts[i][0] for i in sub]
        ys = [pts[i][1] for i in sub]
        sp = max(max(xs) - min(xs), max(ys) - min(ys))
        if best is None or sp < best:
            best = sp
    return best

def main():
    d = json.load(open(sys.argv[1]))
    q0, s = d['q0'], d['s']
    checks = 0
    fails = []
    def ok(name, cond, info=''):
        nonlocal checks
        checks += 1
        if not cond:
            fails.append(f'{name} {info}')
    ok('q0=180', q0 == 180)
    ok('coverageOK', d['coverageOK'] is True)
    ok('uvFails=0', d['uvOnCircleFails'] == 0)
    ok('dupConflicts=0', d['dupConflicts'] == 0)
    rs = sorted(d['ranges'])
    expect = 1
    tile = True
    for lo, hi in rs:
        if lo != expect:
            tile = False
            break
        expect = hi + 1
    ok('ranges tile [1..s]', tile and expect == s + 1, f'expect={expect}')
    ok('configsFound==len', d['configsFound'] == len(d['configs']))
    min_over = None
    for c in d['configs']:
        gx, gy = c['g']
        M = gx * gx + gy * gy
        ok('M=g.g', M == c['M'], f'g={c["g"]}')
        rx, ry = gx % q0, gy % q0
        ok('denomExact', gcd(gcd(rx, ry), q0) == 1, f'g={c["g"]}')
        pts = scan_points(q0, gx, gy, s)
        ok('points match', pts == sorted(c['points']), f'g={c["g"]}')
        ok('nPoints', len(pts) == c['nPoints'], f'g={c["g"]}')
        ms = brute_min_span5(pts)
        ok('minSpan5 brute', ms == c['minSpan5'], f'g={c["g"]} {ms} vs {c["minSpan5"]}')
        sub = c['subset']
        ok('subset size 5', len(sub) == 5, f'g={c["g"]}')
        ok('subset in points', all(p in pts for p in sub), f'g={c["g"]}')
        xs = [p[0] for p in sub]; ys = [p[1] for p in sub]
        sp = max(max(xs) - min(xs), max(ys) - min(ys))
        ok('subset span == minSpan5', sp == c['minSpan5'], f'g={c["g"]}')
        ok('config span <= s', c['minSpan5'] <= s, f'g={c["g"]}')
        if min_over is None or c['minSpan5'] < min_over:
            min_over = c['minSpan5']
    if d['configs']:
        ok('verdict CONFIG_FOUND', d['verdict'] == 'CONFIG_FOUND')
        ok('global min re-derived', d['minSpan5OverCircles'] == min_over,
           f'{d["minSpan5OverCircles"]} vs {min_over}')
    else:
        ok('verdict NO_CONFIG', d['verdict'] == 'NO_CONFIG')
        ok('minSpan5OverCircles > s', d['minSpan5OverCircles'] is not None and d['minSpan5OverCircles'] > s)
    print(json.dumps({'q0': q0, 's': s, 'checks': checks, 'bad': len(fails),
                      'configs': len(d['configs']), 'minOverConfigs': min_over,
                      'firstImplied': None if min_over is None else min_over + 1}))
    if fails:
        for f in fails[:20]:
            print('FAIL', f)
        sys.exit(1)
    print('VERIFY_CONFIGS_Q180 OK')

main()
