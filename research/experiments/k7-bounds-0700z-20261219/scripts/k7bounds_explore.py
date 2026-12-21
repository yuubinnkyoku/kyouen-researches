#!/usr/bin/env python3
"""k7bounds step 1b: proper candidate tables (sorted), binding decomposition.

For each of the 6 C7 boundaries: at t*-eps (inside/outside) and t*+eps,
list the top candidates per frame with (cand, pair, binding, span, win),
plus 2|x_r| values, to identify the crossing polynomial of each boundary.
"""
import json
from k7prelim import PXp, PYp, pev, WD_core

def rung_label(i):
    if i < 2: return "r0%s" % ("p" if i == 0 else "m")
    r = (i - 2) // 4 + 1
    q = (i - 2) % 4
    sx = "+" if q in (0, 1) else "-"
    sy = "+" if q in (0, 2) else "-"
    return "r%d(%s%s)" % (r, sx, sy)

def cand_list(A, Bv):
    """Sorted-by-A candidate enumeration with binding decomposition."""
    n = len(A)
    ia = sorted(range(n), key=lambda i: A[i])
    ib = sorted(range(n), key=lambda i: Bv[i])
    out = []
    for a1 in range(n - 1):
        pa = ia[a1]
        for b1 in range(a1 + 1, n):
            pb = ia[b1]
            span = A[pb] - A[pa]
            lo, hi = A[pa], A[pb]
            band = [p for p in ib if lo <= A[p] <= hi]
            if len(band) < 5:
                continue
            bb = None; bw = None
            for w in range(len(band) - 4):
                vv = Bv[band[w + 4]] - Bv[band[w]]
                if bb is None or vv < bb:
                    bb = vv; bw = w
                    if bb <= span:
                        break
            cand = span if bb <= span else bb
            if bb <= span:
                out.append((cand, pa, pb, "span", span, None, (band[bw], band[bw+4]) if bw is not None else None))
            else:
                out.append((cand, pa, pb, "win", span, bb, (band[bw], band[bw+4])))
    out.sort(key=lambda x: x[0])
    return out

def frames(t):
    X = [pev(p, t) for p in PXp]
    Y = [pev(p, t) for p in PYp]
    U = [X[i] - Y[i] for i in range(len(X))]
    V = [X[i] + Y[i] for i in range(len(X))]
    return X, Y, U, V

def show(tag, t):
    X, Y, U, V = frames(t)
    cw = cand_list(X, Y)
    cd = cand_list(U, V)
    W = cw[0][0]; D = cd[0][0]
    print("  %s t=%.9f  W=%.6f D=%.6f gap=%.6g" % (tag, t, W, D, D - W))
    for nm, cl in (("W", cw), ("D", cd)):
        print("    %s top4:" % nm)
        for c, pa, pb, bind, span, win, wpr in cl[:4]:
            if bind == "span":
                print("      %.6f %s|%s span=%.6f" % (c, rung_label(pa), rung_label(pb), span))
            else:
                print("      %.6f %s|%s span=%.6f win=%.6f (%s,%s)" % (
                    c, rung_label(pa), rung_label(pb), span, win,
                    rung_label(wpr[0]), rung_label(wpr[1])))

def main():
    d = json.load(open("kit/outputs/k7map.json"))
    for tr in d["transitions"]:
        t = tr["boundary"]
        inside_greater = tr["enter"]  # enter: inside is t > t*
        print("=" * 78)
        print("boundary %s t* = %.15f  (failure for t %s t*)" % (
            "enter" if tr["enter"] else "exit", t, ">" if tr["enter"] else "<"))
        show("t*-e ", t - 1e-7)
        show("t*+e ", t + 1e-7)

if __name__ == "__main__":
    main()
