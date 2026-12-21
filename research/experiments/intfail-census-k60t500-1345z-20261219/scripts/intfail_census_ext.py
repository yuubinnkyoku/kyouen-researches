#!/usr/bin/env python3
"""intfail_census_ext.py — exact integer-failure census extension (k <= 60,
t <= 500) of the K2670 census (k <= 48, t <= 300), with Theorem-TT tie
extraction (K2669) and resonance-ray prediction checks.

Model / WD_core / rung_coords / pt_label are VERBATIM from the K2670 kit
script research/experiments/intfail-1515z-20261219/scripts/intfail_census.py
(which itself carries WD_core verbatim from the K2666 kit, validated there
against full C(n,5) enumeration and published anchors).

New in this extension:
  - tt_ties(k, A, B): all Theorem-TT tie structures S(r', R) (K2669):
    S = {one rung-0 point, same-side horizontal pair at rung r', same-side
    horizontal pair at rung R}; W(S) = D(S) = 2|x_R|  <=>  (T1) and (T2),
    with r' = the rung of SMALLER |x| and R = the rung of LARGER |x|
    (R is a |x|-label, NOT a rung-index order: e.g. at k=7, t=4 the value
    rung is R=2 because |x_2| > |x_5|).
  - census records carry tt_winner (W equals some tie value, i.e. the TT
    structure is a W- and D-winner) and win_ties (the tying (r', R) pairs).
  - validate: full-subset crosscheck (18 spots), 6 published anchors,
    TT biconditional spot-check (direct structure spans vs (T1)/(T2),
    k=2..8 x t=2..12, all rung pairs) including the P2 identity uspan=vspan.
  - predictions mode: lattice-ray members (families A/B with step (11,7),
    the k/t ~ pi family with step (22,7)), extensions beyond the census
    range, and negative controls, with exact Gaussian-integer resonance
    diagnostics (signs of Re/Im of (t+i)^n certify the position of
    n*arctan(1/t) relative to pi).

All arithmetic is exact (integers / homogenized Gaussian integers); no floats
anywhere in the decision paths. Deterministic.

Modes:
  validate KLO KHI TLO THI   -> validate-ext JSON on stdout
  census KLO KHI TMAX OUT    -> failure census for k in [KLO, KHI], t = 2..TMAX
  merge OUT1,OUT2,... OUT    -> merge census chunk files
  predictions OUT            -> ray predictions + controls JSON
"""
import sys, json, time
from itertools import combinations

# ---------------- Gaussian integer machinery (verbatim, K2670 kit) -----------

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

# ---------------- exact extreme-pair W/D (verbatim, K2666/K2670 kit) ---------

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

# ---------------- Theorem TT tie structures (K2669) --------------------------

def tt_ties(k, A, B):
    """All TT tie structures S(r', R) as (r', R, value), value = 2*|x_R|.
    r' = rung with smaller |x|, R = rung with larger |x| (|x|-labels).
    (T1): x_R + h_R >= x_{r'} + h_{r'}   (D(S) = 2x  <=>  (T1))
    (T2): 2*x_R + min(h_R, h_{r'}) >= H0 (W(S) = 2x  <=>  (T2))
    with x = |x_rung|, h = |H_rung|, all exact integers."""
    rc = rung_coords(k, A, B)
    H0 = rc[0][0]
    ties = []
    for a in range(1, k + 1):
        xa = abs(rc[a][1]); ha = abs(rc[a][0])
        for b in range(a + 1, k + 1):
            xb = abs(rc[b][1]); hb = abs(rc[b][0])
            if xa <= xb:
                rp, R, xp, hp, xR, hR = a, b, xa, ha, xb, hb
            else:
                rp, R, xp, hp, xR, hR = b, a, xb, hb, xa, ha
            if xR + hR >= xp + hp and 2 * xR + min(hR, hp) >= H0:
                ties.append((rp, R, 2 * xR))
    return ties

def structure_spans(k, A, B, a, b):
    """Direct exact spans of the same-side structure
    S = {(0,H0), (x_a,h_a), (-x_a,h_a), (x_b,h_b), (-x_b,h_b)}
    with h = |H| (the pair points at y = +|H_rung| are model points)."""
    rc = rung_coords(k, A, B)
    H0 = rc[0][0]
    xa, ha = rc[a][1], abs(rc[a][0])
    xb, hb = rc[b][1], abs(rc[b][0])
    pts = [(0, H0), (xa, ha), (-xa, ha), (xb, hb), (-xb, hb)]
    X = [p[0] for p in pts]; Y = [p[1] for p in pts]
    U = [X[i] - Y[i] for i in range(5)]
    V = [X[i] + Y[i] for i in range(5)]
    xs = max(X) - min(X); ys = max(Y) - min(Y)
    us = max(U) - min(U); vs = max(V) - min(V)
    return xs, ys, us, vs

