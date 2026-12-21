#!/usr/bin/env python3
"""paircorner_verify.py — pair-corner lemma + k-ladder equality-subset
classification + winner-is-TT reduction: exact machine verification kit
(fast lane s11, 1815Z session, claim 2026-12-19-1815z-paircorner-claim).

THEORY UNDER TEST (hand-proved in proof.md; this kit machine-verifies):

[Lemma PC] For ANY finite point set S (any size >= 2), with
  W(S) = max(xspan, yspan),  D(S) = max(uspan, vspan),  u = x-y, v = x+y:
  (a) W(S) <= D(S) for every S  (per-subset inequality; hence W <= D globally).
  (b) W(S) = D(S)  <=>  S contains an axis-parallel "corner pair" {p,q}:
      H-kind: y_p = y_q, p attains BOTH max-u and max-v, q attains BOTH
              min-u and min-v;  gap = x_p - x_q;
      V-kind: x_p = x_q, p attains min-u and max-v, q attains max-u and
              min-v;  gap = y_p - y_q.
      Then W(S) = D(S) = gap and S lies in the (u,v)-box
      [u_q,u_p] x [v_q,v_p] (H) resp. [u_p,u_q] x [v_q,v_p]... (V: the box
      spanned by the two corner points in the (u,v) plane).

[Corollary PC1] W <= D globally. At a failure (W = D) every D-winner subset
  is an equality subset (W(S*) = D(S*) = W = D).

[Theorem EQ] (k-ladder model, rational t > 1 so phi/pi is irrational; covers
  all integer spots t >= 2) Every equality 5-subset is of one of two types:
  (H) corner pair = same-rung same-side horizontal pair@R. Its (u,v)-square
      contains exactly: the pair itself, the rung-0 point on the SAME side
      (always inside: |x_R|+|H_R| >= H_0), and the same-side pair of any
      partner rung r with f_r <= f_R and g_r <= g_R
      (f_c = |x_c|-|H_c|, g_c = |x_c|+|H_c|). An equality subset is the
      corner pair plus ANY 3 of those available points: the TT cluster
      {rung-0 same side, pair@r, pair@R} when exactly one partner rung
      exists, or rung-0-free combinations when >= 2 partner rungs exist.
      Value = 2|x_R|. The TT cluster is an equality subset for EVERY rung
      pair with g_r <= g_R (= K2669's (T1)); K2669's (T2) is VACUOUS:
      2*x_R + min(h_R, h_{r'}) >= H_0 always holds (labels |x|-ordered).
  (V) corner pair = same-rung vertical pair@R. Its square contains only
      partner points (x_c, +-H_c) whose x-sign equals the pair's x-sign and
      |x_c| >= max(|x_R|, |H_R|) (equivalently f_c >= f_R and g_c <= g_R).
      Rung-0 points are never inside. A 5-subset needs >= 3 partner points,
      i.e. >= 2 distinct partner rungs. Value = 2|H_R|.

[Theorem RED] If a failure's D-winner is H-type, then W = D = minTT and the
  TT cluster is a simultaneous W- and D-winner (tt_winner). Hence
  winner-is-TT <=> no V-type failure. At k = 2 only two rungs exist, V-type
  is impossible, so winner-is-TT holds unconditionally at k = 2.

Model machinery (cipow / model_points / rung_coords / WD_core / tt_ties /
structure_spans) is VERBATIM from the K2672 kit
research/experiments/intfail-census-k60t500-1345z-20261219/scripts/intfail_census_ext.py
(itself carrying WD_core verbatim from the K2666 kit, validated there
against full C(n,5) enumeration and published anchors).

All arithmetic is exact (Python integers); no floats in decision paths.
Deterministic: fixed seeds, sorted iteration, sort_keys JSON.

Modes:
  lemma      -> Lemma PC brute force (integer grids + constructed configs)
  model      -> Theorem EQ brute force over ALL 5-subsets at model spots
  grid       -> invariants + W/D/minTT/minV + converse constructions,
                k = 2..24 x t = 2..40
  failures   -> the 518 census failures (K2672 census-merged.json):
                recompute + RED certificates + V-margins
  anchors    -> published anchors + WD_core vs full-subset crosscheck
"""
import sys, json, random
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
    if i < 2:
        return "r0%s" % ("+" if i == 0 else "-")
    r = (i - 2) // 4 + 1
    s = (i - 2) % 4
    sx = "+" if s in (0, 1) else "-"
    sy = "+" if s in (0, 2) else "-"
    return "r%d(%s%s)" % (r, sx, sy)

