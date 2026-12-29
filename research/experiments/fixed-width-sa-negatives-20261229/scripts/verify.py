#!/usr/bin/env python3
"""Independent verifier for fixed-width q-point witness positions (kyouen-researches).

Deliberately uses a DIFFERENT algebraic route from the Node engine.js:
- Circles: circumcenter (X, Y) and R^2 as exact rationals via perpendicular-bisector
  2x2 solve, canonical key (a, b, c, n) with X=a/n, Y=b/n, R^2=c/n, gcd=1, n>0.
  Membership test in pure integers: n^2(px^2+py^2) - 2n(a*px + b*py) + a^2 + b^2 == c*n.
- Lines: direction-reduced (dx, dy) with sign convention, key (-dy, dx, c).
  Membership: a*px + b*py + c == 0.

Checks a candidate witness (stones on w x m board, parameter q):
  safety     : every circle/line with >= q lattice points carries <= q-1 stones
  maximality : every empty cell lies on some >= q-point curve with exactly q-1 stones
  rows       : per-row stone counts
  E          : number of unblocked (playable-safely) empty cells; 0 iff maximal
"""
import json
import sys
from math import gcd


def circle_key(p1, p2, p3):
    x1, y1 = p1; x2, y2 = p2; x3, y3 = p3
    s1 = x1 * x1 + y1 * y1
    s2 = x2 * x2 + y2 * y2
    s3 = x3 * x3 + y3 * y3
    A11, A12 = 2 * (x2 - x1), 2 * (y2 - y1)
    A21, A22 = 2 * (x3 - x1), 2 * (y3 - y1)
    det = A11 * A22 - A12 * A21
    if det == 0:
        return None  # collinear
    b1, b2 = s2 - s1, s3 - s1
    numX = b1 * A22 - b2 * A12
    numY = A11 * b2 - A21 * b1
    dx1 = det * x1 - numX
    dy1 = det * y1 - numY
    numR2 = dx1 * dx1 + dy1 * dy1
    n = det * det
    a = numX * det
    b = numY * det
    c = numR2
    if n < 0:
        n, a, b, c = -n, -a, -b, -c
    g = gcd(gcd(gcd(abs(a), abs(b)), abs(c)), n) or 1
    return (a // g, b // g, c // g, n // g)


def line_key(p1, p2):
    x1, y1 = p1; x2, y2 = p2
    dx, dy = x2 - x1, y2 - y1
    if dx == 0 and dy == 0:
        return None
    g = gcd(abs(dx), abs(dy)) or 1
    dx //= g; dy //= g
    if dy < 0 or (dy == 0 and dx < 0):
        dx, dy = -dx, -dy
    return (-dy, dx, dy * x1 - dx * y1)


def census(w, m, min_pts):
    pts = [(x, y) for y in range(w) for x in range(m)]
    n = len(pts)
    circles = {}
    lines = {}
    for i in range(n):
        for j in range(i + 1, n):
            k = line_key(pts[i], pts[j])
            if k is not None:
                lines.setdefault(k, set()).update((i, j))
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                ck = circle_key(pts[i], pts[j], pts[k])
                if ck is not None:
                    circles.setdefault(ck, set()).update((i, j, k))
    curves = []
    for key, idx in circles.items():
        if len(idx) >= min_pts:
            curves.append(('circle', key, sorted(idx)))
    for key, idx in lines.items():
        if len(idx) >= min_pts:
            curves.append(('line', key, sorted(idx)))
    return pts, curves


def on_curve(kind, key, p):
    x, y = p
    if kind == 'line':
        a, b, c = key
        return a * x + b * y + c == 0
    else:
        a, b, c, n = key
        return n * n * (x * x + y * y) - 2 * n * (a * x + b * y) + a * a + b * b == c * n


def verify(w, m, q, stones, verbose=True):
    pts, curves = census(w, m, q)
    stone_set = set(tuple(s) for s in stones)
    idx_of = {p: i for i, p in enumerate(pts)}
    stone_idx = set(idx_of[s] for s in stone_set)
    max_on = 0
    for kind, key, members in curves:
        cnt = sum(1 for i in members if i in stone_idx)
        if cnt > max_on:
            max_on = cnt
        if cnt >= q:
            return {'pass': False, 'reason': f'unsafe: {kind} {key} has {cnt} stones',
                'nCurves': len(curves)}
    unblocked = []
    for i, p in enumerate(pts):
        if i in stone_idx:
            continue
        blocked = False
        for kind, key, members in curves:
            cnt = 0
            for j in members:
                if j in stone_idx:
                    cnt += 1
            if cnt == q - 1 and i in members:
                blocked = True
                break
        if not blocked:
            unblocked.append(p)
    rows = [0] * w
    for x, y in stone_set:
        rows[y] += 1
    result = {
        'pass': max_on <= q - 1 and not unblocked,
        'nCurves': len(curves),
        'maxOnCurve': max_on,
        'rows': rows,
        'nStones': len(stone_set),
        'unblocked': unblocked,
    }
    if verbose:
        print(json.dumps(result, default=list))
    return result


if __name__ == '__main__':
    path = sys.argv[1]
    with open(path) as f:
        d = json.load(f)
    verify(d['w'], d['m'], d['q'], d['stones'])

