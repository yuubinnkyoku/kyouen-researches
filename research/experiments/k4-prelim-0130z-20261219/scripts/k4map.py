#!/usr/bin/env python3
# k4map.py — k=4 model (m = p^4 u) W/D map over real t (float discovery phase).
#
# Model (Theorem T4a, scale-free polynomial units; class values are B^8 times these):
#   H0 = (t^2+1)^4
#   x1 = 2t(t^2+1)^3,                H1 = (t^2-1)(t^2+1)^3
#   x2 = 4t(t^2-1)(t^2+1)^2,         H2 = (t^2+1)^2(t^4-6t^2+1)
#   x3 = 2t(t^2+1)(3t^4-10t^2+3),    H3 = (t^2+1)(t^2-1)(t^4-14t^2+1)
#   x4 = 8t(t^2-1)(t^4-6t^2+1),      H4 = t^8-28t^6+70t^4-28t^2+1
# Points: columns 0, +-x1..x4, heights H0..H4 (absolute values), 18 points.
# W = min 5-subset axis span, D = min 5-subset span in (x-y, x+y), failure ⟺ D = W.
#
# Speedup: span is invariant under sigma_x (x -> -x) and sigma_y (y -> -y),
# so the brute force runs over orbit-canonical 5-subsets (~1/4 of C(18,5)).
#
# Phase 1: grid scan to locate failure intervals.
# Phase 2: float bisection of each boundary.
# Discovery only: boundaries are certified exactly (Sturm) before any use.

from itertools import combinations
import json, math, sys

def build_reps():
    # index layout: 0:(0,+H0) 1:(0,-H0); i-th rung base=2+4*(i-1):
    #   +0:(+x,+H) +1:(+x,-H) +2:(-x,+H) +3:(-x,-H)
    sx = list(range(18)); sy = list(range(18))
    sx[0] = 0; sx[1] = 1
    sy[0] = 1; sy[1] = 0
    for i in range(4):
        b = 2 + 4*i
        sx[b] = b+2; sx[b+1] = b+3; sx[b+2] = b; sx[b+3] = b+1
        sy[b] = b+1; sy[b+1] = b; sy[b+2] = b+3; sy[b+3] = b+2
    seen = set(); reps = []
    for c in combinations(range(18), 5):
        if c in seen: continue
        orbit = []
        for f in (sx, sy):
            pass
        a = c
        b = tuple(sorted(sx[i] for i in a))
        d = tuple(sorted(sy[i] for i in a))
        e = tuple(sorted(sx[i] for i in d))
        for o in (a, b, d, e):
            seen.add(o)
        reps.append(c)
    return reps

REPS = build_reps()

def model_vals(t):
    t2 = t*t; t4 = t2*t2; t8 = t4*t4
    tp1 = t2 + 1.0
    H0 = tp1*tp1*tp1*tp1
    x1 = 2.0*t*tp1*tp1*tp1
    H1 = (t2-1.0)*tp1*tp1*tp1
    x2 = 4.0*t*(t2-1.0)*tp1*tp1
    H2 = tp1*tp1*(t4-6.0*t2+1.0)
    x3 = 2.0*t*tp1*(3.0*t4-10.0*t2+3.0)
    H3 = tp1*(t2-1.0)*(t4-14.0*t2+1.0)
    x4 = 8.0*t*(t2-1.0)*(t4-6.0*t2+1.0)
    H4 = t8 - 28.0*t4*t2 + 70.0*t4 - 28.0*t2 + 1.0
    xs = [abs(v) for v in (x1, x2, x3, x4)]
    Hs = [abs(v) for v in (H1, H2, H3, H4)]
    return xs, [H0] + Hs

def pts_of(t):
    xs, Hs = model_vals(t)
    P = [(0.0, Hs[0]), (0.0, -Hs[0])]
    for i in range(4):
        x = xs[i]; H = Hs[i+1]
        P.append((x, H)); P.append((x, -H)); P.append((-x, H)); P.append((-x, -H))
    return P, xs, Hs

def brute(P, reps):
    xs = [p[0] for p in P]; ys = [p[1] for p in P]
    best = None; bw = None
    for r in reps:
        i0, i1, i2, i3, i4 = r
        a = xs[i0]; b = xs[i1]; c = xs[i2]; d = xs[i3]; e = xs[i4]
        xr = a if a > b else b
        if c > xr: xr = c
        if d > xr: xr = d
        if e > xr: xr = e
        m = a if a < b else b
        if c < m: m = c
        if d < m: m = d
        if e < m: m = e
        xr -= m
        a = ys[i0]; b = ys[i1]; c = ys[i2]; d = ys[i3]; e = ys[i4]
        yr = a if a > b else b
        if c > yr: yr = c
        if d > yr: yr = d
        if e > yr: yr = e
        m = a if a < b else b
        if c < m: m = c
        if d < m: m = d
        if e < m: m = e
        yr -= m
        v = xr if xr > yr else yr
        if best is None or v < best:
            best = v; bw = r
    return best, bw

def WD(t):
    P, xs, Hs = pts_of(t)
    W, bw = brute(P, REPS)
    R = [(p[0]-p[1], p[0]+p[1]) for p in P]
    D, dw = brute(R, REPS)
    return W, D, bw, dw, P, xs, Hs

def isfail(t):
    W, D, bw, dw, P, xs, Hs = WD(t)
    return (D - W) <= 1e-9 * max(1.0, W)

def main():
    print("canonical reps:", len(REPS))
    # Phase 1: grid scan
    t = 1.0002
    ivs = []
    infail = False; s = None
    n = 0
    while t <= 30.0:
        f = isfail(t)
        if f and not infail: infail = True; s = t
        if not f and infail:
            infail = False; ivs.append((s, t))
        t += 1e-3 if t < 3.0 else 5e-3
        n += 1
    if infail: ivs.append((s, 30.0))
    print("grid points:", n)
    print("failure intervals (float, grid resolution):")
    for a, b in ivs:
        print("  (%.6f, %.6f)" % (a, b))
    # Phase 2: bisection of boundaries
    exact = []
    for (a, b) in ivs:
        lo = a; hi = a - 1e-3 if False else a
        # lower boundary: between a-1e-3 (fail? unknown) and a
        # bisect lower
        l0, h0 = a - 2e-3, a
        for _ in range(60):
            m = 0.5*(l0+h0)
            if isfail(m): h0 = m
            else: l0 = m
        l1, h1 = b, b + 2e-3
        for _ in range(60):
            m = 0.5*(l1+h1)
            if isfail(m): l1 = m
            else: h1 = m
        exact.append((h0, l1))
    print("bisected failure intervals:")
    for a, b in exact:
        print("  (%.12f, %.12f)" % (a, b))
    json.dump({"grid_ivs": ivs, "bisected": exact}, open("k4map-ivs.json", "w"))
    print("K4MAP OK")

if __name__ == "__main__":
    main()
