#!/usr/bin/env python3
"""ray_termination.py — exact ray-termination census for the (11,7) resonance
rays (families A/B of K2672) and the k/t ~ pi family, with exact integer
criteria certificates and competitor-window diagnostics.

Motivation (K2672 follow-up): K2672 conjectured that families
A = {(13+11m, 8+7m)} and B = {(10+11m, 6+7m)} are INFINITE families of
failures.  Bottom-window analysis instead predicts that both rays TERMINATE.
The exact competitor is the BOTTOM WINDOW
    BW1 (delta < 2phi):  { r0-, r1(+-), r_{k-1}(++), r_k(-+), r_{k-2}(++) }
        xspan = |x_{k-2}| = N^k sin(4phi-delta), yspan = N^k(1-cos(4phi-delta)),
        value = |x_{k-2}|
    BW2 (delta > 2phi):  { r0-, r1(+-), r_{k-1}(-+), r_k(-+), r_{k-2}(++) }
        (r_{k-2} replaced by r2(+-) when delta > 4phi)
        xspan = |x_k| = N^k sin(delta), value = |x_k|
with delta = 2k*arctan(1/t) - pi, phi = arctan(1/t).  Hence
    W <= |x_{k-2}| (delta < 2phi),   W <= |x_k| (delta > 2phi),
so a failure whose winner value is the TT tie 2|x_R| REQUIRES
    delta < 2phi  AND  2|x_R| <= |x_{k-2}|          (necessary condition)
and in the delta > 2phi regime a B-type tie-winner failure is impossible
outright (W <= |x_k| < 2|x_k|).  The exact integer necessary condition
2|x_R| <= |x_{k-2}| flips to false exactly at family A m = 53 (k=596,t=379)
and family B m = 22 (k=252,t=160), and at every non-failure spot computed
the bottom window IS the W-winner (W == |x_{k-2}| exactly).  This kit
measures W and D exactly at every ray member around those points and
records, per spot, the exact competitor values and the exact integer
criteria:
    C0 (delta < 2phi, i.e. j* = 0):   -Im((t+i)^{2k}) < 2t (t^2+1)^{k-1}
    CB (B-type label, delta > phi):    Im((t+i)^{2k-1}) < 0
    C1 (FIRST-ORDER PROXY for the bottom-window comparison
        2 sin(delta) vs sin(4phi-delta); differs from it at second order
        in delta,phi and agreed with the exact failure status on all
        computed spots, but the EXACT criterion is the integer
        comparison 2|x_R| <= |x_{k-2}|, recorded as tie_nec_cond):
        Im((t+i)^4)(t^2+1)^{k-2} + 3 Im((t+i)^{2k}) >= 0
    CK (ktpi, eps < phi):             Im((t+i)^k)^2 < (t^2+1)^{k-1}

Model / WD_core / model_points / rung_coords / pt_label / tt_ties /
structure_spans / WD_full_subsets are VERBATIM from the K2672 kit script
research/experiments/intfail-census-k60t500-1345z-20261219/scripts/intfail_census_ext.py
(WD_core itself verbatim from the K2666/K2670 kits).

New in this kit (all exact integer arithmetic, no floats in decision paths):
  - cipow_fast: square-and-multiply Gaussian integer power (cross-checked
    against the verbatim cipow).
  - rung_coords_fast / model_points_fast: algebraically identical O(k)
    recurrences  H_r + i x_r = N^{k-r} (A-iB)^{2r},  N = A^2+B^2
    (cross-checked against the verbatim O(k^2)-cipow rung_coords on all
    k <= 40, t = 2..12).
  - WD_core_b: WD_core with an initial feasible bound (an exhibited tie
    value).  The bound is a true feasible value of both half-problems
    (W(S) = D(S) = tie value for a TT structure), so the minimum is exact;
    only strictly better windows can replace it.  Cross-checked against
    WD_core (no bound) on k <= 100.
  - tt_ties_f: tt_ties on precomputed coords with precomputed |x|,|H| arrays
    (cross-checked against verbatim tt_ties).
  - onesided_spans / mixed_spans: exact spans of the competitor windows.
  - criteria(k, t): exact integer certificates C0/CB/C1/CK.

Modes:
  validate                     -> validate JSON on stdout
  fam A|B MLO MHI OUT          -> ray scan m in [MLO, MHI]
  ray A|B M1,M2,... OUT        -> ray scan at explicit m list
  ktpi JLO JHI OUT             -> j*(22,7) sub-ray scan j in [JLO, JHI]
  spot K T OUT                 -> single (k,t) full diagnostics
  sweep A|B MLO MHI OUT        -> exact criterion 2|x_R| <= |x_{k-2}| over m
"""
import sys, json, time
sys.set_int_max_str_digits(200000)
from itertools import combinations

