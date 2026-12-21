#!/usr/bin/env python3
# pqedge.py — exact boundary-curve identification for the PQ 2-variable model
# 2026-12-19 fast lane 0930z session (rebuilt after env reset; same algorithm).
#
# Failure region (conjecture C(PQ), see proof.md): two components in the
# (s1,s2) unit square (si = sin(2*phi_i)), symmetric under s1<->s2:
#   * ratio band  (s2/s1 in ~[1/3, 2/3] and mirror), witness pairs (2,4)/(1,4)
#   * corner wedge (near (1,1)), witness pair (3,4)
#
# This script bisects region edges to ~1e-12 and identifies, at each edge
# point, which closed-form expression ties with D (exact equalities):
#   E1 (band low edge, all s1):   2*x4 = x3   <=>  tan(2*phi_max) = 3*tan(2*phi_min)
#   E2 (band high edge, s1 <= s1x): 2*x_min = x_max + x4
#   E3 (band high edge, s1 >= s1x): 2*x_min = x3            (all-+x column competitor)
#   corner edge:                  2*x3 = x_max
# Crossover s1x solves 25*t^4 - 6*t^2 - 15 = 0 (t = tan(2*phi1)), i.e.
#   t^2 = (3 + 8*sqrt(6))/25, s1x = t/sqrt(1+t^2) ~= 0.689017.
# Band tip (killer subset {(x1,h1),(x2,h2),(+-x3,h3),(x4,h4)} overtakes):
#   s1_tip ~= 0.838920650 (numerical).

import sys
from math import sqrt
sys.path.insert(0, ".")
from spanmin import WD

def rungs(s1, s2):
    c1 = sqrt(1 - s1 * s1); c2 = sqrt(1 - s2 * s2)
    return [(0.0, 1.0), (s1, c1), (s2, c2),
            (s1 * c2 + c1 * s2, abs(c1 * c2 - s1 * s2)),
            (abs(s1 * c2 - c1 * s2), c1 * c2 + s1 * s2)]

def points(rg):
    P = []; seen = set()
    for r, (x, h) in enumerate(rg):
        for sx in (1, -1):
            for sy in (1, -1):
                if r == 0 and sx == -1:
                    continue
                p = (sx * x, sy * h)
                if p not in seen:
                    seen.add(p); P.append(p)
    return P

def isfail(s1, s2):
    pts = points(rungs(s1, s2))
    W, D = WD(pts)
    return abs(D - W) < 1e-11

def bisect_edge(s1, lo, hi):
    """lo: fail, hi: not fail. Returns edge to ~2^-80."""
    for _ in range(80):
        mid = (lo + hi) / 2
        if isfail(s1, mid):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2

def band_interval(s1, M=200):
    fails = []
    for k in range(M):
        s2 = s1 * (k + 0.5) / M
        if isfail(s1, s2):
            fails.append(s2)
    return (min(fails), max(fails)) if fails else None

def main():
    lines = []
    P = lambda s: (lines.append(str(s)), print(s, flush=True))

    P("== PQ band edges (s2 < s1 side), exact equality identification ==")
    P("slice   low_edge    tan_ratio(E1=3)  high_edge   2xmin     xmax+x4   x3        eq")
    for s1 in [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50,
               0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.82]:
        iv = band_interval(s1)
        if iv is None:
            P("%.2f  no band" % s1); continue
        lo = bisect_edge(s1, iv[0], iv[0] - s1 / 200)
        hi = bisect_edge(s1, iv[1], min(0.999, iv[1] + s1 / 200))
        c1 = sqrt(1 - s1 * s1); c2 = sqrt(1 - lo * lo)
        tr = (s1 / c1) / (lo / c2)
        (x0, h0), (x1, h1), (x2, h2), (x3, h3), (x4, h4) = rungs(s1, hi)
        xmin = min(x1, x2); xmax = max(x1, x2)
        eq = [n for n, v in [("2xmin", 2 * xmin), ("xmax+x4", xmax + x4),
                             ("x3", x3)] if abs(v - 2 * xmin) < 1e-9]
        P("%.2f  %.9f  %.9f  %.9f  %.9f  %.9f  %.9f  %s"
          % (s1, lo, tr, hi, 2 * xmin, xmax + x4, x3, eq))

    P("")
    P("== crossover check: E2 and E3 meet at s1x, t^2=(3+8*sqrt(6))/25 ==")
    t2 = (3 + 8 * sqrt(6)) / 25
    t = sqrt(t2); s1x = t / sqrt(1 + t2)
    P("s1x = %.9f (band high edge switches E2 -> E3 here)" % s1x)
    # numeric check of the crossover condition 2 - c1 = 2*c1*c2 at s2 = tan(a)/2
    c1x = sqrt(1 - s1x * s1x); s2x = s1x / (2 * c1x)
    c2x = sqrt(1 - s2x * s2x)
    P("check 2-c1 = 2*c1*c2 at (s1x, tan(a)/2): %.12f vs %.12f"
      % (2 - c1x, 2 * c1x * c2x))

    P("")
    P("== band tip (max s1 with band) ==")
    loS, hiS = 0.82, 0.85
    for _ in range(36):
        mid = (loS + hiS) / 2
        if band_interval(mid, M=120) is not None:
            loS = mid
        else:
            hiS = mid
    P("s1_tip = %.9f" % loS)
    P("killer subset at (0.85, 0.49): {(x1,h1),(x2,h2),(+-x3,h3),(x4,h4)}")
    P("  span = max(x3 - min(x1,x2,x4), max(h1,h2,h4) + h3); no rung-0 point.")

    P("")
    P("== corner region edges (s2 > s1, near (1,1)), 2*x3 = x_max check ==")
    P("slice   edge_s2      2*x3       x_max      eq")
    for s1 in [0.87, 0.90, 0.93, 0.96, 0.99]:
        fails = []
        for k in range(80):
            s2 = 0.90 + 0.10 * (k + 0.5) / 80
            if isfail(s1, s2):
                fails.append(s2)
        if not fails:
            P("%.2f  no corner failures" % s1); continue
        edge = bisect_edge(s1, min(fails), min(fails) - 0.00125)
        (x0, h0), (x1, h1), (x2, h2), (x3, h3), (x4, h4) = rungs(s1, edge)
        xmax = max(x1, x2)
        eq = "2x3=xmax" if abs(2 * x3 - xmax) < 1e-9 else "OTHER"
        P("%.2f  %.9f  %.9f  %.9f  %s" % (s1, edge, 2 * x3, xmax, eq))

    with open("outputs/pqedge.log", "w") as f:
        f.write("\n".join(lines) + "\n")
    print("wrote outputs/pqedge.log")

if __name__ == "__main__":
    main()
