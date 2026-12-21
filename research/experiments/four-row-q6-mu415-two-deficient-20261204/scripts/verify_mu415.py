#!/usr/bin/env python3
# verify_mu415.py — INDEPENDENT from-scratch verifier (Fraction-exact, no circle catalog).
# Given a 4 x m stone configuration (rows of x-coordinates), checks:
#   (1) row sizes and the claimed total;
#   (2) SAFETY: no 6 stones cocircular and no 6 collinear
#       (rows: direct count; other lines: a line meets 4 rows in <= 4 points, so
#        only horizontal rows can carry 6; circles: every 6-subset of stones
#        tested with the exact cocircularity determinant);
#   (3) MAXIMALITY: every empty cell, if a stone were added, would create a
#       violation: 6-in-row (row already full) or a circle with 5 stones through
#       the cell (checked by: for each 5-subset of stones, compute the circle
#       through them when it exists, and test the cell for membership; plus
#       collinear 5-subsets with the cell making 6 on a row).
# Usage: python3 verify_mu415.py <json-file>   (file: {"m":..,"rows":[[..],..]})
# or     python3 verify_mu415.py --inline '<json>'
from fractions import Fraction
import json, sys, itertools

def det3(a, b, c):
    return (a[0]-c[0])*((b[1]-c[1])) - ((a[1]-c[1]))*(b[0]-c[0])

def det3x3(a):
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
            - a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
            + a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))

def det4(rows):
    # exact integer 4x4 determinant, Laplace expansion along row 0
    d = 0
    for j in range(4):
        minor = [[rows[k][l] for l in range(4) if l != j] for k in range(1, 4)]
        d += ((-1) ** j) * rows[0][j] * det3x3(minor)
    return d

def on_circle(p, q, r, s):
    # exact test: is s on the circle through non-collinear p,q,r ?
    # |x^2+y^2  x  y  1| for p,q,r,s has zero determinant iff cocircular (or collinear).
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
    # (1) row capacity: <=5 per row
    cap_ok = all(len(r) <= 5 for r in rows)
    report['row_capacity_ok'] = cap_ok
    # (2) safety: no 6 cocircular among stones; rows already <=5 so no 6-collinear row
    bad6 = None
    for combo in itertools.combinations(range(n), 6):
        pts = [stones[i] for i in combo]
        # quick pre-filter: 6 points on a circle must span <=2 per row
        per_row = {}
        for p in pts:
            per_row[p[1]] = per_row.get(p[1], 0) + 1
        if max(per_row.values()) > 2:
            continue
        # find 3 non-collinear among pts; if all collinear -> horizontal row only (excluded by cap)
        base = None
        for i in range(3):
            for j in range(i+1, 3):
                for k in range(j+1, 3):
                    if not collinear(pts[i], pts[j], pts[k]):
                        base = (pts[i], pts[j], pts[k])
        if base is None:
            # need a non-collinear triple anywhere among the 6
            for i, j, k in itertools.combinations(range(6), 3):
                if not collinear(pts[i], pts[j], pts[k]):
                    base = (pts[i], pts[j], pts[k])
                    break
        if base is None:
            continue  # 6 collinear non-horizontal impossible on 4 rows (<=4/line)
        if all(on_circle(base[0], base[1], base[2], p) for p in pts):
            bad6 = combo
            break
    report['unsafe_6_cocircular'] = bad6 is not None
    # (3) maximality
    empties = [(x, y) for y in range(4) for x in range(m) if x not in rows[y]]
    blocked = {}
    for (x, y) in empties:
        reason = None
        if len(rows[y]) == 5:
            reason = 'row-full'
        else:
            # circle through (x,y) with 5 stones: pick 5-subsets, compute circle
            for combo in itertools.combinations(range(n), 5):
                pts = [stones[i] for i in combo]
                per_row = {}
                for p in pts:
                    per_row[p[1]] = per_row.get(p[1], 0) + 1
                if per_row.get(y, 0) > 1:   # circle meets row y in <=2 incl. the cell
                    continue
                if max(per_row.values()) > 2:
                    continue
                # find non-collinear triple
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