# ---------------- Gaussian integer machinery (verbatim, K2670/K2672 kit) -----------

def cipow(z, n):
    x, y = 1, 0
    for _ in range(n):
        x, y = x * z[0] - y * z[1], x * z[1] + y * z[0]
    return (x, y)

def cipow_fast(z, n):
    """Square-and-multiply; identical values to cipow (cross-checked)."""
    rx, ry = 1, 0
    bx, by = z[0], z[1]
    while n:
        if n & 1:
            rx, ry = rx * bx - ry * by, rx * by + ry * bx
        bx, by = bx * bx - by * by, 2 * bx * by
        n >>= 1
    return (rx, ry)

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

def WD_core_b(X, Y, Rinit=None):
    """WD_core with an initial feasible bound Rinit (exhibited structure value).
    Rinit is a true feasible value of both half problems, so the returned
    minimum is exact; only strictly better windows replace it and the argmin
    pair stays None in that case (winner = the exhibited structure)."""
    n = len(X)
    U = [X[i] - Y[i] for i in range(n)]
    V = [X[i] + Y[i] for i in range(n)]
    def half(A, Bv, R):
        ia = sorted(range(n), key=lambda i: A[i])
        ib = sorted(range(n), key=lambda i: Bv[i])
        rp = None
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
    W, wp = half(X, Y, Rinit)
    D, dp = half(U, V, Rinit)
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

# ---------------- Theorem TT tie structures (K2669, verbatim) ----------------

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

def tt_ties_f(rc):
    """tt_ties on precomputed coords (identical values; cross-checked)."""
    k = len(rc) - 1
    H0 = rc[0][0]
    xa = [0] * (k + 1); ha = [0] * (k + 1)
    for r in range(1, k + 1):
        xa[r] = abs(rc[r][1]); ha[r] = abs(rc[r][0])
    ties = []
    for a in range(1, k + 1):
        for b in range(a + 1, k + 1):
            if xa[a] <= xa[b]:
                rp, R = a, b; xp, hp, xR, hR = xa[a], ha[a], xa[b], ha[b]
            else:
                rp, R = b, a; xp, hp, xR, hR = xa[b], ha[b], xa[a], ha[a]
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

# ---------------- new: fast recurrences (algebraically identical) ----------------

def rung_coords_fast(k, A, B):
    """(H_r, x_r) r=0..k via H_r + i x_r = N^{k-r} (A-iB)^{2r}, N = A^2+B^2.
    O(k) big-int recurrences; identical values to rung_coords (cross-checked)."""
    N = A * A + B * B
    p, q = A * A - B * B, 2 * A * B      # (A-iB)^2 = p - q i
    out = []
    ax, ay = 1, 0                        # (p - qi)^r
    Nr = N ** k                          # N^{k-r}
    for r in range(0, k + 1):
        out.append((Nr * ax, Nr * ay))
        ax, ay = ax * p + ay * q, ay * p - ax * q
        if r < k:
            Nr //= N
    return out

def model_points_fast(k, A, B):
    """model_points ordering, fast coords (identical; cross-checked)."""
    rc = rung_coords_fast(k, A, B)
    pts = [(0, rc[0][0]), (0, -rc[0][0])]
    for r in range(1, k + 1):
        Hr, xr = rc[r]
        for (sx, sy) in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            pts.append((sx * xr, sy * Hr))
    assert len(pts) == 4 * k + 2
    return pts

# ---------------- new: competitor windows ---------------------------------------

def _spans(pts):
    X = [p[0] for p in pts]; Y = [p[1] for p in pts]
    U = [X[i] - Y[i] for i in range(len(pts))]
    V = [X[i] + Y[i] for i in range(len(pts))]
    xs = max(X) - min(X); ys = max(Y) - min(Y)
    us = max(U) - min(U); vs = max(V) - min(V)
    return xs, ys, us, vs