# ---------------- Theorem TT tie structures (verbatim, K2669/K2672 kit) ----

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

# ---------------- pair-corner machinery (new, this kit) ---------------------

def spans_WD(S):
    """(W(S), D(S)) of a point list S = [(x,y),...] (exact)."""
    X = [p[0] for p in S]; Y = [p[1] for p in S]
    xs = max(X) - min(X); ys = max(Y) - min(Y)
    U = [X[i] - Y[i] for i in range(len(S))]
    V = [X[i] + Y[i] for i in range(len(S))]
    us = max(U) - min(U); vs = max(V) - min(V)
    return (xs if xs > ys else ys), (us if us > vs else vs)

def corner_pairs(S):
    """All corner pairs of S (Lemma PC). Returns list of tuples
    (i, j, kind, gap) with i<j indices into S, kind in {'H','V'}.
    H: y_i = y_j and one member attains BOTH max-u and max-v while the
       other attains BOTH min-u and min-v.
    V: x_i = x_j and one member attains min-u & max-v while the other
       attains max-u & min-v."""
    n = len(S)
    U = [p[0] - p[1] for p in S]
    V = [p[0] + p[1] for p in S]
    umin = min(U); umax = max(U); vmin = min(V); vmax = max(V)
    out = []
    for i in range(n):
        for j in range(i + 1, n):
            if S[i][1] == S[j][1]:
                for (a, b) in ((i, j), (j, i)):
                    if U[a] == umax and V[a] == vmax and U[b] == umin and V[b] == vmin:
                        out.append((i, j, 'H', abs(S[i][0] - S[j][0])))
                        break
            if S[i][0] == S[j][0]:
                for (a, b) in ((i, j), (j, i)):
                    if U[a] == umin and V[a] == vmax and U[b] == umax and V[b] == vmin:
                        out.append((i, j, 'V', abs(S[i][1] - S[j][1])))
                        break
    return out

def box_of_corner(S, i, j, kind):
    """The (u,v)-box spanned by corner pair {S[i],S[j]}: (ulo, uhi, vlo, vhi)."""
    U = [p[0] - p[1] for p in S]
    V = [p[0] + p[1] for p in S]
    ulo = min(U[i], U[j]); uhi = max(U[i], U[j])
    vlo = min(V[i], V[j]); vhi = max(V[i], V[j])
    return ulo, uhi, vlo, vhi

def in_box(S, p, box):
    ulo, uhi, vlo, vhi = box
    u = p[0] - p[1]; v = p[0] + p[1]
    return ulo <= u <= uhi and vlo <= v <= vhi

# ---------------- model metadata --------------------------------------------

def rung_of(k, gidx):
    return 0 if gidx < 2 else (gidx - 2) // 4 + 1

def signs_of(k, gidx):
    """(sx, sy) with x-coord = sx*x_r, y-coord = sy*H_r; rung 0: (0, +-1)."""
    if gidx < 2:
        return (0, 1 if gidx == 0 else -1)
    s = (gidx - 2) % 4
    sx = 1 if s in (0, 1) else -1
    sy = 1 if s in (0, 2) else -1
    return (sx, sy)

def mags(rc):
    """Per-rung magnitudes X[r], Hh[r], f[r], g[r] for r = 0..k (rung 0:
    X=0, Hh=H0, f=-H0, g=+H0)."""
    X = []; Hh = []; f = []; g = []
    for (Hr, xr) in rc:
        X.append(abs(xr)); Hh.append(abs(Hr))
        f.append(abs(xr) - abs(Hr)); g.append(abs(xr) + abs(Hr))
    return X, Hh, f, g

# ---------------- classification of an equality subset (Theorem EQ) ---------

