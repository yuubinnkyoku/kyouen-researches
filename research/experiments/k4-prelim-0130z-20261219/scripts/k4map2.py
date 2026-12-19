#!/usr/bin/env python3
# k4map2.py — refined boundaries + winner structure near boundaries (float discovery).
from k4map import WD, isfail, model_vals, pts_of, REPS
import json

def bisect(lo, hi, flo):
    # flo(t) True on lo side. Returns boundary (float) with ~1e-13 resolution.
    for _ in range(50):
        m = 0.5*(lo+hi)
        if flo(m): lo = m
        else: hi = m
    return lo, hi

def show(t, tag):
    W, D, bw, dw, P, xs, Hs = WD(t)
    def colname(c):
        c = abs(c)
        if c < 1e-9 * max(1.0, xs[3]): return "0"
        for i in range(4):
            if abs(c - xs[i]) < 1e-9 * max(1.0, xs[3]): return "x%d" % (i+1)
        return "?"
    wcols = [colname(P[i][0]) for i in bw]
    dcols = [colname(P[i][0]) for i in dw]
    print("%s t=%.9f W=%.10g D=%.10g gap=%.6g fail=%s" % (tag, t, W, D, D-W, abs(D-W) < 1e-9*max(1,W)))
    print("   W-winner cols:", sorted(wcols), " subset:", [tuple(round(v,6) for v in P[i]) for i in bw])
    print("   D-winner cols:", sorted(dcols))

def main():
    # refined boundaries
    # interval 1: (1, b1); upper boundary in (last_fail, first_nonfail)
    l, h = 1.1392 - 1e-3, 1.1392 + 1e-3
    lo, hi = bisect(l, h, isfail)  # isfail True below boundary
    b1 = 0.5*(lo+hi)
    print("beta4 (interval-1 upper boundary) = %.15f  zone (%.15f, %.15f)" % (b1, lo, hi))
    # interval 2: lower boundary
    l, h = 2.0395 - 1e-3, 2.0395 + 1e-3
    lo, hi = bisect(l, h, lambda t: not isfail(t))  # nonfail below
    g4 = 0.5*(lo+hi)
    print("gamma4 (interval-2 lower boundary) = %.15f  zone (%.15f, %.15f)" % (g4, lo, hi))
    # interval 2: upper boundary
    l, h = 2.1362 - 1e-3, 2.1362 + 1e-3
    lo, hi = bisect(l, h, isfail)
    d4 = 0.5*(lo+hi)
    print("delta4 (interval-2 upper boundary) = %.15f  zone (%.15f, %.15f)" % (d4, lo, hi))
    json.dump(dict(b1=b1, g4=g4, d4=d4), open("k4map-bounds.json", "w"))

    print()
    print("=== winner structure ===")
    for t in [1.0001, 1.01, 1.05, 1.10, 1.135, 1.139, 1.1395, 1.15, 1.2, 1.5, 1.9, 2.03, 2.039, 2.04, 2.05, 2.10, 2.13, 2.137, 2.14, 2.2, 3.0, 5.0, 10.0, 30.0]:
        show(t, "  ")
    print()
    print("=== fine scan between/after intervals (narrow-interval check) ===")



if __name__ == "__main__":
    main()