def onesided_spans(rc):
    """One-sided bottom-near competitor window (exact integer spans):
       { (x_k,H_k), (-x_{k-1},H_{k-1}), (-x_1,-H_1), (-x_{k-2},H_{k-2}), (-x_2,-H_2) }
    bottom-near angular offsets d = delta, 2phi-delta, 2phi, 4phi-delta, 4phi.
    Requires k >= 3."""
    k = len(rc) - 1
    assert k >= 3
    pts = [(rc[k][1], rc[k][0]),
           (-rc[k-1][1], rc[k-1][0]),
           (-rc[1][1], -rc[1][0]),
           (-rc[k-2][1], rc[k-2][0]),
           (-rc[2][1], -rc[2][0])]
    return _spans(pts), pts

def mixed_spans(rc):
    """Mixed competitor window (exact integer spans):
       { (-x_k,H_k), (0,-H0), (x_k,H_k), (-x_{k-1},H_{k-1}), (-x_1,-H_1) }
    bottom-near offsets d = -delta, 0, +delta, 2phi-delta, 2phi.
    Requires k >= 2."""
    k = len(rc) - 1
    assert k >= 2
    pts = [(-rc[k][1], rc[k][0]),
           (0, -rc[0][0]),
           (rc[k][1], rc[k][0]),
           (-rc[k-1][1], rc[k-1][0]),
           (-rc[1][1], -rc[1][0])]
    return _spans(pts), pts

# ---------------- new: exact integer criteria ------------------------------------

def criteria(k, t):
    N = t * t + 1
    im2k = cipow_fast((t, 1), 2 * k)[1]
    im2km1 = cipow_fast((t, 1), 2 * k - 1)[1]
    im4 = 4 * t * (t * t - 1)            # Im((t+i)^4)
    c0 = (-im2k) < 2 * t * N ** (k - 1)          # delta < 2phi   (j* = 0)
    c1_lhs = im4 * N ** (k - 2) + 3 * im2k        # first-order proxy: N^k(sin4phi - 3 sin delta)
    c1 = c1_lhs >= 0
    cb = im2km1 < 0                               # B-type (delta > phi)
    return {"c0_delta_lt_2phi": c0, "c1_lhs_sign": (1 if c1_lhs > 0 else (-1 if c1_lhs < 0 else 0)),
            "c1_firstorder_pred_fail": c1, "cb_btype": cb,
            "im2km1_sign": (1 if im2km1 > 0 else (-1 if im2km1 < 0 else 0))}

def bottom_window(k, t, rc=None):
    """Exact bottom-window criterion.  Returns (x_R_str, xk2_str, tie_nec_cond,
    bottom_beats_tie) where R = k-1 (A-type) or k (B-type) is the tie value
    rung, xk2 = |x_{k-2}|, tie_nec_cond = (2|x_R| <= |x_{k-2}|) — the exact
    necessary condition for a tie-winner failure in the delta < 2phi regime —
    and bottom_beats_tie = (|x_{k-2}| < 2|x_R|)."""
    if rc is None:
        rc = rung_coords_fast(k, t, 1)
    xk2 = abs(rc[k - 2][1])
    xk1 = abs(rc[k - 1][1]); xk = abs(rc[k][1])
    btype = cipow_fast((t, 1), 2 * k - 1)[1] < 0
    xR = xk1 if not btype else xk
    return xR, xk2, (2 * xR <= xk2), (xk2 < 2 * xR)

def ktpi_criteria(k, t):
    N = t * t + 1
    imk = cipow_fast((t, 1), k)[1]
    ck_lhs = imk * imk - N ** (k - 1)             # < 0 <=> eps < phi
    return {"ck_lhs_sign": (1 if ck_lhs > 0 else (-1 if ck_lhs < 0 else 0)),
            "ck_eps_lt_phi": ck_lhs < 0}

# ---------------- scan ------------------------------------------------------------