def classify_eq(k, pts, rc, idx):
    """Classify equality 5-subset given by global indices idx.
    Returns a dict with per-corner-pair checks and the composition check.
    All checks exact; 'issues' collects any classification violation."""
    S = [pts[i] for i in idx]
    X, Hh, f, g = mags(rc)
    H0 = rc[0][0]
    issues = []
    cps = corner_pairs(S)
    if not cps:
        issues.append("no_corner_pair")
        return {"issues": issues}
    W_S, D_S = spans_WD(S)
    kinds_ok = []
    n_cross = 0
    for (i, j, kind, gap) in cps:
        gi, gj = idx[i], idx[j]
        ri, rj = rung_of(k, gi), rung_of(k, gj)
        sxi, syi = signs_of(k, gi)
        sxj, syj = signs_of(k, gj)
        if ri != rj or ri == 0:
            n_cross += 1
            issues.append("corner_not_same_rung:%s:%d,%d" % (kind, ri, rj))
            continue
        R = ri
        if kind == 'H':
            if not (syi == syj and sxi == -sxj):
                issues.append("H_corner_sign_pattern_r%d" % R)
                continue
            if gap != 2 * X[R] or W_S != 2 * X[R] or D_S != 2 * X[R]:
                issues.append("H_value_mismatch_r%d" % R)
                continue
        else:
            if not (sxi == sxj and syi == -syj):
                issues.append("V_corner_sign_pattern_r%d" % R)
                continue
            if gap != 2 * Hh[R] or W_S != 2 * Hh[R] or D_S != 2 * Hh[R]:
                issues.append("V_value_mismatch_r%d" % R)
                continue
        # corner pair is same-rung with the right sign pattern and value.
        box = box_of_corner(S, i, j, kind)
        # structure prediction for every point of S
        others = [p for p in range(5) if p not in (i, j)]
        ok_struct = True
        comp = {"r0_same": 0, "r0_opp": 0, "partner": 0, "other": 0}
        for p in others:
            gp = idx[p]
            rp = rung_of(k, gp)
            sx, sy = signs_of(k, gp)
            actual = in_box(S, S[p], box)
            if kind == 'H':
                side_R = syi  # sign pattern of the pair's y-slot
                # y-sign of pair points: side_R * sign(H_R)
                ysign_pair = side_R * (1 if rc[R][0] > 0 else -1)
                if rp == 0:
                    predicted = (sy == ysign_pair)  # rung-0 same side in, opp out
                    comp["r0_same" if predicted else "r0_opp"] += 1
                else:
                    ysign_p = sy * (1 if rc[rp][0] > 0 else -1)
                    same_side = (ysign_p == ysign_pair)
                    predicted = same_side and (f[rp] <= f[R]) and (g[rp] <= g[R])
                    comp["partner" if predicted else "other"] += 1
            else:
                xsign_pair = sxi * (1 if rc[R][1] > 0 else -1)
                if rp == 0:
                    predicted = False
                    comp["r0_opp"] += 1
                else:
                    xsign_p = sx * (1 if rc[rp][1] > 0 else -1)
                    predicted = (xsign_p == xsign_pair) and (X[rp] >= max(X[R], Hh[R]))
                    comp["partner" if predicted else "other"] += 1
            if predicted != actual:
                ok_struct = False
                issues.append("box_vs_structure:%s:r%d:pt%d" % (kind, R, gp))
        # composition check: the 3 non-corner points must all be from the
        # square's available points. H: {rung-0 same-side point} union
        # same-side partner points (rung-0 optional: with >= 2 partner
        # rungs a 5-subset can take 3 partner points and no rung-0 point).
        # V: partner points only (rung-0 never inside a vertical square).
        if kind == 'H':
            good = (comp["r0_opp"] == 0 and comp["other"] == 0
                    and comp["r0_same"] + comp["partner"] == 3
                    and comp["r0_same"] <= 1)
        else:
            good = (comp["r0_same"] == 0 and comp["r0_opp"] == 0
                    and comp["partner"] == 3 and comp["other"] == 0)
        if not good:
            ok_struct = False
            issues.append("composition:%s:r%d:%s" % (kind, R, json.dumps(comp, sort_keys=True)))
        if ok_struct:
            kinds_ok.append(kind)
    return {"n_corner": len(cps), "kinds_ok": sorted(set(kinds_ok)),
            "n_cross_rung": n_cross, "issues": issues,
            "W_S": str(W_S), "D_S": str(D_S)}

# ---------------- vertical configs (Theorem EQ (V)) -------------------------

def vconfigs(k, rc):
    """All vertical configurations: (R, partners, value=2*Hh_R) for rungs R
    with >= 2 distinct partner rungs c != R, partner iff
    f_c >= f_R and g_c <= g_R (equivalently X_c >= max(X_R, Hh_R))."""
    X, Hh, f, g = mags(rc)
    out = []
    for R in range(1, k + 1):
        partners = [c for c in range(1, k + 1)
                    if c != R and f[c] >= f[R] and g[c] <= g[R]]
        if len(partners) >= 2:
            out.append((R, partners, 2 * Hh[R]))
    return out

