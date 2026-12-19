#!/usr/bin/env python3
"""k10bounds_explore: float exploration to identify the crossing structure at
each of the 8 C10 failure-interval boundaries (K2665 k9bounds method).

For each boundary t* (from outputs/k10map.json transitions):
  - inside spot (t* +/- 2e-6, failure side): confirm W = D = 2|x_r| and find r;
  - outside spot: identify the W-winner candidate structure:
      pair-driven  -> x-extreme pair (i, j), value Q = X[j] - X[i];
      window-driven-> 5-window in y within the winning band, value = yspan.
Output: spec lines to hardcode into k10bounds.py (float only; the exact
certification is done by k10bounds.py).
"""
import json
import os
from k10prelim import MP, PXp, PYp, pev, WD_core, xvals_float

HERE = os.path.dirname(os.path.abspath(__file__))


def half_book(A, Bv):
    """WD_core.half with bookkeeping: (R, kind, idx_a, idx_b)."""
    n = len(A)
    ia = sorted(range(n), key=lambda i: A[i])
    ib = sorted(range(n), key=lambda i: Bv[i])
    R = None
    best = None  # (kind, a, b)
    for a1 in range(n - 1):
        pa = ia[a1]
        for b1 in range(a1 + 1, n):
            pb = ia[b1]
            span = A[pb] - A[pa]
            if R is not None and span >= R:
                break
            lo = A[pa]; hi = A[pb]
            band = [p for p in ib if lo <= A[p] <= hi]
            if len(band) < 5:
                continue
            bb = None
            bw = None
            for w in range(len(band) - 4):
                vv = Bv[band[w + 4]] - Bv[band[w]]
                if bb is None or vv < bb:
                    bb = vv
                    bw = (band[w], band[w + 4])
                    if bb <= span:
                        break
            cand = span if bb <= span else bb
            if R is None or cand < R:
                R = cand
                if bb <= span:
                    best = ("pair-xspan", pa, pb)
                else:
                    best = ("window-yspan", bw[0], bw[1])
    return R, best


def idx(r, q):
    if r == 0:
        return q
    return 2 + 4 * (r - 1) + q


def rung_of(pt):
    """inverse of idx: point index -> (r, q)."""
    if pt in (0, 1):
        return (0, pt)
    return ((pt - 2) // 4 + 1, (pt - 2) % 4)


def main():
    d = json.load(open(os.path.join(HERE, "outputs", "k10map.json")))
    trans = d["transitions"]
    assert len(trans) == 8
    xrs = list(range(0, 11))
    for tr in trans:
        t = tr["boundary"]
        enter = tr["enter"]
        eps = 2e-6
        tin = t + eps if enter else t - eps
        tout = t - eps if enter else t + eps
        for tag, tt in (("IN", tin), ("OUT", tout)):
            X = [pev(p, tt) for p in PXp]
            Y = [pev(p, tt) for p in PYp]
            U = [X[i] - Y[i] for i in range(len(X))]
            V = [X[i] + Y[i] for i in range(len(X))]
            W, wbest = half_book(X, Y)
            D, dbest = half_book(U, V)
            xv = xvals_float(tt)
            msg = "%s t=%.6f W=%.9f D=%.9f" % (tag, tt, W, D)
            if tag == "IN":
                for r in xrs:
                    if abs(W - 2 * abs(xv[r])) < 1e-6 * max(1.0, abs(W)):
                        msg += "  vr=%d (2|x_%d|=%.9f)" % (r, r, 2 * abs(xv[r]))
            else:
                msg += "  Wbest=%s rungs=%s,%s" % (
                    wbest, rung_of(wbest[1]), rung_of(wbest[2]))
            print(msg)
        print("---")


if __name__ == "__main__":
    main()