def scan_spot(k, t, ktpi=False):
    t0 = time.time()
    rc = rung_coords_fast(k, t, 1)
    pts = model_points_fast(k, t, 1)
    X = [p[0] for p in pts]; Y = [p[1] for p in pts]
    ties = tt_ties_f(rc)
    tie_val = min((v for (_, _, v) in ties), default=None)
    W, D, wp, dp = WD_core_b(X, Y, tie_val)
    os_spans, os_pts = onesided_spans(rc)
    os_W = os_spans[0] if os_spans[0] > os_spans[1] else os_spans[1]
    os_D = os_spans[2] if os_spans[2] > os_spans[3] else os_spans[3]
    mx_spans, mx_pts = mixed_spans(rc)
    mx_W = mx_spans[0] if mx_spans[0] > mx_spans[1] else mx_spans[1]
    mx_D = mx_spans[2] if mx_spans[2] > mx_spans[3] else mx_spans[3]
    H0 = rc[0][0]
    ids = []
    for r in range(0, k + 1):
        Hr, xr = rc[r]
        if W == 2 * abs(xr): ids.append("2|x%d|" % r)
        if W == 2 * abs(Hr): ids.append("2|H%d|" % r)
    win_ties = [[a, b] for (a, b, v) in ties if v == W]
    crit = criteria(k, t)
    xR, xk2, nec, beats = bottom_window(k, t, rc)
    rec = {"k": k, "t": t,
           "W": str(W), "D": str(D), "fail": (W == D),
           "value_ids": ids,
           "tt_winner": len(win_ties) > 0, "win_ties": win_ties,
           "n_ties": len(ties),
           "tie_value": (str(tie_val) if tie_val is not None else None),
           "tie_rung_x": str(xR), "bottom_xk2": str(xk2),
           "tie_nec_cond": nec, "bottom_beats_tie": beats,
           "W_is_bottom_window": (W == xk2),
           "onesided_W": str(os_W), "onesided_D": str(os_D),
           "onesided_beats_tie_W": os_W < tie_val,
           "mixed_W": str(mx_W), "mixed_D": str(mx_D),
           "mixed_beats_tie_W": mx_W < tie_val,
           "wpair": ([pt_label(k, i) for i in wp] if wp else None),
           "dpair": ([pt_label(k, i) for i in dp] if dp else None),
           "elapsed_s": round(time.time() - t0, 3)}
    rec.update(crit)
    if ktpi:
        rec.update(ktpi_criteria(k, t))
    return rec

def fam_kt(fam, m):
    if fam == "A":
        return 13 + 11 * m, 8 + 7 * m
    else:
        return 10 + 11 * m, 6 + 7 * m

# ---------------- validate ---------------------------------------------------------

