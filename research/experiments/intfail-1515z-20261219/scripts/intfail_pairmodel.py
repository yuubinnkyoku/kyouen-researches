#!/usr/bin/env python3
"""intfail_pairmodel.py — test the pair-structure reduction:

  W = min over S(r',R) = {r0 point, bottom pair(r'), bottom pair(R)} of W(S)
  D = min over S(r',R) of D(S)   (D(S) = uspan(S) = vspan(S) by Lemma P1)

W(S) = max(2*max(|x_r'|,|x_R|), rho - min(|H_r'|,|H_R|))
D(S) = max(rho, |H_r'|+|x_r'|, |H_R|+|x_R|) - min(rho, |H_r'|-|x_r'|, |H_R|-|x_R|)

Tested against exact WD_core at every (k,t) in the census range.
"""
import sys
from intfail_census import model_points, rung_coords, WD_core

def pair_model(k, t):
    pts = model_points(k, t, 1)
    X = [p[0] for p in pts]; Y = [p[1] for p in pts]
    W, D, _, _ = WD_core(X, Y)
    rc = rung_coords(k, t, 1)
    rho = rc[0][0]
    # rung r: (H_r, x_r); bottom pair level = -|H_r|, pair x = +/- x_r
    s = []; c = []
    for r in range(1, k + 1):
        Hr, xr = rc[r]
        s.append(abs(xr)); c.append(abs(Hr))
    Wm = None; Dm = None
    best = {}
    for a in range(k):          # r' index (rung a+1)
        for b in range(a + 1, k):  # R index (rung b+1)
            sa, ca = s[a], c[a]; sb, cb = s[b], c[b]
            w = max(2 * max(sa, sb), rho - min(ca, cb))
            d = max(rho, ca + sa, cb + sb) - min(rho, ca - sa, cb - sb)
            if Wm is None or w < Wm: Wm = w
            if Dm is None or d < Dm: Dm = d
    return W, D, Wm, Dm

def main():
    kmax = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    tmax = int(sys.argv[2]) if len(sys.argv) > 2 else 250
    bad_w = 0; bad_d = 0; bad = []
    n = 0
    for k in range(3, kmax + 1):
        for t in range(2, tmax + 1):
            W, D, Wm, Dm = pair_model(k, t)
            n += 1
            okw = (W == Wm); okd = (D == Dm)
            if not okw: bad_w += 1
            if not okd: bad_d += 1
            if not (okw and okd):
                bad.append((k, t, W, Wm, D, Dm))
        print("k=%d done: bad_w=%d bad_d=%d" % (k, bad_w, bad_d), file=sys.stderr)
    print("tested %d (k,t) points" % n)
    print("W mismatches: %d ; D mismatches: %d" % (bad_w, bad_d))
    for r in bad[:20]:
        print("  k=%d t=%d W=%d Wm=%d D=%d Dm=%d" % r)

if __name__ == "__main__":
    main()
