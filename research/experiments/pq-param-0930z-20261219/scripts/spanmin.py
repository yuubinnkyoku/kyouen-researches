#!/usr/bin/env python3
# spanmin.py — fast exact min-span over 5-subsets (extreme-pair + y-window)
# 2026-12-19 fast lane 0930z session. (Rebuilt after env reset; same algorithm
# as the version validated against brute force during the session.)
#
# span(pts) = min over 5-subsets S of max(xrange(S), yrange(S)).
# Method: W = min over x-extreme pairs (i,j), X_i < X_j, of
#   max(X_j - X_i, minyr(band(i,j), i, j))
# where band(i,j) = points with X_i <= x <= X_j and
#   minyr(band, i, j) = min over 5-subsets of band containing i,j of yrange.
# minyr via y-sorted positions: min over a <= min(p_i,p_j) of
#   y[max(max(p_i,p_j), a+4)] - y[a]   (b = a+4 at least, must cover p_i, p_j).

from itertools import combinations

def span_min(pts):
    """pts: list of (x, y) tuples; returns min span over 5-subsets."""
    n = len(pts)
    order = sorted(range(n), key=lambda k: pts[k][0])
    X = [pts[k][0] for k in order]
    Y = [pts[k][1] for k in order]
    best = None
    for i in range(n):
        xi = X[i]
        for j in range(i + 1, n):
            xj = X[j]
            xr = xj - xi
            band_idx = order[i:j+1]
            b = len(band_idx)
            if b < 5:
                continue
            by = sorted(band_idx, key=lambda k: pts[k][1])
            ypos = {k: p for p, k in enumerate(by)}
            pi = ypos[order[i]]; pj = ypos[order[j]]
            lo_m = pi if pi < pj else pj
            hi_m = pj if pi < pj else pi
            ys = [pts[k][1] for k in by]
            m = None
            for a in range(0, lo_m + 1):
                bb = hi_m if hi_m >= a + 4 else a + 4
                if bb < b:
                    v = ys[bb] - ys[a]
                    if m is None or v < m: m = v
            if m is None:
                continue
            val = xr if xr > m else m
            if best is None or val < best:
                best = val
    return best

def span_min_bruteforce(pts):
    n = len(pts)
    best = None
    for idx in combinations(range(n), 5):
        xs = [pts[i][0] for i in idx]; ys = [pts[i][1] for i in idx]
        v = max(max(xs)-min(xs), max(ys)-min(ys))
        if best is None or v < best: best = v
    return best

def WD(pts):
    """(W, D) with D on rotated coords (x-y, x+y)."""
    W = span_min(pts)
    rot = [(x - y, x + y) for (x, y) in pts]
    D = span_min(rot)
    return W, D

if __name__ == "__main__":
    import random
    random.seed(12345)
    bad = 0
    for trial in range(300):
        n = random.randint(10, 18)
        pts = [(random.randint(-50, 50), random.randint(-50, 50)) for _ in range(n)]
        pts = list(set(pts))
        if len(pts) < 10:
            continue
        a = span_min(pts); b = span_min_bruteforce(pts)
        if a != b:
            bad += 1
            print("MISMATCH", pts, a, b)
    # degenerate: many identical x
    for trial in range(60):
        pts = [(trial % 3, random.randint(-20, 20)) for _ in range(12)]
        pts = list(set(pts))
        if len(pts) < 5: continue
        a = span_min(pts); b = span_min_bruteforce(pts)
        if a != b:
            bad += 1; print("MISMATCH-DEG", pts, a, b)
    print("SPANMIN SELF-TEST: %s" % ("OK" if bad == 0 else "FAIL %d" % bad))
    import sys
    sys.exit(0 if bad == 0 else 1)
