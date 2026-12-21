#!/usr/bin/env python3
"""intfail_census.py — exact census of integer-t failure points (k, t) over
the k-ladder model (Tka, K2649): z_r = (t-i)^(k+r)(t+i)^(k-r), rung 0 = 2 pts
(0, +-H0), rung r >= 1 = 4 pts (+-x_r, +-H_r), total 4k+2 points.
W = min over 5-subsets of max(xspan, yspan); D = same in the 45-degree frame.
failure := W == D (nonzero; rational t never collapses, Corollary D K2664).

Exact integer arithmetic throughout. At rational t = A/B the homogenized
points are Re/Im of (A-iB)^(k+r)(A+iB)^(k-r) (Gaussian integers), so both
integer and rational spots go through one code path.

WD_core copied verbatim from k10prelim.py (K2666 kit, validated vs full
C(42,5) enumeration and 3 published anchors).

Modes:
  validate   - WD_core vs full-subset enumeration + published anchors
  census     - (k, t) failure census, k=1..KMAX, t=2..TMAX
"""
import sys, json, time
from itertools import combinations

# ---------------- Gaussian integer machinery ---------------------------------

def cipow(z, n):
    x, y = 1, 0
    for _ in range(n):
        x, y = x * z[0] - y * z[1], x * z[1] + y * z[0]
    return (x, y)

def model_points(k, A, B):
    """Homogenized model points at t = A/B: rung 0 (0,+-H0), rung r (+-x_r,+-H_r).
    H_r + i x_r = (A-iB)^(k+r)(A+iB)^(k-r)."""
    am = (A, -B); ap = (A, B)
    pts = []
    H0 = cipow((A * A + B * B, 0), k)[0]
    pts.append((0, H0)); pts.append((0, -H0))
    for r in range(1, k + 1):
        w1 = cipow(am, k + r); w2 = cipow(ap, k - r)
        Hr = w1[0] * w2[0] - w1[1] * w2[1]
        xr = w1[0] * w2[1] + w1[1] * w2[0]
        for (sx, sy) in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            pts.append((sx * xr, sy * Hr))
    assert len(pts) == 4 * k + 2
    return pts

def rung_coords(k, A, B):
    """(H_r, x_r) for r = 0..k (x_0 = 0)."""
    am = (A, -B); ap = (A, B)
    out = []
    for r in range(0, k + 1):
        if r == 0:
            out.append((cipow((A * A + B * B, 0), k)[0], 0))
        else:
            w1 = cipow(am, k + r); w2 = cipow(ap, k - r)
            Hr = w1[0] * w2[0] - w1[1] * w2[1]
            xr = w1[0] * w2[1] + w1[1] * w2[0]
            out.append((Hr, xr))
    return out

# ---------------- exact extreme-pair W/D (k10prelim.py verbatim) -------------

def WD_core(X, Y):
    n = len(X)
    U = [X[i] - Y[i] for i in range(n)]
    V = [X[i] + Y[i] for i in range(n)]
    def half(A, Bv):
        ia = sorted(range(n), key=lambda i: A[i])
        ib = sorted(range(n), key=lambda i: Bv[i])
        R = None; rp = None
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
                for w in range(len(band) - 4):
                    vv = Bv[band[w + 4]] - Bv[band[w]]
                    if bb is None or vv < bb:
                        bb = vv
                        if bb <= span:
                            break
                cand = span if bb <= span else bb
                if R is None or cand < R:
                    R = cand; rp = (pa, pb)
        return R, rp
    W, wp = half(X, Y)
    D, dp = half(U, V)
    return W, D, wp, dp

def WD_full_subsets(X, Y):
    n = len(X)
    U = [X[i] - Y[i] for i in range(n)]
    V = [X[i] + Y[i] for i in range(n)]
    W = None; D = None
    for idx in combinations(range(n), 5):
        xs = max(X[i] for i in idx) - min(X[i] for i in idx)
        ys = max(Y[i] for i in idx) - min(Y[i] for i in idx)
        v = xs if xs > ys else ys
        if W is None or v < W: W = v
        us = max(U[i] for i in idx) - min(U[i] for i in idx)
        vs = max(V[i] for i in idx) - min(V[i] for i in idx)
        v = us if us > vs else vs
        if D is None or v < D: D = v
    return W, D

def WD(A, B, k):
    pts = model_points(k, A, B)
    X = [p[0] for p in pts]; Y = [p[1] for p in pts]
    return WD_core(X, Y)

def pt_label(k, i):
    """Human label of point index i in model_points ordering."""
    if i < 2:
        return "r0%s" % ("+" if i == 0 else "-")
    r = (i - 2) // 4 + 1
    s = (i - 2) % 4
    sx = "+" if s in (0, 1) else "-"
    sy = "+" if s in (0, 2) else "-"
    return "r%d(%s%s)" % (r, sx, sy)

# ---------------- validate ----------------------------------------------------

