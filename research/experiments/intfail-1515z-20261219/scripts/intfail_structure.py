#!/usr/bin/env python3
"""intfail_structure.py — extract winning subsets and candidate structure for
sparse integer failures, and hunt the (k,t) pattern."""
import json, math
from intfail_census import model_points, rung_coords, WD_full_subsets
from itertools import combinations

def WD_core_subset(X, Y):
    """WD_core + winning 5-subset (window) extraction for both frames."""
    n = len(X)
    U = [X[i] - Y[i] for i in range(n)]
    V = [X[i] + Y[i] for i in range(n)]
    def half(A, Bv):
        ia = sorted(range(n), key=lambda i: A[i])
        ib = sorted(range(n), key=lambda i: Bv[i])
        R = None; rp = None; rsub = None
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
                bb = None; bw = None
                for w in range(len(band) - 4):
                    vv = Bv[band[w + 4]] - Bv[band[w]]
                    if bb is None or vv < bb:
                        bb = vv; bw = w
                        if bb <= span:
                            break
                cand = span if bb <= span else bb
                if R is None or cand < R:
                    R = cand; rp = (pa, pb)
                    rsub = sorted(band[bw:bw + 5])
        return R, rp, rsub
    W, wp, wsub = half(X, Y)
    D, dp, dsub = half(U, V)
    return W, D, wsub, dsub

def pt_label(i, k):
    if i < 2:
        return "r0" + ("+" if i == 0 else "-")
    r = (i - 2) // 4 + 1
    s = (i - 2) % 4
    sx = "+" if s in (0, 1) else "-"
    sy = "+" if s in (0, 2) else "-"
    return "r%d%s%s" % (r, sx, sy)

def analyze(k, t):
    pts = model_points(k, t, 1)
    X = [p[0] for p in pts]; Y = [p[1] for p in pts]
    W, D, wsub, dsub = WD_core_subset(X, Y)
    rc = rung_coords(k, t, 1)
    theta = math.atan2(1, t)
    out = {"k": k, "t": t, "W": W, "D": D, "fail": W == D}
    out["wsub"] = [pt_label(i, k) for i in wsub]
    out["dsub"] = [pt_label(i, k) for i in dsub]
    # value rung
    vids = []
    for r in range(0, k + 1):
        Hr, xr = rc[r]
        if W == 2 * abs(xr): vids.append("2|x%d|" % r)
        if W == 2 * abs(Hr): vids.append("2|H%d|" % r)
    out["value_ids"] = vids
    # angles: 2r*theta mod pi for each rung
    out["theta"] = theta
    out["angles"] = {r: (2 * r * theta) % math.pi for r in range(k + 1)}
    out["angle_2k_pi"] = (2 * k * theta) / math.pi
    return out

SPARSE = [(7,4),(10,2),(10,3),(10,6),(13,8),(16,5),(19,4),(21,13),(22,7),(24,15),(32,20),(35,22),(38,6),(38,12),(43,27),(44,3),(44,14),(46,29)]

if __name__ == "__main__":
    for (k, t) in SPARSE:
        r = analyze(k, t)
        print("k=%d t=%d  W=D=%s  value=%s" % (k, t, str(r["W"])[:20], r["value_ids"]))
        print("   wsub=%s" % " ".join(r["wsub"]))
        print("   dsub=%s" % " ".join(r["dsub"]))
        # top-rung angles
        vr = int(r["value_ids"][0].strip("2|x|H").split("|")[0].strip("2|xH")) if r["value_ids"] else None
        ang = r["angles"]
        kk = r["k"]
        print("   2k*theta/pi = %.4f ; angles(2r*theta mod pi) for r in {k-3..k}: %s" % (
            r["angle_2k_pi"],
            " ".join("%d:%.3f" % (rr, ang[rr]) for rr in range(max(0, kk - 3), kk + 1))))
        print()