# ---------------- validate ------------------------------------------------------

def validate():
    out = {"full_subset_crosscheck": [], "anchors": [], "tt_spotcheck": [],
           "all_ok": True}
    spots = [(3, 2, 1), (3, 3, 1), (3, 5, 2), (4, 2, 1), (4, 3, 1), (4, 7, 3),
             (5, 2, 1), (5, 3, 1), (5, 5, 2), (6, 2, 1), (6, 3, 1), (6, 7, 3),
             (7, 2, 1), (7, 3, 1), (7, 5, 2), (7, 4, 1), (8, 2, 1), (8, 5, 2)]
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
    # TT biconditional spot-check: direct structure spans vs (T1)/(T2)
    ncase = 0; nbad = 0
    for k in range(2, 9):
        for t in range(2, 13):
            rc = rung_coords(k, t, 1)
            H0 = rc[0][0]
            for a in range(1, k + 1):
                xa = abs(rc[a][1]); ha = abs(rc[a][0])
                for b in range(a + 1, k + 1):
                    xb = abs(rc[b][1]); hb = abs(rc[b][0])
                    if xa <= xb:
                        rp, R, xp, hp, xR, hR = a, b, xa, ha, xb, hb
                    else:
                        rp, R, xp, hp, xR, hR = b, a, xb, hb, xa, ha
                    T1 = (xR + hR >= xp + hp)
                    T2 = (2 * xR + min(hR, hp) >= H0)
                    xs, ys, us, vs = structure_spans(k, t, 1, a, b)
                    W_S = xs if xs > ys else ys
                    D_S = us if us > vs else vs
                    ok = ((W_S == 2 * xR) == T2) and ((D_S == 2 * xR) == T1) \
                         and (us == vs)
                    ncase += 1
                    if not ok:
                        nbad += 1
                        out["tt_spotcheck"].append({
                            "k": k, "t": t, "a": a, "b": b, "T1": T1, "T2": T2,
                            "W_S": str(W_S), "D_S": str(D_S), "us": str(us),
                            "vs": str(vs), "ok": False})
    out["tt_spotcheck_summary"] = {"cases": ncase, "bad": nbad,
                                   "note": "W(S)=2x_R <=> (T2); D(S)=2x_R <=> (T1); P2 uspan=vspan; direct exact spans vs (T1)(T2), k=2..8 x t=2..12 all rung pairs"}
    if nbad: out["all_ok"] = False
    return out

# ---------------- census ----------------------------------------------------------

def census(KLO, KHI, TMAX):
    recs = []
    t0 = time.time()
    for k in range(KLO, KHI + 1):
        for t in range(2, TMAX + 1):
            pts = model_points(k, t, 1)
            X = [p[0] for p in pts]; Y = [p[1] for p in pts]
            W, D, wp, dp = WD_core(X, Y)
            fail = (W == D)
            if fail:
                rc = rung_coords(k, t, 1)
                ids = []
                for r in range(0, k + 1):
                    Hr, xr = rc[r]
                    if W == 2 * abs(xr): ids.append("2|x%d|" % r)
                    if W == 2 * abs(Hr): ids.append("2|H%d|" % r)
                ties = tt_ties(k, t, 1)
                win_ties = [[a, b] for (a, b, v) in ties if v == W]
                rec = {"k": k, "t": t, "W": str(W), "D": str(D), "fail": True,
                       "value_ids": ids,
                       "tt_winner": len(win_ties) > 0,
                       "win_ties": win_ties,
                       "wpair": [pt_label(k, i) for i in wp],
                       "dpair": [pt_label(k, i) for i in dp]}
                recs.append(rec)
        print("k=%d done, elapsed %.1fs" % (k, time.time() - t0), file=sys.stderr)
    return recs

def summarize_chunk(recs, KLO, KHI, TMAX):
    by_t = {}; by_k = {}
    for r in recs:
        by_t.setdefault(r["t"], []).append(r["k"])
        by_k.setdefault(r["k"], []).append(r["t"])
    return {
        "KLO": KLO, "KHI": KHI, "TMAX": TMAX, "n_fail": len(recs),
        "fail_by_t": {str(t): sorted(v) for t, v in sorted(by_t.items())},
        "fail_by_k": {str(k): sorted(v) for k, v in sorted(by_k.items())},
        "fail_records": sorted(recs, key=lambda r: (r["k"], r["t"])),
    }

# ---------------- predictions ---------------------------------------------

def diag(k, t):
    """Exact Gaussian-integer resonance diagnostics:
    signs of Re/Im of (t+i)^n for n = k, 2k-2, 2k-1, 2k.
    Im > 0 <=> n*arctan(1/t) mod 2pi in (0, pi)."""
    d = {}
    for name, n in (("k", k), ("2k-2", 2 * k - 2), ("2k-1", 2 * k - 1), ("2k", 2 * k)):
        re, im = cipow((t, 1), n)
        d[name] = {"re_sign": (1 if re > 0 else -1 if re < 0 else 0),
                   "im_sign": (1 if im > 0 else -1 if im < 0 else 0)}
    return d

