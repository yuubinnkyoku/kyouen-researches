#!/usr/bin/env python3
"""ray_pipeline_lean.py — memory-lean equivalent of ray_pipeline.py (K2673 1500z kit).

Same semantics as ray_pipeline.build/decide, but rung coordinates are stored once
per rung (rung_x[r], rung_h[r]) instead of 4 sign variants per point, and the
progressive power arrays are streamed in two halves. Validated against
ray_pipeline by lean_validate(): all decide() fields must match exactly.

Points: index i = 0,1 -> rung 0 (0, +-m); i = 2 + 4*(r-1) + s for rung r>=1,
s in 0..3 with (sx, sy) = (+,+), (+,-), (-,+), (-,-): xs[i] = sx*x_r,
ys[i] = sy*H_r. Same convention as ray_pipeline.pt_label.
"""
import sys, json, math, time
sys.set_int_max_str_digits(200000)

_SHIFT = 64


def ratio_float(a, b):
    if b == 0:
        return 0.0
    q = (a << _SHIFT) // b
    return q / float(1 << _SHIFT)


class Lean:
    """Same interface subset as ray_pipeline's build() dict, lazily."""

    def __init__(self, k, t):
        n2 = 2 * k
        n = 4 * k + 2
        self.k = k; self.t = t; self.n = n
        # --- phase 1: pp upper half (indices k//2 .. k) ---
        half = max(1, k // 2)
        pp_up = {}  # j -> (a,b) for j in [half, k]
        a = (1, 0)
        for j in range(0, k + 1):
            if j >= half:
                pp_up[j] = a
            a = (a[0] * t - a[1], a[0] + a[1] * t)
        # --- rung arrays ---
        rung_x = [0] * (k + 1)
        rung_h = [0] * (k + 1)
        m = None
        # pm streaming, rungs r = 1..half  (needs pp[k-r] in upper half)
        b = (1, 0)
        for j in range(1, k + half + 1):
            b = (b[0] * t + b[1], b[1] * t - b[0])
            if j == k:
                m = b[0] * b[0] + b[1] * b[1]
            if k < j <= k + half:
                r = j - k
                w1 = b  # pm[k+r]
                w2 = pp_up[k - r]
                Hr = w1[0] * w2[0] - w1[1] * w2[1]
                xr = w1[0] * w2[1] + w1[1] * w2[0]
                rung_x[r] = xr
                rung_h[r] = Hr
        pp_up = None
        # --- phase 2: pp lower half (indices 0 .. k-half-1), rungs r = half+1..k ---
        pp_lo = {}
        a = (1, 0)
        for j in range(0, k - half):
            pp_lo[j] = a
            a = (a[0] * t - a[1], a[0] + a[1] * t)
        b = (1, 0)
        for j in range(1, n2 + 1):
            b = (b[0] * t + b[1], b[1] * t - b[0])
            if k + half < j <= n2:
                r = j - k
                w2 = pp_lo[k - r]
                Hr = b[0] * w2[0] - b[1] * w2[1]
                xr = b[0] * w2[1] + b[1] * w2[0]
                rung_x[r] = xr
                rung_h[r] = Hr
        pp_lo = None
        rung_x[0] = 0
        rung_h[0] = m
        self.m = m
        self.rung_x = rung_x
        self.rung_h = rung_h
        # --- keys / order: identical float computation as ray_pipeline ---
        phi = math.atan(1.0 / t)
        self.phi = phi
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
                return 0 if (self.ys(i) > 0 or (self.ys(i) == 0 and self.xs(i) > 0)) else 1
            def cmp(a_, b_):
                ha, hb = half_of(a_), half_of(b_)
                if ha != hb:
                    return -1 if ha < hb else 1
                cr = self.xs(a_) * self.ys(b_) - self.ys(a_) * self.xs(b_)
                return -1 if cr > 0 else (1 if cr < 0 else 0)
            order = sorted(range(n), key=functools.cmp_to_key(cmp))
            ks = [keys[i] for i in order]
        self.keys = keys
        self.order = order
        self.ks = ks
        self.rung_abs = [(abs(rung_x[r]), abs(rung_h[r])) for r in range(k + 1)]

    # point accessors (same indexing as ray_pipeline)
    def xs(self, i):
        if i < 2:
            return 0
        r = (i - 2) // 4 + 1
        s = (i - 2) % 4
        return rung_sx[s] * self.rung_x[r]

    def ys(self, i):
        if i < 2:
            return self.m if i == 0 else -self.m
        r = (i - 2) // 4 + 1
        s = (i - 2) % 4
        return rung_sy[s] * self.rung_h[r]

    def us(self, i):
        return self.xs(i) - self.ys(i)

    def vs(self, i):
        return self.xs(i) + self.ys(i)


rung_sx = (1, 1, -1, -1)
rung_sy = (1, -1, 1, -1)


def pt_label(k, i):
    if i < 2:
        return "r0%s" % ("+" if i == 0 else "-")
    r = (i - 2) // 4 + 1
    s = (i - 2) % 4
    sx = "+" if s in (0, 1) else "-"
    sy = "+" if s in (0, 2) else "-"
    return "r%d(%s%s)" % (r, sx, sy)


def windows(B):
    n = B.n; order = B.order
    o2 = order + order
    bestW = None; bestWi = -1; bestD = None; bestDi = -1
    for i in range(n):
        p = (o2[i], o2[i + 1], o2[i + 2], o2[i + 3], o2[i + 4])
        xs_ = [B.xs(q) for q in p]
        ys_ = [B.ys(q) for q in p]
        dx = max(xs_) - min(xs_)
        dy = max(ys_) - min(ys_)
        Ww = dx if dx > dy else dy
        us_ = [a - b_ for a, b_ in zip(xs_, ys_)]
        vs_ = [a + b_ for a, b_ in zip(xs_, ys_)]
        du = max(us_) - min(us_)
        dv = max(vs_) - min(vs_)
        Dw = du if du > dv else dv
        if bestW is None or Ww < bestW:
            bestW = Ww; bestWi = i
        if bestD is None or Dw < bestD:
            bestD = Dw; bestDi = i
    return bestW, bestWi, bestD, bestDi


def min_tt(B):
    k = B.k; ra = B.rung_abs; m = B.m; phi = B.phi
    ncand = min(14, k)
    cand = sorted(range(1, k + 1), key=lambda r: abs(math.sin(2.0 * r * phi)))[:ncand]
    cand.sort(key=lambda r: (ra[r][0], ra[r][1]))
    val = 2 * ra[cand[1]][0]
    r1, r2 = cand[0], cand[1]
    xa, ha = ra[r1]; xb, hb = ra[r2]
    if xa <= xb:
        xp, hp, xR, hR = xa, ha, xb, hb
    else:
        xp, hp, xR, hR = xb, hb, xa, ha
    t1 = (xR + hR >= xp + hp)
    t2 = (2 * xR + min(hR, hp) >= m)
    ok = t1 and t2
    return val, r1, r2, ok, t1, t2


def g_exact(B, a, b):
    dx = B.xs(a) - B.xs(b)
    dy = B.ys(a) - B.ys(b)
    if dx < 0: dx = -dx
    if dy < 0: dy = -dy
    return dx if dx > dy else dy


def g45_exact(B, a, b):
    du = B.us(a) - B.us(b)
    dv = B.vs(a) - B.vs(b)
    if du < 0: du = -du
    if dv < 0: dv = -dv
    return du if du > dv else dv


def far_pairs_below(B, lim):
    n = B.n; order = B.order; ks = B.ks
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
    m = B.m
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
    m = B.m
    s = math.sqrt(2.0) * ratio_float(Xw, m) / 2.0
    if s >= 1.0:
        return False
    d0 = 2 * math.asin(s)
    pairs = far_pairs_below(B, d0 * 1.001 + 1e-15)
    for (a, b) in pairs:
        if g45_exact(B, a, b) <= Xw:
            return False
    return True


def decide(B):
    k = B.k; t = B.t; m = B.m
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
        "minTT_over_m": ratio_float(minTT, m), "Xw_over_m": ratio_float(Xw, m),
        "Xd_over_m": ratio_float(Xd, m),
        "winW_i": wi, "winD_i": di,
        "x_frac": k - math.pi / (2.0 * B.phi),
        "elapsed": time.time() - t0,
    }
    return rec


