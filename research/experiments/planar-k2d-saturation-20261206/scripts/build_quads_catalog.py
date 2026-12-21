#!/usr/bin/env python3
# build_quads_catalog.py — build the complete forbidden-quad catalog for the
# a x m plane grid {0..a-1} x {0..m-1} (kyouen criterion: 4 distinct points on
# one circle OR on one line). Integer-exact arithmetic (values are small;
# all intermediate products stay far below 2^53).
# Output: JSON list of quads, each quad = [p1,p2,p3,p4] with point id = x + a*y.
# Usage: python3 build_quads_catalog.py <a> <m> <out.json>
import json, sys, itertools, math

def build(a, m):
    N = a * m
    pts = [(x, y) for y in range(m) for x in range(a)]
    def collinear(i, j, k):
        (x1, y1), (x2, y2), (x3, y3) = pts[i], pts[j], pts[k]
        return (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1) == 0
    def concyclic(i, j, k, p):
        (x1, y1), (x2, y2), (x3, y3), (x4, y4) = pts[i], pts[j], pts[k], pts[p]
        a11 = 2 * (x2 - x1); a12 = 2 * (y2 - y1)
        a21 = 2 * (x3 - x1); a22 = 2 * (y3 - y1)
        b1 = (x2 * x2 + y2 * y2) - (x1 * x1 + y1 * y1)
        b2 = (x3 * x3 + y3 * y3) - (x1 * x1 + y1 * y1)
        det = a11 * a22 - a12 * a21
        if det == 0:
            return False
        nx = b1 * a22 - b2 * a12
        ny = a11 * b2 - a21 * b1
        D = det * det
        return ((x4 * x4 + y4 * y4) - (x1 * x1 + y1 * y1)) * D \
            - 2 * nx * (x4 - x1) * det - 2 * ny * (y4 - y1) * det == 0
    sets = {}
    for i, j, k in itertools.combinations(range(N), 3):
        if collinear(i, j, k):
            continue
        ids = [i, j, k] + [p for p in range(N) if p not in (i, j, k) and concyclic(i, j, k, p)]
        if len(ids) >= 4:
            ids.sort()
            sets['c' + ','.join(map(str, ids))] = ids
    for i, j in itertools.combinations(range(N), 2):
        dx, dy = pts[j][0] - pts[i][0], pts[j][1] - pts[i][1]
        g = math.gcd(abs(dx), abs(dy)) or 1
        dx //= g; dy //= g
        ids = []
        t = 0
        while True:
            x, y = pts[i][0] + t * dx, pts[i][1] + t * dy
            if not (0 <= x < a and 0 <= y < m):
                break
            ids.append(x + a * y); t += 1
        t = -1
        while True:
            x, y = pts[i][0] + t * dx, pts[i][1] + t * dy
            if not (0 <= x < a and 0 <= y < m):
                break
            ids.append(x + a * y); t -= 1
        if len(ids) >= 4:
            ids.sort()
            sets['l' + ','.join(map(str, ids))] = ids
    return [list(c) for ids in sets.values() for c in itertools.combinations(ids, 4)]

if __name__ == '__main__':
    a, m = int(sys.argv[1]), int(sys.argv[2])
    q = build(a, m)
    json.dump(q, open(sys.argv[3], 'w'))
    print(f'{a}x{m}: {len(q)} quads -> {sys.argv[3]}')