def hpartner(k, rc, R, c):
    """H-type partner predicate f_c <= f_R and g_c <= g_R."""
    X, Hh, f, g = mags(rc)
    return f[c] <= f[R] and g[c] <= g[R]

# ---------------- mode: lemma ------------------------------------------------

def cmd_lemma():
    rng = random.Random(20261219)
    out = {"A1_grid5": {}, "A2_small_sizes": {}, "A3_constructed": {},
           "A4_random": {}, "all_ok": True}
    # A1: all 5-subsets of {0..5}^2
    grid = [(x, y) for x in range(6) for y in range(6)]
    n_eq = 0; n_sub = 0; bad = 0; wled = 0
    for idx in combinations(range(len(grid)), 5):
        S = [grid[i] for i in idx]
        W, D = spans_WD(S)
        n_sub += 1
        if W > D: wled += 1
        cps = corner_pairs(S)
        eq = (W == D)
        if eq == (len(cps) > 0):
            if eq:
                n_eq += 1
                if any(cp[3] != W for cp in cps): bad += 1
        else:
            bad += 1
    out["A1_grid5"] = {"n_subsets": n_sub, "n_eq": n_eq, "bad": bad,
                       "W_gt_D_violations": wled}
    if bad or wled: out["all_ok"] = False
    # A2: all subsets of sizes 2..7 of {0..3}^2
    grid2 = [(x, y) for x in range(4) for y in range(4)]
    tot = {"n": 0, "n_eq": 0, "bad": 0}
    for size in range(2, 8):
        for idx in combinations(range(len(grid2)), size):
            S = [grid2[i] for i in idx]
            W, D = spans_WD(S)
            tot["n"] += 1
            cps = corner_pairs(S)
            eq = (W == D)
            if eq == (len(cps) > 0):
                if eq:
                    tot["n_eq"] += 1
                    if any(cp[3] != W for cp in cps): tot["bad"] += 1
            else:
                tot["bad"] += 1
    out["A2_small_sizes"] = tot
    if tot["bad"]: out["all_ok"] = False
    # A3: constructed corner configs (both directions of the lemma)
    nH = 0; nV = 0; badH = 0; badV = 0
    for _ in range(20000):
        # H config
        a = rng.randint(1, 20); h = rng.randint(-20, 20)
        cand = [(x, y) for x in range(-a, a + 1) for y in range(h - a, h + a + 1)
                if abs(x) + abs(y - h) <= a and not (abs(x) == a and y == h)]
        if len(cand) < 3: continue
        pick = rng.sample(cand, 3)
        S = [(a, h), (-a, h)] + pick
        W, D = spans_WD(S)
        cps = corner_pairs(S)
        nH += 1
        if not (W == D == 2 * a and any(cp[2] == 'H' and cp[3] == 2 * a for cp in cps)):
            badH += 1
        # V config
        b = rng.randint(1, 20); w = rng.randint(-20, 20)
        cand = [(x, y) for x in range(w - b, w + b + 1) for y in range(-b, b + 1)
                if abs(x - w) + abs(y) <= b and not (x == w and abs(y) == b)]
        if len(cand) < 3: continue
        pick = rng.sample(cand, 3)
        S = [(w, b), (w, -b)] + pick
        W, D = spans_WD(S)
        cps = corner_pairs(S)
        nV += 1
        if not (W == D == 2 * b and any(cp[2] == 'V' and cp[3] == 2 * b for cp in cps)):
            badV += 1
    out["A3_constructed"] = {"n_H": nH, "bad_H": badH, "n_V": nV, "bad_V": badV}
    if badH or badV: out["all_ok"] = False
    # A4: random 5-subsets of {0..15}^2
    grid3 = [(x, y) for x in range(16) for y in range(16)]
    n = 0; n_eq = 0; bad = 0; wled = 0
    for _ in range(200000):
        idx = rng.sample(range(len(grid3)), 5)
        S = [grid3[i] for i in idx]
        W, D = spans_WD(S)
        n += 1
        if W > D: wled += 1
        cps = corner_pairs(S)
        eq = (W == D)
        if eq == (len(cps) > 0):
            if eq:
                n_eq += 1
                if any(cp[3] != W for cp in cps): bad += 1
        else:
            bad += 1
    out["A4_random"] = {"n": n, "n_eq": n_eq, "bad": bad, "W_gt_D_violations": wled}
    if bad or wled: out["all_ok"] = False
    return out