def validate():
    out = {"full_subset_crosscheck": [], "anchors": [], "all_ok": True}
    # WD_core vs full enumeration on small k (both integer and rational t)
    spots = [(3, 2, 1), (3, 3, 1), (4, 2, 1), (4, 3, 2), (5, 2, 1), (5, 7, 3), (6, 2, 1)]
    for (k, A, B) in spots:
        pts = model_points(k, A, B)
        X = [p[0] for p in pts]; Y = [p[1] for p in pts]
        Wc, Dc, _, _ = WD_core(X, Y)
        Wf, Df = WD_full_subsets(X, Y)
        ok = (Wc == Wf and Dc == Df)
        out["full_subset_crosscheck"].append({
            "k": k, "t": "%d/%d" % (A, B), "W_ep": Wc, "D_ep": Dc,
            "W_full": Wf, "D_full": Df, "ok": ok})
        if not ok: out["all_ok"] = False
    anchors = [
        (7, 4, 1, 233186704, 233186704, "k7 anchor p=17 t=4 (K2658)"),
        (8, 5, 2, 193943762880, 193943762880, "k8 anchor p=29 t=5/2 (K2660)"),
        (9, 16, 3, 2493425324926650616128, 2493425324926650616128, "k9 anchor t=16/3 (K2663)"),
        (10, 2, 1, 4031000, 4031000, "k10 t=2 (K2666)"),
        (10, 3, 1, 3024863232, 3024863232, "k10 t=3 (K2666)"),
        (10, 6, 1, 1616783875873848, 1616783875873848, "k10 t=6 (K2666)"),
    ]
    for (k, A, B, Wpub, Dpub, note) in anchors:
        W, D, _, _ = WD(A, B, k)
        ok = (W == Wpub and D == Dpub)
        out["anchors"].append({
            "k": k, "t": ("%d" % A if B == 1 else "%d/%d" % (A, B)),
            "W": str(W), "D": str(D), "published_W": str(Wpub),
            "published_D": str(Dpub), "ok": ok, "note": note})
        if not ok: out["all_ok"] = False
    return out

# ---------------- census --------------------------------------------------------

def census(KMAX, TMAX):
    recs = []
    t0 = time.time()
    for k in range(1, KMAX + 1):
        for t in range(2, TMAX + 1):
            pts = model_points(k, t, 1)
            X = [p[0] for p in pts]; Y = [p[1] for p in pts]
            W, D, wp, dp = WD_core(X, Y)
            fail = (W == D)
            rec = {"k": k, "t": t, "W": str(W), "D": str(D), "fail": fail}
            if fail:
                rc = rung_coords(k, t, 1)
                # value identification: W == 2|x_r| or 2*H_r for which r?
                ids = []
                for r in range(0, k + 1):
                    Hr, xr = rc[r]
                    if W == 2 * abs(xr): ids.append("2|x%d|" % r)
                    if W == 2 * abs(Hr): ids.append("2|H%d|" % r)
                rec["value_ids"] = ids
                rec["wpair"] = [pt_label(k, i) for i in wp]
                rec["dpair"] = [pt_label(k, i) for i in dp]
            recs.append(rec)
        el = time.time() - t0
        print("k=%d done, elapsed %.1fs" % (k, el), file=sys.stderr)
    return recs

def summarize(recs, KMAX, TMAX):
    fails = [r for r in recs if r["fail"]]
    by_t = {}
    by_k = {}
    for r in fails:
        by_t.setdefault(r["t"], []).append(r["k"])
        by_k.setdefault(r["k"], []).append(r["t"])
    first_k = {t: min(ks) for t, ks in by_t.items()}
    # monotonicity in k for fixed t (within scanned range)
    mono = {}
    for t, ks in sorted(by_t.items()):
        ks = sorted(ks)
        gaps = [k for k in range(ks[0], ks[-1] + 1) if k not in set(ks)]
        mono[t] = {"ks": ks, "missing_inside": gaps}
    return {
        "n_fail": len(fails),
        "fail_by_t": {str(t): sorted(v) for t, v in sorted(by_t.items())},
        "fail_by_k": {str(k): sorted(v) for k, v in sorted(by_k.items())},
        "first_k": {str(t): v for t, v in sorted(first_k.items())},
        "mono_gaps": {str(t): v for t, v in sorted(mono.items())},
        "fail_records": fails,
    }

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "census"
    if mode == "validate":
        out = validate()
        print(json.dumps(out, indent=1))
    elif mode == "census":
        KMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 24
        TMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 80
        recs = census(KMAX, TMAX)
        s = summarize(recs, KMAX, TMAX)
        s["KMAX"] = KMAX; s["TMAX"] = TMAX
        with open("outputs/census.json", "w") as f:
            json.dump(s, f, indent=1)
        print("fails: %d" % s["n_fail"])
        print("by_t: " + json.dumps(s["fail_by_t"]))
        print("by_k: " + json.dumps(s["fail_by_k"]))
