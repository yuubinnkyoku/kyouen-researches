"""Library: lattice points on x^2+y^2=m^2, coset B (x=0 mod 4, m odd), W/D spans.

Definitions follow K2615/K2572:
  W(X) = min over 5-subsets Q of max(range_x(Q), range_y(Q))
  D(X) = min over 5-subsets Q of max(range(x-y)(Q), range(x+y)(Q))
  failure <=> W == D
For m odd, circle points split into B = {x=0 mod 4, y odd} and A = {x odd, y=0 mod 4}.
"""
from math import isqrt

def spf_sieve(n):
    spf = list(range(n + 1))
    for i in range(2, isqrt(n) + 1):
        if spf[i] == i:
            step = i
            for j in range(i * i, n + 1, step):
                if spf[j] == j:
                    spf[j] = i
    return spf

def factor(m, spf):
    f = {}
    while m > 1:
        p = spf[m]
        c = 0
        while m % p == 0:
            m //= p
            c += 1
        f[p] = c
    return f

_gauss_cache = {}
def gauss_pair(p):
    """p prime ≡ 1 mod 4 -> (a, b) with a^2+b^2=p, a odd, b even."""
    if p in _gauss_cache:
        return _gauss_cache[p]
    a0 = isqrt(p)
    res = None
    for a in range(a0, 0, -1):
        b2 = p - a * a
        b = isqrt(b2)
        if b * b == b2:
            if a % 2 == 1:
                res = (a, b)
                break
            else:
                res = (b, a)
                break
    _gauss_cache[p] = res
    return res

def gmul(z1, z2):
    a, b = z1
    c, d = z2
    return (a * c - b * d, a * d + b * c)

def circle_points(m, spf):
    """All integer (x,y) with x^2+y^2=m^2. m >= 1."""
    f = factor(m, spf)
    divs = [(1, 0)]
    for p, e in f.items():
        if p % 4 == 3:
            real = p ** e
            divs = [(g[0] * real, g[1] * real) for g in divs]
        else:  # p % 4 == 1 (p=2 impossible for odd m; handle anyway)
            if p == 2:
                # 2 = (1+i)(1-i); for odd m exponent 0
                continue
            a, b = gauss_pair(p)
            pi = (a, b)
            pib = (a, -b)
            # powers of pi: 0..2e ; need pi^al * pib^(2e-al)
            pw = [(1, 0)]
            for _ in range(2 * e):
                pw.append(gmul(pw[-1], pi))
            pwb = [(1, 0)]
            for _ in range(2 * e):
                pwb.append(gmul(pwb[-1], pib))
            nd = []
            for g in divs:
                for al in range(2 * e + 1):
                    nd.append(gmul(gmul(g, pw[al]), pwb[2 * e - al]))
            divs = nd
    pts = set()
    for (a, b) in divs:
        for (x, y) in ((a, b), (-a, -b), (-b, a), (b, -a)):
            pts.add((x, y))
    return sorted(pts)

def coset_B(m, spf):
    """B = {(x,y) on circle, x = 0 mod 4} (m odd -> y odd automatically)."""
    return [(x, y) for (x, y) in circle_points(m, spf) if x % 4 == 0]

def _feasible(pts_sorted, s, k):
    """Is there an axis-aligned s x s square containing >= k points?"""
    n = len(pts_sorted)
    for i in range(n):
        x0 = pts_sorted[i][0]
        j = i
        ys = []
        while j < n and pts_sorted[j][0] <= x0 + s:
            ys.append(pts_sorted[j][1])
            j += 1
        if len(ys) >= k:
            ys.sort()
            lo = 0
            for hi in range(len(ys)):
                while ys[hi] - ys[lo] > s:
                    lo += 1
                if hi - lo + 1 >= k:
                    return True
    return False

def min_span(pts, k=5):
    """min over k-subsets of max(range_x, range_y); None if len(pts)<k."""
    n = len(pts)
    if n < k:
        return None
    cand = set()
    for i in range(n):
        xi, yi = pts[i]
        for j in range(i + 1, n):
            dx = abs(xi - pts[j][0])
            dy = abs(yi - pts[j][1])
            cand.add(dx if dx >= dy else dy)
    cand = sorted(cand)
    pts_sorted = sorted(pts)
    lo, hi = 0, len(cand) - 1
    # candidate 0 (identical points impossible; min candidate >= 1) but keep general
    while lo < hi:
        mid = (lo + hi) // 2
        if _feasible(pts_sorted, cand[mid], k):
            hi = mid
        else:
            lo = mid + 1
    return cand[lo]

def spans(pts):
    """Return (W, D) for the set pts (k=5)."""
    W = min_span(pts, 5)
    tp = [(x - y, x + y) for (x, y) in pts]
    D = min_span(tp, 5)
    return W, D

def brute_spans(pts):
    """Independent brute-force W, D via C(n,5) enumeration (for cross-check)."""
    from itertools import combinations
    bestW = None
    bestD = None
    for Q in combinations(pts, 5):
        xs = [p[0] for p in Q]
        ys = [p[1] for p in Q]
        sp = max(xs) - min(xs)
        sp2 = max(ys) - min(ys)
        s = sp if sp >= sp2 else sp2
        if bestW is None or s < bestW:
            bestW = s
        us = [p[0] - p[1] for p in Q]
        vs = [p[0] + p[1] for p in Q]
        sp = max(us) - min(us)
        sp2 = max(vs) - min(vs)
        s = sp if sp >= sp2 else sp2
        if bestD is None or s < bestD:
            bestD = s
    return bestW, bestD
