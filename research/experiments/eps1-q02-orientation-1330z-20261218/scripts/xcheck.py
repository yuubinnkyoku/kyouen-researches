#!/usr/bin/env python3
"""xcheck.py â independent Python re-implementation for the q0=2 orientation session.

Written from the definitions only (no code reuse from the JS kit):
  C_m = {(x,y) in Z^2 : x^2 + y^2 = m^2}, m odd
  A = {p in C_m : x odd}  (type d),  B = {p in C_m : x even}  (type c)
  W(X) = min over 5-subsets Q of X of max(range_x(Q), range_y(Q))
  D(X) = W(T(X)),  T(x,y) = (x-y, x+y)
  failure(X) :<=> W(X) == D(X)

Cross-checks against the JS outputs:
  1. m <= 1000: all classes recomputed; compare (W,D,fail) with ext-100000.json
     (allClasses non-failures + failures); check transpose symmetry W(A)=W(B).
  2. census-q02-failures.json (130 records): W_z == 2*W_p, D_z == 2*d_p, failure.
  3. every failing pair with m <= 20000 from ext-100000.json: recompute, confirm
     failure, W match, and theorem prediction W % 8 == 0.
  4. W % 4 == 2 non-failure classes m <= 2000: recompute gap D - W, compare with
     ext-100000.json allClasses, and record min gap.
"""

import json
import math
import sys
from itertools import combinations

errors = []
counters = {}


def err(msg):
    errors.append(msg)


def circle_points(m):
    """Scan y (not x) for independence from the JS kit."""
    m2 = m * m
    pts = []
    for y in range(0, m + 1):
        r = m2 - y * y
        x = math.isqrt(r)
        if x * x == r:
            pts.append((x, y))
            if y > 0:
                pts.append((x, -y))
            if x > 0:
                pts.append((-x, y))
                if y > 0:
                    pts.append((-x, -y))
    return pts


def span_w_brute(pts):
    n = len(pts)
    if n < 5:
        return -1
    best = None
    for comb in combinations(range(n), 5):
        xs = [pts[i][0] for i in comb]
        ys = [pts[i][1] for i in comb]
        s = max(max(xs) - min(xs), max(ys) - min(ys))
        if best is None or s < best:
            best = s
    return best


def span_w(pts):
    """Exact minimal square side holding >= 5 points.

    Different formulation from the JS kit: enumerate candidate widths as the
    sorted set of |dx| and |dy| differences (the optimum is such a difference),
    then take the smallest candidate that admits 5 points in a w x w square
    via a sort-and-two-pointer scan.
    """
    n = len(pts)
    if n < 5:
        return -1
    by_x = sorted(pts)
    cands = sorted({abs(a[0] - b[0]) for a in pts for b in pts} |
                   {abs(a[1] - b[1]) for a in pts for b in pts})
    cands = [c for c in cands if c >= 0]

    def fits(w):
        j = 0
        # window over x-sorted points with x-range <= w
        for i in range(n):
            x0 = by_x[i][0]
            if i > 0 and by_x[i - 1][0] == x0:
                continue  # same window start, already tested
            win = []
            j = i
            while j < n and by_x[j][0] - x0 <= w:
                win.append(by_x[j][1])
                j += 1
            if len(win) < 5:
                if j == n:
                    break
                continue
            win.sort()
            lo = 0
            for hi in range(len(win)):
                while win[hi] - win[lo] > w:
                    lo += 1
                if hi - lo + 1 >= 5:
                    return True
        return False

    for w in cands:
        if fits(w):
            return w
    return None


def cosets(m):
    pts = circle_points(m)
    A = [p for p in pts if p[0] % 2 == 1]
    B = [p for p in pts if p[0] % 2 == 0]
    return A, B


def T(S):
    return [(p[0] - p[1], p[0] + p[1]) for p in S]


