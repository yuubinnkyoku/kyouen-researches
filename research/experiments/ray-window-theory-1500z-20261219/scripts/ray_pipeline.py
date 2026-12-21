#!/usr/bin/env python3
"""ray_pipeline.py — exact failure decision at (k,t) via window/cluster theory.

Model (verbatim semantics, K2670 kit): 4k+2 points; rung 0 (0,+-H0), rung r
(+-x_r, +-H_r), H_r + i x_r = (t-i)^(k+r)(t+i)^(k-r), H0 = m = (t^2+1)^k.
W = min over 5-subsets of max(xspan, yspan); D = same in (u,v) = (x-y, x+y).
failure <=> W == D.

THEORY (this kit; full statements and proofs in proof.md):
  L1 (circle, exact): every point satisfies X^2+Y^2 = m^2. With
      phi = arctan(1/t), the rung-r point with signs (sx,sy) sits at actual
      angle in {pi/2 +- 2r*phi, 3pi/2 +- 2r*phi}; the projective (mod pi)
      angle set is {pi/2 + 2j*phi mod pi : j = -k..k}.
  L2 (pair bound, exact identity): for points a,b at angular separation
      delta <= pi and arc midpoint mu,
      max(|x_a-x_b|,|y_a-y_b|) = 2m sin(delta/2)*max(|sin mu|,|cos mu|),
      and max >= 2m sin(delta/2) * sqrt(2)/2.  Same for (u,v) with mu
      shifted 45 degrees.  W(S) >= max over pairs in S; D(S) likewise.
  L3 (far pair): any 5-subset of the circular order contains two points
      >= 4 circular steps apart.
  TT (K2669): S = {rung-0 point, same-side horizontal pair at rung r',
      same-side horizontal pair at rung R} has W(S)=D(S)=2|x_R| iff (T1)(T2).
  CL (cluster): the two rungs rho, rho' with the smallest |x| (the rungs
      whose 2r*phi is closest to pi, and the next-closest) together with
      rung 0 form a 5-consecutive-angle window; its W = D = min-TT
      := 2 * (second-smallest |x_r|).  min-TT is always a valid TT value
      (T1/T2 auto-hold for t >= 2).
  CRITERION (conjecture, exhaustively validated k<=24 x t<=40 and
      k<=30 x t<=15 against WD_core): failure <=> min-window-W == min-TT,
      where min-window-W = min over the 4k+2 circular windows of 5
      consecutive points of max(xspan, yspan).
  CERTIFICATES (rigorous, no conjecture):
    CERT-FAIL : G4 == min-TT, where G4 = min over far pairs (L3) of the
      L2 pair distance.  Then G4 <= W_global <= min-TT <= G4 forces
      W_global = min-TT and D_global = min-TT: failure.
      Check: all far pairs with delta < d0 have g >= min-TT, where
      sin(d0/2) = sqrt(2)*sin(outer), outer = arcsin(min-TT/(2m));
      pairs with delta >= d0 have g >= min-TT by the L2 identity.
    CERT-NOFAIL : min-window-W < G4-45.  Then W_global <= min-window-W
      < G4-45 <= D_global: no failure.  Check with
      sin(d0'/2) = sqrt(2)*min-window-W/(2m) and a 0.1% safety margin.

All decision quantities are exact integers (BigInt); floats are used only
for sorting (with exact fallback) and for candidate/threshold selection
(with safety margins), never for the final comparisons.

Modes:
  spot K T          -> full JSON report for one (k,t)
  validate OUT KLO KHI TLO THI [KLO2 KHI2 TLO2 THI2]
                    -> exhaustive check vs WD_core (verbatim)
  fam A|B MMAX OUT  -> family scan m=0..MMAX, resume-safe JSONL
"""
import sys, json, math, time
sys.set_int_max_str_digits(200000)
from itertools import combinations

# ---------------- verbatim WD_core + pt_label (K2670 kit / K2666 kit) ---------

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

def pt_label(k, i):
    if i < 2:
        return "r0%s" % ("+" if i == 0 else "-")
    r = (i - 2) // 4 + 1
    s = (i - 2) % 4
    sx = "+" if s in (0, 1) else "-"
    sy = "+" if s in (0, 2) else "-"
    return "r%d(%s%s)" % (r, sx, sy)

# ---------------- build -------------------------------------------------------