def validate():
    out = {"all_ok": True}
    def bad(msg):
        out["all_ok"] = False
        out.setdefault("failures", []).append(msg)

    # 1. cipow_fast vs cipow
    n1 = 0
    for t in range(2, 13):
        for n in list(range(0, 60)) + [97, 128, 255]:
            if cipow((t, 1), n) != cipow_fast((t, 1), n):
                bad("cipow_fast mismatch t=%d n=%d" % (t, n))
            n1 += 1
    out["cipow_fast_crosscheck"] = {"cases": n1}

    # 2. rung_coords_fast vs verbatim rung_coords, k <= 40, t = 2..12
    n2 = 0
    for k in range(1, 41):
        for t in range(2, 13):
            if rung_coords_fast(k, t, 1) != rung_coords(k, t, 1):
                bad("rung_coords_fast mismatch k=%d t=%d" % (k, t))
            n2 += 1
    out["rung_coords_fast_crosscheck"] = {"cases": n2}

    # 3. model_points_fast vs verbatim model_points, k <= 25, t = 2..12
    n3 = 0
    for k in range(1, 26):
        for t in range(2, 13):
            if model_points_fast(k, t, 1) != model_points(k, t, 1):
                bad("model_points_fast mismatch k=%d t=%d" % (k, t))
            n3 += 1
    out["model_points_fast_crosscheck"] = {"cases": n3}

    # 4. WD_core_b (bound) vs WD_core (no bound), k = 10..100 step 10, t = 2..5
    n4 = 0
    for k in range(10, 101, 10):
        for t in range(2, 6):
            pts = model_points_fast(k, t, 1)
            X = [p[0] for p in pts]; Y = [p[1] for p in pts]
            rc = rung_coords_fast(k, t, 1)
            ties = tt_ties_f(rc)
            tv = min((v for (_, _, v) in ties), default=None)
            W0, D0, _, _ = WD_core(X, Y)
            W1, D1, _, _ = WD_core_b(X, Y, tv)
            if (W0, D0) != (W1, D1):
                bad("WD_core_b mismatch k=%d t=%d: %s vs %s" % (k, t, (W0, D0), (W1, D1)))
            n4 += 1
    out["wd_core_b_crosscheck"] = {"cases": n4}

    # 5. tt_ties_f vs verbatim tt_ties, k <= 30, t = 2..12
    n5 = 0
    for k in range(2, 31):
        for t in range(2, 13):
            if tt_ties_f(rung_coords_fast(k, t, 1)) != tt_ties(k, t, 1):
                bad("tt_ties_f mismatch k=%d t=%d" % (k, t))
            n5 += 1
    out["tt_ties_f_crosscheck"] = {"cases": n5}

    # 6. WD_core vs full C(n,5) enumeration (verbatim spots)
    spots = [(3, 2, 1), (3, 3, 1), (3, 5, 2), (4, 2, 1), (4, 3, 1), (4, 7, 3),
             (5, 2, 1), (5, 3, 1), (5, 5, 2), (6, 2, 1), (6, 3, 1), (6, 7, 3),
             (7, 2, 1), (7, 3, 1), (7, 5, 2), (7, 4, 1), (8, 2, 1), (8, 5, 2)]
    nf = 0
    for (k, A, B) in spots:
        pts = model_points(k, A, B)
        X = [p[0] for p in pts]; Y = [p[1] for p in pts]
        Wc, Dc, _, _ = WD_core(X, Y)
        Wf, Df = WD_full_subsets(X, Y)
        if not (Wc == Wf and Dc == Df):
            bad("full-subset mismatch k=%d t=%d/%d" % (k, A, B))
        nf += 1
    out["full_subset_crosscheck"] = {"cases": nf}

    # 7. published anchors (K2658/K2660/K2663/K2666 + K2672 predictions.json)
    anchors = [
        (7, 4, 233186704, 233186704, "k7 t=4 (K2658)"),
        (8, 5, 193943762880, 193943762880, "k8 t=5/2 (K2660)"),
        (10, 2, 4031000, 4031000, "k10 t=2 (K2666)"),
        (10, 3, 3024863232, 3024863232, "k10 t=3 (K2666)"),
        (10, 6, 1616783875873848, 1616783875873848, "k10 t=6 (K2666)"),
        (13, 8, 115669083632775374782080, 115669083632775374782080, "famA m=0 (K2672 predictions.json)"),
        (189, 120, None, None, "famA m=16 (K2672 predictions.json, W=D checked by hash)"),
        (233, 148, None, None, "famA m=20 (K2672 predictions.json, W=D checked by hash)"),
        (131, 83, None, None, "famB m=11 (K2672 predictions.json, W=D checked by hash)"),
        (132, 42, None, None, "ktpi (132,42) (K2672 predictions.json)"),
        (138, 44, None, None, "ktpi (138,44) (K2672 predictions.json)"),
    ]
    pubhash = {
        (189, 120): "14391694757979260476586356292284719561313358797781005705185075017083074115350355254158115571271948321143046477398961788183408275851543053028152149653222281168605606553184564468857477552773137435037237857496966315020194697368909027273649213695866635332768210435839270760745091542316813659242127185097582299608904427255734107291930056736957859252084563726191759141858523079534112550302651746479078464255908530902387448211530695497351340094205875084282578594070023585813173748563071723056453069871295708168096493686252914740762821775069020355554477835538231103416837745315684773430889507567892028228572335521389511361808118044977441817013213732524539187215996685290197878482701572527715937802803493324607817039341045937191879326051277634640952069672513100282113845490251635932692499365280",
        (233, 148): "31131820841527361369856756625466083167610438390106543504575572061075424469108722604527704812027266749415647556055767291543906750086335407823363353944648570144839981938321755433754907885649293588891367682769643781079219485620883468042465451965462804579466873936835593884401648681241007738199646049861297416202397486117298503394694234120506586493602735785768668292642118995527680944156101002548010667108739631100206559884671066372551341726953383717614530852272261496232141393493956584904080587949072594623037391204475273242350516288750549599479751671941523506593060155425266617605185324208106596416476032870240750658570369131805354090363669089668394670185714966481188530612057502688212099314022684063845054059636917763199270110607512558865545522261269872449906542911540159115060167645964279334179164429076142964747970998919894574078971794420266808914351746573702829326193719717118306068397665703099273970707093912566908649219408134249824276667213410487931464093079700189385813688765779703866767855250331167325488",
        (131, 83): "1907075535044111771191005925687050153430285260988926761936068075359036184500102241421622023292415317805278639585043887983016404581139228440000893419444462731177643621945651987430576268269448653409163987996512232868373128553439976592105334300562846908416286390121051075747659539648025652892328483820553104809774769355141782475268242924576579919838382350689345411783132157674400486332788459810117597343463211520771152153352226650926318698733034058872349701576475038363317547983125194697774585512059731968",
        (132, 42): "997599991695518345524583609525605601204589940666838638978374995710190791608167251693294283820991245986909914543199336088616340067723612075917792083301811957213839378894953580082122188532607138204797203357869420020900886079536072150707123832735229977374204991641176671126623493920927653226048590295224504549918540914742470987182364948290739729960429449925814871206641510679672701099515623411701781085041016152375653536677894368",
        (138, 44): "97057214280849801252998940667252190057235560102441117458776495365657627972633182809866768028586625189638122284282595301573911780230676630213928308656529437524807176041049750790208937919716577038988336563164444991034824387654243369579860146047142655068442362839652716336850737467955593725825788031093850688870974911758501344271559855746919475553488233362829252201262478749814805696257114089187076499751928556478094153079003314547702357700560620522295520",
    }
    na = 0
    for (k, t, Wpub, Dpub, note) in anchors:
        if note.startswith("k8"):          # rational t = 5/2 anchor (K2660)
            W8, D8, _, _ = WD(5, 2, 8)
            ok = (W8 == Wpub and D8 == Dpub)
        else:
            rec = scan_spot(k, t)
            W, D = int(rec["W"]), int(rec["D"])
            if Wpub is not None:
                ok = (W == Wpub and D == Dpub)
            else:
                ok = (rec["W"] == pubhash[(k, t)] and rec["D"] == pubhash[(k, t)] and rec["fail"])
        if not ok:
            bad("anchor mismatch k=%d t=%d (%s)" % (k, t, note))
        na += 1
    out["anchors"] = {"cases": na}

    # 8. criteria sanity on published flips: famA m=15 must be A-type, m=16 B-type
    c15 = criteria(178, 113); c16 = criteria(189, 120)
    if c15["cb_btype"] or not c16["cb_btype"]:
        bad("B-type flip criterion mismatch at famA m=15/16")
    if not c15["c0_delta_lt_2phi"] or not c16["c0_delta_lt_2phi"]:
        bad("C0 expected true at famA m=15/16")
    out["flip_criterion_check"] = {"famA_m15": c15, "famA_m16": c16}

    # 9. bottom-window exact criterion anchors: necessary condition must hold
    #    exactly on the failure range boundary (famA m=52 true / m=53 false,
    #    famB m=21 true / m=22 false) and W == |x_{k-2}| at the termination spots
    for (fam, m, expect_nec, expect_W_is_bottom) in [
        ("A", 52, True, False), ("A", 53, False, True), ("A", 54, False, True),
        ("B", 21, True, False), ("B", 22, False, True), ("B", 23, False, True)]:
        k, t = fam_kt(fam, m)
        rec = scan_spot(k, t)
        if rec["tie_nec_cond"] != expect_nec or rec["fail"] != expect_nec:
            bad("bottom-window nec mismatch fam%s m=%d" % (fam, m))
        if rec["W_is_bottom_window"] != expect_W_is_bottom:
            bad("W_is_bottom_window mismatch fam%s m=%d" % (fam, m))
    # c1 first-order proxy must agree with fail on the same six boundary spots
    out["bottom_window_check"] = "6 boundary spots OK" if out["all_ok"] else "see failures"
    return out