# ---------------- mode: model --------------------------------------------------

def cmd_model():
    spots = [(k, t, 1) for k in range(2, 7) for t in range(2, 11)]
    spots += [(k, t, 1) for k in (7, 8) for t in range(2, 7)]
    spots += [(2, 5, 2), (2, 7, 3), (3, 5, 2), (3, 7, 3), (4, 5, 2), (4, 8, 3),
              (5, 7, 3), (6, 5, 2), (4, 7, 3), (6, 7, 3)]
    out = {"spots": [], "all_ok": True, "n_eq_total": 0, "n_H": 0, "n_V": 0,
           "n_both": 0, "n_pred_mismatch": 0, "n_red_violation": 0}
    for (k, A, B) in spots:
        pts = model_points(k, A, B)
        n = len(pts)
        X = [p[0] for p in pts]; Y = [p[1] for p in pts]
        U = [X[i] - Y[i] for i in range(n)]
        V = [X[i] + Y[i] for i in range(n)]
        rc = rung_coords(k, A, B)
        eqsubs = []
        for idx in combinations(range(n), 5):
            xs = ys = us = vs = None
            xlo = xhi = X[idx[0]]; ylo = yhi = Y[idx[0]]
            ulo = uhi = U[idx[0]]; vlo = vhi = V[idx[0]]
            for i in idx:
                xi = X[i]; yi = Y[i]; ui = U[i]; vi = V[i]
                if xi < xlo: xlo = xi
                elif xi > xhi: xhi = xi
                if yi < ylo: ylo = yi
                elif yi > yhi: yhi = yi
                if ui < ulo: ulo = ui
                elif ui > uhi: uhi = ui
                if vi < vlo: vlo = vi
                elif vi > vhi: vhi = vi
            W = xhi - xlo if (xhi - xlo) >= (yhi - ylo) else (yhi - ylo)
            D = uhi - ulo if (uhi - ulo) >= (vhi - vlo) else (vhi - vlo)
            if W == D:
                eqsubs.append(idx)
        rec = {"k": k, "t": ("%d" % A if B == 1 else "%d/%d" % (A, B)),
               "n_eq": len(eqsubs), "n_H": 0, "n_V": 0, "n_issue_subsets": 0}
        for idx in eqsubs:
            cl = classify_eq(k, pts, rc, idx)
            if cl["issues"]:
                rec["n_issue_subsets"] += 1
                rec.setdefault("issue_detail", []).append(
                    {"idx": list(idx), "issues": cl["issues"]})
            if 'H' in cl["kinds_ok"]: rec["n_H"] += 1
            if 'V' in cl["kinds_ok"]: rec["n_V"] += 1
            if 'H' in cl["kinds_ok"] and 'V' in cl["kinds_ok"]: out["n_both"] += 1
        out["n_eq_total"] += len(eqsubs)
        out["n_H"] += rec["n_H"]; out["n_V"] += rec["n_V"]
        # W, D, ties, vconfigs, prediction
        W, D, wp, dp = WD_core(X, Y)
        ties = tt_ties(k, A, B)
        vcs = vconfigs(k, rc)
        pred_eq = (len(ties) > 0) or (len(vcs) > 0)
        actual_eq = (len(eqsubs) > 0)
        rec["W"] = str(W); rec["D"] = str(D); rec["fail"] = (W == D)
        rec["n_ties"] = len(ties); rec["n_vcfg"] = len(vcs)
        rec["pred_eq"] = pred_eq; rec["actual_eq"] = actual_eq
        if pred_eq != actual_eq:
            out["n_pred_mismatch"] += 1
            rec["issue_detail"] = [{"issues": ["eq_existence_prediction_mismatch"]}]
        # RED check: fail => some H-type equality subset attains value W
        if W == D:
            good = False
            for idx in eqsubs:
                S = [pts[i] for i in idx]
                if spans_WD(S)[0] == W:
                    cl = classify_eq(k, pts, rc, idx)
                    if 'H' in cl["kinds_ok"]:
                        good = True; break
            if not good:
                out["n_red_violation"] += 1
                rec.setdefault("issue_detail", []).append(
                    {"issues": ["RED_violation_no_H_type_at_W"]})
        if rec.get("issue_detail"):
            out["all_ok"] = False
        out["spots"].append(rec)
    return out

# ---------------- mode: grid ----------------------------------------------------