def build(k, t):
    """Exact coordinates + circular order + float angle keys."""
    n2 = 2 * k
    pp = [(1, 0)] * (n2 + 1)
    pm = [(1, 0)] * (n2 + 1)
    for j in range(1, n2 + 1):
        a = pp[j - 1]
        pp[j] = (a[0] * t - a[1], a[0] + a[1] * t)
        b = pm[j - 1]
        pm[j] = (b[0] * t + b[1], b[1] * t - b[0])
    n = 4 * k + 2
    m = pp[k][0] * pp[k][0] + pp[k][1] * pp[k][1]
    xs = [0] * n; ys = [0] * n
    xs[0] = 0; ys[0] = m
    xs[1] = 0; ys[1] = -m
    rung_abs = [(0, m)]  # (|x_r|, |H_r|), r = 0..k
    for r in range(1, k + 1):
        w1 = pm[k + r]; w2 = pp[k - r]
        Hr = w1[0] * w2[0] - w1[1] * w2[1]
        xr = w1[0] * w2[1] + w1[1] * w2[0]
        rung_abs.append((xr if xr >= 0 else -xr, Hr if Hr >= 0 else -Hr))
        for s, (sx, sy) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1))):
            i = 2 + 4 * (r - 1) + s
            xs[i] = sx * xr; ys[i] = sy * Hr
    us = [xs[i] - ys[i] for i in range(n)]
    vs = [xs[i] + ys[i] for i in range(n)]
    # float angle keys (parametric; exact fallback if suspicious)
    phi = math.atan(1.0 / t)
    keys = [0.0] * n
    keys[0] = math.pi / 2; keys[1] = 3 * math.pi / 2
    for r in range(1, k + 1):
        A = 2.0 * r * phi
        sA = math.sin(A); cA = math.cos(A)
        for s, (sx, sy) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1))):
            i = 2 + 4 * (r - 1) + s
            keys[i] = math.atan2(sy * cA, -sx * sA) % (2 * math.pi)
    order = sorted(range(n), key=lambda i: keys[i])
    ks = [keys[i] for i in order]
    suspicious = any(ks[i + 1] - ks[i] < 1e-9 for i in range(n - 1)) or \
                 (ks[0] + 2 * math.pi - ks[-1] < 1e-9)
    if suspicious:
        import functools
        def half_of(i):
            return 0 if (ys[i] > 0 or (ys[i] == 0 and xs[i] > 0)) else 1
        def cmp(a, b):
            ha, hb = half_of(a), half_of(b)
            if ha != hb:
                return -1 if ha < hb else 1
            cr = xs[a] * ys[b] - ys[a] * xs[b]
            return -1 if cr > 0 else (1 if cr < 0 else 0)
        order = sorted(range(n), key=functools.cmp_to_key(cmp))
        ks = [keys[i] for i in order]
    return dict(k=k, t=t, m=m, xs=xs, ys=ys, us=us, vs=vs, keys=keys,
                order=order, ks=ks, rung_abs=rung_abs, phi=phi)

# ---------------- windows ------------------------------------------------------

def windows(B):
    n = len(B['xs']); order = B['order']
    xs = B['xs']; ys = B['ys']; us = B['us']; vs = B['vs']
    o2 = order + order
    bestW = None; bestWi = -1; bestD = None; bestDi = -1
    for i in range(n):
        p = (o2[i], o2[i + 1], o2[i + 2], o2[i + 3], o2[i + 4])
        xmin = min(xs[q] for q in p); xmax = max(xs[q] for q in p)
        ymin = min(ys[q] for q in p); ymax = max(ys[q] for q in p)
        dx = xmax - xmin; dy = ymax - ymin
        Ww = dx if dx > dy else dy
        umin = min(us[q] for q in p); umax = max(us[q] for q in p)
        vmin = min(vs[q] for q in p); vmax = max(vs[q] for q in p)
        du = umax - umin; dv = vmax - vmin
        Dw = du if du > dv else dv
        if bestW is None or Ww < bestW:
            bestW = Ww; bestWi = i
        if bestD is None or Dw < bestD:
            bestD = Dw; bestDi = i
    return bestW, bestWi, bestD, bestDi

# ---------------- TT -----------------------------------------------------------