def main():
    ext = json.load(open('ext-100000.json'))
    # index of published B-class values for m <= 100000
    pub = {}
    for m, sz, wb, db in ext['allClasses']:
        pub[m] = (sz, wb, db, False)
    for f in ext['failures']:
        pub[f['m']] = (f['size'], f['WB'], f['DB'], True)

    # ---- 1. m <= 1000 all classes ----
    checked = 0
    for m in range(1, 1001, 2):
        A, B = cosets(m)
        if len(A) < 5 or len(A) != len(B):
            continue
        if m not in pub:
            err(f'm={m}: JS kit has no record (split mismatch)')
            continue
        WB, DB = span_w(B), span_w(T(B))
        WA, DA = span_w(A), span_w(T(A))
        if WA != WB or DA != DB:
            err(f'm={m}: transpose asymmetry W(A)={WA} W(B)={WB}')
        failB = WB == DB
        sz, wb, db, fail = pub[m]
        if len(B) != sz:
            err(f'm={m}: size {len(B)} != {sz}')
        if WB != wb or DB != db:
            err(f'm={m}: (W,D)=({WB},{DB}) != JS ({wb},{db})')
        if failB != fail:
            err(f'm={m}: failure {failB} != JS {fail}')
        # brute-force agreement for small classes
        if len(B) <= 22:
            if span_w_brute(B) != WB:
                err(f'm={m}: brute W(B) mismatch')
            if span_w_brute(T(B)) != DB:
                err(f'm={m}: brute D(B) mismatch')
        checked += 1
    counters['classes_m1000'] = checked

    # ---- 2. census records ----
    census = json.load(open('census-q02-failures.json'))['failures']
    cc = 0
    for m, typ, size, Wp, dp in census:
        A, B = cosets(m)
        S = B if typ == 'c' else A
        if len(S) != size:
            err(f'census m={m} type={typ}: size {len(S)} != {size}')
            continue
        W, D = span_w(S), span_w(T(S))
        if W != 2 * Wp:
            err(f'census m={m} type={typ}: W_z {W} != 2*{Wp}')
        if D != 2 * dp:
            err(f'census m={m} type={typ}: D_z {D} != 2*{dp}')
        if W != D:
            err(f'census m={m} type={typ}: recomputed non-failure')
        cc += 1
    counters['census_checked'] = cc

    # ---- 3. failing pairs m <= 20000 ----
    fc = 0
    for f in ext['failures']:
        m = f['m']
        if m > 20000:
            continue
        A, B = cosets(m)
        WB, DB = span_w(B), span_w(T(B))
        WA, DA = span_w(A), span_w(T(A))
        if WB != DB or WA != DA:
            err(f'm={m}: recomputed non-failure (JS says failure)')
        if WB != f['WB'] or DB != f['DB']:
            err(f'm={m}: (W,D)=({WB},{DB}) != JS ({f["WB"]},{f["DB"]})')
        if WB % 8 != 0:
            err(f'm={m}: W % 8 = {WB % 8} != 0 (theorem violation)')
        fc += 1
    counters['failpairs_m20000'] = fc

    # ---- 4. W == 2 mod 4 non-failure classes m <= 2000: gap census ----
    gaps = []
    for m in range(1, 2001, 2):
        if m not in pub or pub[m][3]:
            continue
        sz, wb, db, _ = pub[m]
        if wb % 4 != 2:
            continue
        A, B = cosets(m)
        WB, DB = span_w(B), span_w(T(B))
        if WB != wb or DB != db:
            err(f'gap m={m}: (W,D)=({WB},{DB}) != JS ({wb},{db})')
        if WB == DB:
            err(f'gap m={m}: JS non-failure but recomputed failure')
        gaps.append((m, DB - WB))
    counters['w2_gap_classes_m2000'] = len(gaps)
    if gaps:
        counters['w2_min_gap_m2000'] = min(g for _, g in gaps)

    report = {'ok': len(errors) == 0, 'counters': counters, 'errors': errors[:50]}
    print(json.dumps(report, indent=1))


if __name__ == '__main__':
    main()