def cmd_grid():
    out = {"spots_compact": [], "failures": [], "all_ok": True,
           "T2_vacuity_violations": 0, "partner_char_mismatches": 0,
           "f_monotone_violations": 0, "g_unimodal_violations": 0,
           "ties_vs_T1_mismatches": 0, "cluster_construction_bad": 0,
           "vcfg_construction_bad": 0, "fail_RED_violations": 0,
           "fail_vertical_at_W": 0, "notie_failures": 0, "n_fail": 0}
    for k in range(2, 25):
        for t in range(2, 41):
            rc = rung_coords(k, t, 1)
            X, Hh, f, g = mags(rc)
            H0 = rc[0][0]
            # T2 vacuity over all rung pairs
            for a in range(1, k + 1):
                for b in range(a + 1, k + 1):
                    (rp, R) = (a, b) if X[a] <= X[b] else (b, a)
                    if 2 * X[R] + min(Hh[R], Hh[rp]) < H0:
                        out["T2_vacuity_violations"] += 1
            # partner characterization (V-type): for all ordered R != c:
            # [f_c >= f_R and g_c <= g_R] <=> [X_c >= max(X_R, Hh_R)]
            for R in range(1, k + 1):
                for c in range(1, k + 1):
                    if c == R: continue
                    lhs = (f[c] >= f[R]) and (g[c] <= g[R])
                    rhs = X[c] >= max(X[R], Hh[R])
                    if lhs != rhs:
                        out["partner_char_mismatches"] += 1
            # f strictly increasing in X; g unimodal in X
            order = sorted(range(1, k + 1), key=lambda r: X[r])
            for i in range(len(order) - 1):
                if not (f[order[i]] < f[order[i + 1]]):
                    out["f_monotone_violations"] += 1
            gseq = [g[order[i]] for i in range(len(order))]
            peak = 0
            while peak + 1 < len(gseq) and gseq[peak + 1] > gseq[peak]:
                peak += 1
            for i in range(peak, len(gseq) - 1):
                if gseq[i + 1] > gseq[i]:
                    out["g_unimodal_violations"] += 1
            # ties vs (T1)-only
            ties = tt_ties(k, t, 1)
            t1pairs = set()
            for a in range(1, k + 1):
                for b in range(a + 1, k + 1):
                    (rp, R) = (a, b) if X[a] <= X[b] else (b, a)
                    if g[rp] <= g[R]:
                        t1pairs.add((rp, R))
            if set((a, b) for (a, b, v) in ties) != t1pairs:
                out["ties_vs_T1_mismatches"] += 1
            # cluster construction for EVERY rung pair:
            # W(cluster) = 2*X_big always (T2 vacuity); D(cluster) = 2*X_big
            # <=> (T1)
            for a in range(1, k + 1):
                for b in range(a + 1, k + 1):
                    (rp, R) = (a, b) if X[a] <= X[b] else (b, a)
                    xs, ys, us, vs = structure_spans(k, t, 1, a, b)
                    W_S = xs if xs > ys else ys
                    D_S = us if us > vs else vs
                    ok = (W_S == 2 * X[R]) and ((D_S == 2 * X[R]) == (g[rp] <= g[R]))
                    if g[rp] > g[R]:
                        ok = ok and (D_S > 2 * X[R])
                    if not ok:
                        out["cluster_construction_bad"] += 1
            # vertical config construction: W = D = 2*Hh_R
            vcs = vconfigs(k, rc)
            for (R, partners, val) in vcs:
                c1, c2 = partners[0], partners[1]
                S = [(X[R], Hh[R]), (X[R], -Hh[R]),
                     (X[c1], Hh[c1]), (X[c1], -Hh[c1]), (X[c2], Hh[c2])]
                W_S, D_S = spans_WD(S)
                if W_S != val or D_S != val:
                    out["vcfg_construction_bad"] += 1
            # W, D and the reduction data
            pts = model_points(k, t, 1)
            Xp = [p[0] for p in pts]; Yp = [p[1] for p in pts]
            W, D, wp, dp = WD_core(Xp, Yp)
            minTT = min([v for (_, _, v) in ties], default=None)
            minV = min([v for (_, _, v) in vcs], default=None)
            fail = (W == D)
            rec = [k, t, 1 if fail else 0, len(ties), len(vcs),
                   1 if (minV is not None and minV > D) else 0]
            out["spots_compact"].append(rec)
            if fail:
                out["n_fail"] += 1
                win = [1 for (a, b, v) in ties if v == W]
                if not win or (minTT is not None and minTT != W):
                    out["fail_RED_violations"] += 1
                if len(ties) == 0:
                    out["notie_failures"] += 1
                if minV is not None and minV <= W:
                    out["fail_vertical_at_W"] += 1
                out["failures"].append(
                    {"k": k, "t": t, "W": str(W), "D": str(D),
                     "tt_winner": bool(win), "minTT": str(minTT) if minTT else None,
                     "minV": str(minV) if minV else None})
    if (out["T2_vacuity_violations"] or out["partner_char_mismatches"] or
        out["f_monotone_violations"] or out["g_unimodal_violations"] or
        out["ties_vs_T1_mismatches"] or out["cluster_construction_bad"] or
        out["vcfg_construction_bad"] or out["fail_RED_violations"] or
        out["fail_vertical_at_W"] or out["notie_failures"]):
        out["all_ok"] = False
    out["compact_legend"] = ("spots_compact rows: [k, t, fail, n_ties, "
                             "n_vcfg, minV_gt_D (0 = no vcfg)]")
    return out