def check_spot(k, t):
    pts = model_points(k, t, 1)
    X = [p[0] for p in pts]; Y = [p[1] for p in pts]
    W, D, wp, dp = WD_core(X, Y)
    rc = rung_coords(k, t, 1)
    ids = []
    for r in range(0, k + 1):
        Hr, xr = rc[r]
        if W == 2 * abs(xr): ids.append("2|x%d|" % r)
        if W == 2 * abs(Hr): ids.append("2|H%d|" % r)
    ties = tt_ties(k, t, 1)
    win_ties = [[a, b] for (a, b, v) in ties if v == W]
    return {"k": k, "t": t, "W": str(W), "D": str(D), "fail": (W == D),
            "value_ids": ids, "tt_winner": len(win_ties) > 0,
            "win_ties": win_ties, "n_ties": len(ties),
            "wpair": [pt_label(k, i) for i in wp],
            "dpair": [pt_label(k, i) for i in dp]}

def predictions():
    famA = [(13 + 11 * m, 8 + 7 * m) for m in range(0, 21)]
    famB = [(10 + 11 * m, 6 + 7 * m) for m in range(0, 12)]
    ktpi = [(66, 21), (82, 26), (72, 23), (88, 28), (94, 30), (104, 33),
            (110, 35), (116, 37), (126, 40), (132, 42), (138, 44)]
    controls = [(68, 42), (68, 44), (67, 43), (69, 43), (68, 50), (73, 43),
                (12, 7), (14, 8), (32, 10)]
    out = {"famA": [], "famB": [], "ktpi": [], "controls": []}
    for (k, t) in famA:
        rec = check_spot(k, t); rec["m"] = (k - 13) // 11
        rec["diag"] = diag(k, t)
        rec["type_pred"] = ("A(R=k-1)" if rec["diag"]["2k-1"]["im_sign"] > 0
                            else "B(R=k)")
        out["famA"].append(rec)
    for (k, t) in famB:
        rec = check_spot(k, t); rec["m"] = (k - 10) // 11
        rec["diag"] = diag(k, t)
        rec["type_pred"] = ("A(R=k-1)" if rec["diag"]["2k-1"]["im_sign"] > 0
                            else "B(R=k)")
        out["famB"].append(rec)
    for (k, t) in ktpi:
        rec = check_spot(k, t)
        rec["diag"] = diag(k, t)
        out["ktpi"].append(rec)
    for (k, t) in controls:
        out["controls"].append(check_spot(k, t))
    return out

# ---------------- main -------------------------------------------------------

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "validate"
    if mode == "validate":
        print(json.dumps(validate(), indent=1))
    elif mode == "census":
        KLO = int(sys.argv[2]); KHI = int(sys.argv[3])
        TMAX = int(sys.argv[4]); OUT = sys.argv[5]
        recs = census(KLO, KHI, TMAX)
        s = summarize_chunk(recs, KLO, KHI, TMAX)
        with open(OUT, "w") as f:
            json.dump(s, f, indent=1)
        print("k=%d..%d t=2..%d fails=%d" % (KLO, KHI, TMAX, s["n_fail"]))
    elif mode == "merge":
        ins = sys.argv[2].split(","); OUT = sys.argv[3]
        recs = []; meta = []
        for p in ins:
            with open(p) as f:
                d = json.load(f)
            meta.append({"KLO": d["KLO"], "KHI": d["KHI"], "TMAX": d["TMAX"],
                         "n_fail": d["n_fail"]})
            recs.extend(d["fail_records"])
        keys = [(r["k"], r["t"]) for r in recs]
        assert len(keys) == len(set(keys)), "duplicate (k,t) across chunks"
        recs.sort(key=lambda r: (r["k"], r["t"]))
        by_t = {}; by_k = {}
        for r in recs:
            by_t.setdefault(r["t"], []).append(r["k"])
            by_k.setdefault(r["k"], []).append(r["t"])
        s = {"chunks": meta, "n_fail": len(recs),
             "fail_by_t": {str(t): sorted(v) for t, v in sorted(by_t.items())},
             "fail_by_k": {str(k): sorted(v) for k, v in sorted(by_k.items())},
             "fail_records": recs}
        with open(OUT, "w") as f:
            json.dump(s, f, indent=1)
        print("merged fails=%d" % s["n_fail"])
    elif mode == "predictions":
        OUT = sys.argv[2]
        with open(OUT, "w") as f:
            json.dump(predictions(), f, indent=1)
        print("predictions written")
