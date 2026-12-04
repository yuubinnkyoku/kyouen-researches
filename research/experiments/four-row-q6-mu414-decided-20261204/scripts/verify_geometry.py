#!/usr/bin/env python3
# verify_geometry.py — VERBATIM copy of the published verify_mu415.py
# (four-row-q6-mu415-two-deficient-20261204, independent Fraction-exact
# catalog-free witness verifier: safety + maximality from scratch).
from fractions import Fraction
import json, sys, itertools

def det3(a, b, c):
    return (a[0]-c[0])*((b[1]-c[1])) - ((a[1]-c[1]))*(b[0]-c[0])

def det3x3(a):
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
            - a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
            + a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))

def det4(rows):
    d = 0
    for j in range(4):
        minor = [[rows[k][l] for l in range(4) if l != j] for k in range(1, 4)]
        d += ((-1) ** j) * rows[0][j] * det3x3(minor)
    return d

def on_circle(p, q, r, s):
    rows = []
    for u in (p, q, r, s):
        rows.append([u[0]*u[0]+u[1]*u[1], u[0], u[1], 1])
    return det4(rows) == 0

def collinear(p, q, r):
    return det3(p, q, r) == 0

def main():
    if sys.argv[1] == '--inline':
        cfg = json.loads(sys.argv[2])
    else:
        with open(sys.argv[1]) as f:
            cfg = json.load(f)
    m = cfg['m']
    rows = cfg['rows']
    stones = []
    for y, xs in enumerate(rows):
        assert len(xs) == len(set(xs)), 'duplicate stone in row'
        for x in xs:
            assert 0 <= x < m, 'stone off board'
            stones.append((x, y))
    n = len(stones)
    report = {'m': m, 'stones': n, 'row_sizes': [len(r) for r in rows]}
    cap_ok = all(len(r) <= 5 for r in rows)
    report['row_capacity_ok'] = cap_ok
    bad6 = None
    for combo in itertools.combinations(range(n), 6):
        pts = [stones[i] for i in combo]
        per_row = {}
        for p in pts:
            per_row[p[1]] = per_row.get(p[1], 0) + 1
        if max(per_row.values()) > 2:
            continue
        base = None
        for i in range(3):
            for j in range(i+1, 3):
                for k in range(j+1, 3):
                    if not collinear(pts[i], pts[j], pts[k]):
                        base = (pts[i], pts[j], pts[k])
        if base is None:
            for i, j, k in itertools.combinations(range(6), 3):
                if not collinear(pts[i], pts[j], pts[k]):
                    base = (pts[i], pts[j], pts[k])
                    break
        if base is None:
            continue
        if all(on_circle(base[0], base[1], base[2], p) for p in pts):
            bad6 = combo
            break
    report['unsafe_6_cocircular'] = bad6 is not None
    empties = [(x, y) for y in range(4) for x in range(m) if x not in rows[y]]
    blocked = {}
    for (x, y) in empties:
        reason = None
        if len(rows[y]) == 5:
            reason = 'row-full'
        else:
            for combo in itertools.combinations(range(n), 5):
                pts = [stones[i] for i in combo]
                per_row = {}
                for p in pts:
                    per_row[p[1]] = per_row.get(p[1], 0) + 1
                if per_row.get(y, 0) > 1:
                    continue
                if max(per_row.values()) > 2:
                    continue
                base = None
                for i, j, k in itertools.combinations(range(5), 3):
                    if not collinear(pts[i], pts[j], pts[k]):
                        base = (pts[i], pts[j], pts[k])
                        break
                if base is None:
                    continue
                if all(on_circle(base[0], base[1], base[2], p) for p in pts) and \
                   on_circle(base[0], base[1], base[2], (x, y)):
                    reason = 'circle'
                    break
        blocked[f'{x},{y}'] = reason
    all_blocked = all(v is not None for v in blocked.values())
    report['empty_cells'] = len(empties)
    report['all_blocked'] = all_blocked
    unblocked = [k for k, v in blocked.items() if v is None]
    report['unblocked'] = unblocked
    ok = cap_ok and bad6 is None and all_blocked
    report['VERDICT'] = 'PASS' if ok else 'FAIL'
    print(json.dumps(report, indent=1))
    sys.exit(0 if ok else 1)

main()