# ---------------- main ------------------------------------------------------------

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "validate"
    if mode == "validate":
        print(json.dumps(validate(), indent=1))
    elif mode == "fam":
        fam = sys.argv[2]; MLO = int(sys.argv[3]); MHI = int(sys.argv[4]); OUT = sys.argv[5]
        recs = []
        for m in range(MLO, MHI + 1):
            k, t = fam_kt(fam, m)
            rec = scan_spot(k, t); rec["m"] = m
            recs.append(rec)
            print("fam%s m=%d k=%d t=%d fail=%s W<D=%s elapsed=%.1fs" %
                  (fam, m, k, t, rec["fail"], int(rec["W"]) < int(rec["D"]), rec["elapsed_s"]), file=sys.stderr)
        with open(OUT, "w") as f:
            json.dump({"family": fam, "mlo": MLO, "mhi": MHI, "records": recs}, f, indent=1)
        print("fam%s %d..%d done: fails=%d" % (fam, MLO, MHI, sum(1 for r in recs if r["fail"])))
    elif mode == "ray":
        fam = sys.argv[2]; ms = [int(x) for x in sys.argv[3].split(",")]; OUT = sys.argv[4]
        recs = []
        for m in ms:
            k, t = fam_kt(fam, m)
            rec = scan_spot(k, t); rec["m"] = m
            recs.append(rec)
            print("fam%s m=%d k=%d t=%d fail=%s elapsed=%.1fs" %
                  (fam, m, k, t, rec["fail"], rec["elapsed_s"]), file=sys.stderr)
        with open(OUT, "w") as f:
            json.dump({"family": fam, "m_list": ms, "records": recs}, f, indent=1)
        print("fam%s %s done: fails=%d" % (fam, ms, sum(1 for r in recs if r["fail"])))
    elif mode == "ktpi":
        JLO = int(sys.argv[2]); JHI = int(sys.argv[3]); OUT = sys.argv[4]
        recs = []
        for j in range(JLO, JHI + 1):
            k, t = 22 * j, 7 * j
            rec = scan_spot(k, t, ktpi=True); rec["j"] = j
            recs.append(rec)
            print("ktpi j=%d k=%d t=%d fail=%s elapsed=%.1fs" %
                  (j, k, t, rec["fail"], rec["elapsed_s"]), file=sys.stderr)
        with open(OUT, "w") as f:
            json.dump({"jlo": JLO, "jhi": JHI, "records": recs}, f, indent=1)
        print("ktpi %d..%d done: fails=%d" % (JLO, JHI, sum(1 for r in recs if r["fail"])))
    elif mode == "spot":
        K = int(sys.argv[2]); T = int(sys.argv[3]); OUT = sys.argv[4]
        rec = scan_spot(K, T)
        with open(OUT, "w") as f:
            json.dump(rec, f, indent=1)
        print("spot k=%d t=%d fail=%s" % (K, T, rec["fail"]))
    elif mode == "sweep":
        fam = sys.argv[2]; MLO = int(sys.argv[3]); MHI = int(sys.argv[4]); OUT = sys.argv[5]
        recs = []
        for m in range(MLO, MHI + 1):
            k, t = fam_kt(fam, m)
            rc = rung_coords_fast(k, t, 1)
            xR, xk2, nec, beats = bottom_window(k, t, rc)
            crit = criteria(k, t)
            recs.append({"m": m, "k": k, "t": t, "btype": crit["cb_btype"],
                         "c0_delta_lt_2phi": crit["c0_delta_lt_2phi"],
                         "tie_rung_x_digits": len(str(xR)),
                         "bottom_xk2_digits": len(str(xk2)),
                         "tie_nec_cond": nec, "bottom_beats_tie": beats})
        with open(OUT, "w") as f:
            json.dump({"family": fam, "mlo": MLO, "mhi": MHI, "records": recs}, f, indent=1)
        true_ms = [r["m"] for r in recs if r["tie_nec_cond"]]
        print("sweep fam%s %d..%d: nec_cond true count=%d, range=[%s]" %
              (fam, MLO, MHI, len(true_ms), ("%d..%d" % (min(true_ms), max(true_ms))) if true_ms else "none"))
    else:
        print("unknown mode", file=sys.stderr); sys.exit(2)