def min_tt(B):
    """min over valid TT pairs of 2|x_R| (= 2 * second-smallest |x|, which is
    always valid for t >= 2; T1/T2 verified exactly anyway)."""
    k = B['k']; ra = B['rung_abs']; m = B['m']; phi = B['phi']
    ncand = min(14, k)
    cand = sorted(range(1, k + 1), key=lambda r: abs(math.sin(2.0 * r * phi)))[:ncand]
    cand.sort(key=lambda r: (ra[r][0], ra[r][1]))
    # exact second smallest
    val = 2 * ra[cand[1]][0]
    r1, r2 = cand[0], cand[1]
    # verify T1/T2 exactly for the record (expected always valid)
    xa, ha = ra[r1]; xb, hb = ra[r2]
    if xa <= xb:
        xp, hp, xR, hR = xa, ha, xb, hb
    else:
        xp, hp, xR, hR = xb, hb, xa, ha
    t1 = (xR + hR >= xp + hp)
    t2 = (2 * xR + min(hR, hp) >= m)
    ok = t1 and t2
    return val, r1, r2, ok, t1, t2

# ---------------- certificates ---------------------------------------------------

_SHIFT = 64

def ratio_float(a, b):
    """a/b as float for arbitrarily large ints (fixed-point division)."""
    if b == 0:
        return 0.0
    q = (a << _SHIFT) // b
    return q / float(1 << _SHIFT)

def g_exact(B, a, b):
    dx = B['xs'][a] - B['xs'][b]; dy = B['ys'][a] - B['ys'][b]
    if dx < 0: dx = -dx
    if dy < 0: dy = -dy
    return dx if dx > dy else dy

def g45_exact(B, a, b):
    du = B['us'][a] - B['us'][b]; dv = B['vs'][a] - B['vs'][b]
    if du < 0: du = -du
    if dv < 0: dv = -dv
    return du if du > dv else dv

def far_pairs_below(B, lim):
    """All pairs >= 4 circular steps apart with float angular sep < lim."""
    n = len(B['xs']); order = B['order']; ks = B['ks']
    ks2 = ks + [x + 2 * math.pi for x in ks]
    o2 = order + order
    out = []
    for i in range(n):
        j = i + 4
        ki = ks2[i]
        while j < i + n - 4 and ks2[j] - ki < lim:
            out.append((o2[i], o2[j] % n))
            j += 1
    return out

def cert_fail_check(B, minTT):
    """G4 == minTT ?  (rigorous failure certificate)"""
    m = B['m']
    s = ratio_float(minTT, 2 * m)
    if s > 1.0:
        return False
    outer = math.asin(s)
    s0 = math.sqrt(2.0) * math.sin(outer)
    if s0 >= 1.0:
        d0 = math.pi
    else:
        d0 = 2 * math.asin(s0)
    pairs = far_pairs_below(B, d0 * 1.001 + 1e-15)
    for (a, b) in pairs:
        if g_exact(B, a, b) < minTT:
            return False
    return True

def cert_nofail_check(B, Xw):
    """min-window-W < G4-45 ?  (rigorous non-failure certificate)"""
    m = B['m']
    s = math.sqrt(2.0) * ratio_float(Xw, m) / 2.0
    if s >= 1.0:
        return False
    d0 = 2 * math.asin(s)
    pairs = far_pairs_below(B, d0 * 1.001 + 1e-15)
    for (a, b) in pairs:
        if g45_exact(B, a, b) <= Xw:
            return False
    return True

# ---------------- decide ---------------------------------------------------------