# ---------------- mode: failures ----------------------------------------------

def cmd_failures():
    # 518 failures of the K2672 census (census-merged.json, k<=60, t<=500):
    # k=2 family t=5..500 (496) + 22 sparse.
    k2 = [(2, t) for t in range(5, 501)]
    sparse = [(10, 2), (10, 3), (44, 3), (7, 4), (19, 4), (16, 5), (10, 6),
              (38, 6), (22, 7), (13, 8), (38, 12), (21, 13), (44, 14),
              (24, 15), (50, 16), (60, 19), (32, 20), (35, 22), (43, 27),
              (46, 29), (54, 34), (57, 36)]
    spots = k2 + sparse
    out = {"n_input": len(spots), "records": [], "all_ok": True,
           "n_fail": 0, "n_tt_winner": 0, "n_red_certified": 0,
           "n_vertical_le_W": 0, "n_dpair_h_corner": 0, "n_wpair_h_corner": 0}
    k2_recs = []
    for (k, t) in spots:
        rc = rung_coords(k, t, 1)
        X, Hh, f, g = mags(rc)
        pts = model_points(k, t, 1)
        Xp = [p[0] for p in pts]; Yp = [p[1] for p in pts]
        W, D, wp, dp = WD_core(Xp, Yp)
        rec = {"k": k, "t": t, "W": str(W), "D": str(D), "fail": (W == D)}
        if W != D:
            out["all_ok"] = False
            rec["issue"] = "not_a_failure"
            out["records"].append(rec)
            continue
        out["n_fail"] += 1
        ties = tt_ties(k, t, 1)
        win_ties = [(a, b) for (a, b, v) in ties if v == W]
        rec["tt_winner"] = bool(win_ties)
        rec["win_ties"] = win_ties
        if win_ties:
            out["n_tt_winner"] += 1
        else:
            out["all_ok"] = False
        # RED certificate: every win-tie cluster is a simultaneous W/D winner
        red_ok = True
        for (a, b) in win_ties:
            xs, ys, us, vs = structure_spans(k, t, 1, a, b)
            W_S = xs if xs > ys else ys
            D_S = us if us > vs else vs
            if W_S != W or D_S != D:
                red_ok = False
        rec["red_certified"] = red_ok
        if red_ok and win_ties:
            out["n_red_certified"] += 1
        else:
            out["all_ok"] = False
        # vertical margin
        vcs = vconfigs(k, rc)
        minV = min([v for (_, _, v) in vcs], default=None)
        rec["n_vcfg"] = len(vcs)
        rec["minV"] = str(minV) if minV else None
        if minV is not None:
            rec["margin_minV_minus_W"] = str(minV - W)
            if minV <= W:
                out["n_vertical_le_W"] += 1
                out["all_ok"] = False
        # extreme-pair structure: dpair/wpair are same-rung same-side pairs
        # with gap = W (H-type corner signature)
        def hcorner(pair):
            if pair is None: return False
            (i, j) = pair
            ri, rj = rung_of(k, i), rung_of(k, j)
            sxi, syi = signs_of(k, i)
            sxj, syj = signs_of(k, j)
            return (ri == rj and ri >= 1 and syi == syj
                    and sxi == -sxj and 2 * X[ri] == W)
        rec["dpair"] = [pt_label(k, i) for i in dp] if dp else None
        rec["wpair"] = [pt_label(k, i) for i in wp] if wp else None
        if hcorner(dp): out["n_dpair_h_corner"] += 1
        else: out["all_ok"] = False
        if hcorner(wp): out["n_wpair_h_corner"] += 1
        else: out["all_ok"] = False
        if k == 2:
            k2_recs.append(rec)
        else:
            out["records"].append(rec)
    # k=2 family is uniform (checked over all 496 records): store a
    # compact summary + 3 samples instead of 496 near-identical records.
    k2_summary = {"n": len(k2_recs),
                 "t_range": [min(r["t"] for r in k2_recs), max(r["t"] for r in k2_recs)] if k2_recs else None,
                 "all_fail": all(r["fail"] for r in k2_recs),
                 "all_tt_winner": all(r["tt_winner"] for r in k2_recs),
                 "win_ties_uniform": sorted(set(tuple(map(tuple, r["win_ties"])) for r in k2_recs)),
                 "all_red_certified": all(r["red_certified"] for r in k2_recs),
                 "any_vcfg": any(r["n_vcfg"] > 0 for r in k2_recs),
                 "wpair_dpair_uniform": sorted(set((tuple(r["wpair"]), tuple(r["dpair"])) for r in k2_recs)),
                 "samples": [k2_recs[0], k2_recs[len(k2_recs)//2], k2_recs[-1]] if k2_recs else []}
    if (k2_summary["win_ties_uniform"] != [((1, 2),)] or k2_summary["any_vcfg"]
            or not k2_summary["all_red_certified"]):
        out["all_ok"] = False
    out["k2_family"] = k2_summary
    out["n_k2"] = len(k2_recs)
    out["n_sparse"] = len(out["records"])
    return out

# ---------------- mode: anchors ------------------------------------------------

def cmd_anchors():
    out = {"anchors": [], "wd_core_crosscheck": [], "all_ok": True}
    anchors = [
        (7, 4, 1, 233186704, 233186704, "k7 anchor p=17 t=4 (K2658)"),
        (8, 5, 2, 193943762880, 193943762880, "k8 anchor p=29 t=5/2 (K2660)"),
        (9, 16, 3, 2493425324926650616128, 2493425324926650616128, "k9 anchor t=16/3 (K2663)"),
        (10, 2, 1, 4031000, 4031000, "k10 t=2 (K2666)"),
        (10, 3, 1, 3024863232, 3024863232, "k10 t=3 (K2666)"),
        (10, 6, 1, 1616783875873848, 1616783875873848, "k10 t=6 (K2666)"),
        (2, 5, 1, 960, 960, "k2 t=5 (K2671 family start; TT cluster value)"),
    ]
    for (k, A, B, Wpub, Dpub, note) in anchors:
        W, D, _, _ = WD(A, B, k)
        ok = (W == Wpub and D == Dpub)
        out["anchors"].append({"k": k, "t": ("%d" % A if B == 1 else "%d/%d" % (A, B)),
                               "W": str(W), "D": str(D), "published_W": str(Wpub),
                               "published_D": str(Dpub), "ok": ok, "note": note})
        if not ok: out["all_ok"] = False
    for (k, A, B) in [(3, 2, 1), (3, 5, 2), (4, 3, 1), (5, 5, 2), (6, 2, 1), (6, 7, 3)]:
        pts = model_points(k, A, B)
        X = [p[0] for p in pts]; Y = [p[1] for p in pts]
        Wc, Dc, _, _ = WD_core(X, Y)
        Wf, Df = WD_full_subsets(X, Y)
        ok = (Wc == Wf and Dc == Df)
        out["wd_core_crosscheck"].append({"k": k, "t": "%d/%d" % (A, B),
                                          "W_ep": str(Wc), "D_ep": str(Dc),
                                          "W_full": str(Wf), "D_full": str(Df),
                                          "ok": ok})
        if not ok: out["all_ok"] = False
    return out

# ---------------- main -----------------------------------------------------------

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "lemma":
        res = cmd_lemma()
    elif mode == "model":
        res = cmd_model()
    elif mode == "grid":
        res = cmd_grid()
    elif mode == "failures":
        res = cmd_failures()
    elif mode == "anchors":
        res = cmd_anchors()
    else:
        print("usage: paircorner_verify.py {lemma|model|grid|failures|anchors}",
              file=sys.stderr)
        sys.exit(2)
    json.dump(res, sys.stdout, indent=1, sort_keys=True)
    print()

if __name__ == "__main__":
    main()
