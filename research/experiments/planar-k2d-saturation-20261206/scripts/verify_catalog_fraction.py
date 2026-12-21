#!/usr/bin/env python3
# verify_catalog_fraction.py — independent exact (Fraction) verification of a
# forbidden-quad catalog, both directions:
#   D1: every catalog quad is truly concyclic or collinear (exact circumcenter);
#   D2: an independent exact enumeration of all forbidden 4-sets equals the catalog.
# Shares no code with build_quads_catalog.py's integer predicates.
# Usage: python3 verify_catalog_fraction.py <a> <m> <catalog.json> <out.json>
import json, sys, itertools, math
from fractions import Fraction

def main():
    a, m = int(sys.argv[1]), int(sys.argv[2])
    catalog = set(map(tuple, json.load(open(sys.argv[3]))))
    N = a * m
    pts = [(x, y) for y in range(m) for x in range(a)]

    def concyclic4_exact(p1, p2, p3, p4):
        (x1, y1), (x2, y2), (x3, y3) = p1, p2, p3
        a11 = 2 * (x2 - x1); a12 = 2 * (y2 - y1)
        a21 = 2 * (x3 - x1); a22 = 2 * (y3 - y1)
        b1 = Fraction(x2 * x2 + y2 * y2 - x1 * x1 - y1 * y1)
        b2 = Fraction(x3 * x3 + y3 * y3 - x1 * x1 - y1 * y1)
        det = Fraction(a11 * a22 - a12 * a21)
        if det == 0:
            return False
        cx = Fraction(b1 * a22 - b2 * a12, 1) / det
        cy = Fraction(a11 * b2 - a21 * b1, 1) / det
        r1 = (x1 - cx) ** 2 + (y1 - cy) ** 2
        r4 = (p4[0] - cx) ** 2 + (p4[1] - cy) ** 2
        return r1 == r4

    def collinear4(p1, p2, p3, p4):
        u = (p2[0] - p1[0], p2[1] - p1[1])
        v = (p3[0] - p1[0], p3[1] - p1[1])
        w = (p4[0] - p1[0], p4[1] - p1[1])
        return u[0] * v[1] - u[1] * v[0] == 0 and u[0] * w[1] - u[1] * w[0] == 0

    def coll3(i, j, k):
        (x1, y1), (x2, y2), (x3, y3) = pts[i], pts[j], pts[k]
        return (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1) == 0

    # D1
    bad = []
    for q in catalog:
        P = [pts[i] for i in q]
        if collinear4(*P):
            continue
        if concyclic4_exact(P[0], P[1], P[2], P[3]):
            continue
        bad.append(list(q))
    # D2
    found = set()
    for i, j, k in itertools.combinations(range(N), 3):
        if coll3(i, j, k):
            continue
        mem = [i, j, k]
        for p in range(N):
            if p in (i, j, k):
                continue
            if concyclic4_exact(pts[i], pts[j], pts[k], pts[p]):
                mem.append(p)
        if len(mem) >= 4:
            for c in itertools.combinations(sorted(mem), 4):
                found.add(c)
    for i, j in itertools.combinations(range(N), 2):
        dx, dy = pts[j][0] - pts[i][0], pts[j][1] - pts[i][1]
        g = math.gcd(abs(dx), abs(dy)) or 1
        dx //= g; dy //= g
        mem = []
        t = 0
        while True:
            x, y = pts[i][0] + t * dx, pts[i][1] + t * dy
            if not (0 <= x < a and 0 <= y < m):
                break
            mem.append(x + a * y); t += 1
        t = -1
        while True:
            x, y = pts[i][0] + t * dx, pts[i][1] + t * dy
            if not (0 <= x < a and 0 <= y < m):
                break
            mem.append(x + a * y); t -= 1
        if len(mem) >= 4:
            for c in itertools.combinations(sorted(mem), 4):
                found.add(c)
    report = {
        'a': a, 'm': m,
        'catalog_size': len(catalog),
        'D1_nonforbidden_in_catalog': len(bad),
        'D2_independent_exact_count': len(found),
        'D2_match': found == catalog,
        'overall_pass': len(bad) == 0 and found == catalog,
    }
    json.dump(report, open(sys.argv[4], 'w'), indent=1)
    print(json.dumps(report))

if __name__ == '__main__':
    main()