def decide(B, wd=False):
    k = B['k']; t = B['t']; m = B['m']
    t0 = time.time()
    Xw, wi, Xd, di = windows(B)
    minTT, r1, r2, ttok, t1, t2 = min_tt(B)
    fail_conj = (Xw == minTT)
    cert_fail = cert_fail_check(B, minTT) if fail_conj else False
    cert_nofail = False if fail_conj else cert_nofail_check(B, Xw)
    if cert_fail:
        verdict = "CERT-FAIL"
    elif fail_conj:
        verdict = "CONJ-FAIL"
    elif cert_nofail:
        verdict = "CERT-NOFAIL"
    else:
        verdict = "CONJ-NOFAIL"
    rec = {
        "k": k, "t": t,
        "minTT": str(minTT), "Xw": str(Xw), "Xd": str(Xd),
        "fail_conj": fail_conj, "verdict": verdict,
        "cert_fail": cert_fail, "cert_nofail": cert_nofail,
        "tt_pair": [r1, r2], "tt_valid": ttok, "T1": t1, "T2": t2,
        "minTT_over_m": ratio_float(minTT, m), "Xw_over_m": ratio_float(Xw, m), "Xd_over_m": ratio_float(Xd, m),
        "winW_i": wi, "winD_i": di,
        "x_frac": k - math.pi / (2.0 * B['phi']),
        "elapsed": time.time() - t0,
    }
    if wd:
        Wg, Dg, _, _ = WD_core(B['xs'], B['ys'])
        rec["Wg"] = str(Wg); rec["Dg"] = str(Dg)
        rec["wd_fail"] = (Wg == Dg)
        rec["win_ok_W"] = (Xw == Wg)
        rec["win_ok_D"] = (Xd == Dg)
        rec["crit_ok"] = (fail_conj == (Wg == Dg))
    return rec

# ---------------- modes --------------------------------------------------------

def spot(k, t):
    B = build(k, t)
    rec = decide(B, wd=(k <= 42))
    order = B['order']; n = len(order)
    o2 = order + order
    rec["winW_pts"] = [pt_label(k, o2[rec["winW_i"] + q]) for q in range(5)]
    rec["winD_pts"] = [pt_label(k, o2[rec["winD_i"] + q]) for q in range(5)]
    # circle identity spot check
    ok_circle = True
    for r in range(1, min(B['k'], 30) + 1):
        xr, Hr = B['rung_abs'][r]
        if xr * xr + Hr * Hr != B['m'] * B['m']:
            ok_circle = False
    rec["circle_identity_ok"] = ok_circle
    print(json.dumps(rec, indent=1))

def validate(out, ranges):
    results = []
    nbad = 0
    for (KLO, KHI, TLO, THI) in ranges:
        for k in range(KLO, KHI + 1):
            for t in range(TLO, THI + 1):
                B = build(k, t)
                rec = decide(B, wd=True)
                rec["range"] = [KLO, KHI, TLO, THI]
                ok = rec["win_ok_W"] and rec["win_ok_D"] and rec["crit_ok"]
                # TT law: failure => minTT == W_global
                if rec["wd_fail"]:
                    ok = ok and (int(rec["minTT"]) == int(rec["Wg"]))
                    ok = ok and rec["tt_valid"]
                rec["ok"] = ok
                if not ok:
                    nbad += 1
                    print("MISMATCH", k, t, rec, flush=True)
                results.append(rec)
            print("validate k=%d done (%d bad)" % (k, nbad), flush=True)
    s = json.dumps({"n": len(results), "nbad": nbad, "results": results})
    with open(out, "w") as f:
        f.write(s)
    print("validation done: n=%d nbad=%d" % (len(results), nbad))

def fam(which, mmax, out):
    done = set()
    try:
        with open(out) as f:
            for line in f:
                try:
                    r = json.loads(line)
                    done.add(r["m"])
                except Exception:
                    pass
    except FileNotFoundError:
        pass
    for m in range(0, mmax + 1):
        if m in done:
            continue
        if which == "A":
            k = 13 + 11 * m; t = 8 + 7 * m
        else:
            k = 10 + 11 * m; t = 6 + 7 * m
        B = build(k, t)
        rec = decide(B, wd=(k <= 42))
        rec["family"] = which; rec["m"] = m
        with open(out, "a") as f:
            f.write(json.dumps(rec) + "\n")
        print("fam%s m=%d k=%d t=%d %s Xw/m=%.6g minTT/m=%.6g (%.1fs)" %
              (which, m, k, t, rec["verdict"], rec["Xw_over_m"],
               rec["minTT_over_m"], rec["elapsed"]), flush=True)

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "spot":
        spot(int(sys.argv[2]), int(sys.argv[3]))
    elif mode == "validate":
        # validate OUT KLO KHI TLO THI [KLO2 KHI2 TLO2 THI2 ...]
        out = sys.argv[2]
        rs = []
        a = sys.argv[3:]
        for i in range(0, len(a), 4):
            rs.append(tuple(int(x) for x in a[i:i + 4]))
        validate(out, rs)
    elif mode == "fam":
        fam(sys.argv[2], int(sys.argv[3]), sys.argv[4])