def spot(k, t):
    B = Lean(k, t)
    rec = decide(B)
    order = B.order; n = B.n
    o2 = order + order
    rec["winW_pts"] = [pt_label(k, o2[rec["winW_i"] + q]) for q in range(5)]
    rec["winD_pts"] = [pt_label(k, o2[rec["winD_i"] + q]) for q in range(5)]
    ok_circle = True
    for r in range(1, min(k, 30) + 1):
        xr, Hr = B.rung_abs[r]
        if xr * xr + Hr * Hr != B.m * B.m:
            ok_circle = False
    rec["circle_identity_ok"] = ok_circle
    print(json.dumps(rec, indent=1))


def lean_validate(out, args):
    """Cross-check against ray_pipeline.decide. Args: 4-int ranges
    (KLO KHI TLO THI) and/or explicit spots 'K:T'."""
    import ray_pipeline as rp
    spots = []
    i = 0
    while i < len(args):
        if ":" in args[i]:
            k_, t_ = args[i].split(":")
            spots.append((int(k_), int(t_)))
            i += 1
        else:
            KLO, KHI, TLO, THI = (int(x) for x in args[i:i + 4])
            spots.extend((k, t) for k in range(KLO, KHI + 1)
                         for t in range(TLO, THI + 1))
            i += 4
    results = []
    nbad = 0
    for (k, t) in spots:
        B1 = rp.build(k, t)
        r1 = rp.decide(B1)
        B2 = Lean(k, t)
        r2 = decide(B2)
        ok = all(r1[key] == r2[key] for key in
                 ("minTT", "Xw", "Xd", "fail_conj", "verdict",
                  "cert_fail", "cert_nofail", "tt_pair", "tt_valid",
                  "T1", "T2", "winW_i", "winD_i"))
        results.append({"k": k, "t": t, "ok": ok})
        if not ok:
            nbad += 1
            print("MISMATCH", k, t, r1, r2, flush=True)
        if (k + t) % 5 == 0 or not ok:
            print("lean_validate k=%d t=%d done (nbad=%d)" % (k, t, nbad), flush=True)
    with open(out, "w") as f:
        json.dump({"n": len(results), "nbad": nbad, "results": results}, f)
    print("lean_validate done: n=%d nbad=%d" % (len(results), nbad))


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "spot":
        spot(int(sys.argv[2]), int(sys.argv[3]))
    elif mode == "validate":
        lean_validate(sys.argv[2], sys.argv[3:])
