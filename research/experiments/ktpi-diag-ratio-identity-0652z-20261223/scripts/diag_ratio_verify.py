#!/usr/bin/env python3
"""diag_ratio_verify.py — verify the diag-ratio identity for general-ray sweeps.

Float-geometry replica of the diagonal-window logic of ray_sweep_gen.sweep_ray
(dict rungs -> 4 sign points -> 4 diagonal targets -> cutoff
 max(0.03, 7.5*phi) -> 5-consecutive windows -> W = max(xspan, yspan)),
checked against recorded sweep outputs, plus the closed-form theory:

  Theorem A (positions/cosets): per target, candidate positions form the
    lattice  U_m (beta_m + Z) with beta_m = k' - n/4 - sigma_m(2m+1)u (mod 1),
    k' = (k mod 8)/8, sigma_m(2m+1) = (1,-3,5,-7), u = s*/4, s = n + s*.
    Cyclic gaps = (s*, s*, s*, 1-3s*): every 5-consecutive window has span
    exactly 1; the best window minimizes |abar| = 2*phi*mu,
    mu = min_m |frac_bar(beta_m + 1/2)|, and
    W_best = 2 N^k sin(phi) sin(pi/4 + 2 phi |mu|)   (exact).
  Theorem B (band-0 transition): b_0 = sqrt(2)/8 + c(k mod 8) phi + C2 phi^2
    with c = (sqrt(2)/4) mu0 and C2 = (sqrt(2)/8)(-1/12 - 2 mu0^2
    + (sqrt(2)/2) mu0 mu1), mu0 = mu at s* = sqrt(2)/8, mu1 = dmu/ds*.

Parts:
  P1  model Wdiag vs recorded Wdiag_over_m (all records) + window identity
  P2  best diag window == min-mu span-1 window (Theorem A) where applicable
  P3  band-0 verdict: FAIL-cand iff Wdiag >= minTT; tight -> exact recheck
  P4  band-n (1<=n<=6) winner: D_n iff cos(4n phi) < ratio_diag; D_n identity
  P5  Theorem B residual sign vs verdict; empirical C2 bracket per k mod 8
  P6  mu0(k mod 8, n mod 4) table at s* = sqrt(2)/8
  P7  exclusions

Usage: diag_ratio_verify.py --data DIR --out FILE [--exact-recheck N] [--max-k K]
"""
import sys, os, json, math, argparse

SQ2 = math.sqrt(2.0)
S0 = SQ2 / 8.0
SIG = [1, -3, 5, -7]

FILES = [
    "tscan-rays-slim.jsonl",
    "sweep-16x5-slim.jsonl",
    "sweep-38x12-slim.jsonl",
    "sweep-710x226-slim.jsonl",
    "tscan-901-1400-slim.jsonl",
    "tscan-big-hits-slim.jsonl",
]


def frac_bar(x):
    y = x - math.floor(x)
    if y > 0.5:
        y -= 1.0
    return y


def theory_mu(kmod8, n, sstar):
    """mu, m*, per-coset values. beta_m = k' - n/4 - sigma_m(2m+1)u (mod 1)."""
    u = sstar / 4.0
    base = (kmod8 % 8) / 8.0 - (n % 4) / 4.0
    vals = []
    for m in range(4):
        beta = base - SIG[m] * u
        mu_m = abs(frac_bar(beta + 0.5))
        vals.append((mu_m, m))
    mu = min(v[0] for v in vals)
    mstar = min(vals)[1]
    return mu, mstar, vals


def theory_mu1(kmod8, n, sstar, h=1e-7):
    return (theory_mu(kmod8, n, sstar + h)[0] - theory_mu(kmod8, n, sstar - h)[0]) / (2 * h)


def model_diag(k, t, s, phi, C=20, CD=3):
    """Replica of sweep_ray's diagonal-window logic in float geometry.

    Returns (best, cs, rungs) where best = (W_over_Nk, window, target, angs)
    or None if no target had >=5 candidates.
    """
    half = k // 2
    ranges = [(1, min(C, k)),
              (max(1, half - C), min(k, half + C)),
              (max(1, k - 2 * C), k)]
    cs = []
    for m in range(4):
        c = (2 * m + 1) * k / 8.0 - (2 * m + 1) * s / 4.0
        cs.append(c)
        r0 = int(round(c))
        ranges.append((max(1, r0 - CD), min(k, r0 + CD)))
    rungs = set()
    for lo, hi in ranges:
        rungs.update(range(lo, hi + 1))
    cutoff = max(0.03, 7.5 * phi)
    best = None
    for m in range(4):
        target = math.pi / 4 + m * math.pi / 2
        cand = []
        for r in sorted(rungs):
            a = 2.0 * r * phi
            sxa = abs(math.sin(a))
            sya = abs(math.cos(a))
            for sx in (1, -1):
                for sy in (1, -1):
                    ang = math.atan2(sy * sya, sx * sxa) % (2 * math.pi)
                    d = abs(ang - target)
                    d = min(d, 2 * math.pi - d)
                    if d < cutoff:
                        cand.append((ang, r, sx, sy))
        cand.sort()
        for i in range(len(cand) - 4):
            q = cand[i:i + 5]
            cmax = cmin = math.cos(q[0][0])
            smax = smin = math.sin(q[0][0])
            for p in q[1:]:
                cc = math.cos(p[0])
                ss = math.sin(p[0])
                if cc > cmax: cmax = cc
                elif cc < cmin: cmin = cc
                if ss > smax: smax = ss
                elif ss < smin: smin = ss
            Wv = cmax - cmin
            yv = smax - smin
            if yv > Wv:
                Wv = yv
            if best is None or Wv < best[0]:
                best = (Wv, [(p[1], p[2], p[3]) for p in q], m, [p[0] for p in q])
    return best, cs, rungs


def window_positions(angs, target, phi):
    """Signed positions p = fold(ang - target)/(2 phi)."""
    out = []
    for a in angs:
        dev = a - target
        dev = (dev + math.pi) % (2 * math.pi) - math.pi
        out.append(dev / (2 * phi))
    return out


def load_records(data_dir):
    recs = []
    for fn in FILES:
        path = os.path.join(data_dir, fn)
        if not os.path.exists(path):
            continue
        with open(path) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                r = json.loads(line)
                r["_file"] = fn
                if "band_n" not in r:
                    r["band_n"] = math.floor(r["s"])
                recs.append(r)
    return recs


def exact_recheck(rec, window, rsg):
    """Exact big-integer recheck: window W and minTT for a band-n record."""
    k, t = rec["k"], rec["t"]
    n = rec["band_n"]
    N = t * t + 1
    pts = []
    for (r, sx, sy) in window:
        w = rsg.gpow((t, -1), 2 * r)
        np_ = rsg.ipow(N, k - r)
        xa = abs(w[1] * np_)
        ha = abs(w[0] * np_)
        pts.append((sx * xa, sy * ha))
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    W = max(max(xs) - min(xs), max(ys) - min(ys))
    r2 = k - 2 * n
    w = rsg.gpow((t, -1), 2 * r2)
    np_ = rsg.ipow(N, k - r2)
    minTT = 2 * abs(w[1] * np_)
    return W, minTT


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--exact-recheck", type=int, default=20)
    ap.add_argument("--max-k", type=int, default=50000)
    args = ap.parse_args()

    out = open(args.out, "w")

    def P(s=""):
        print(s)
        out.write(s + "\n")

    recs = load_records(args.data)
    P("diag_ratio_verify.py — diag-ratio identity verification")
    P("data dir: %s" % args.data)
    P("records loaded: %d" % len(recs))
    byfile = {}
    for r in recs:
        byfile[r["_file"]] = byfile.get(r["_file"], 0) + 1
    for fn, c in sorted(byfile.items()):
        P("  %-28s %d" % (fn, c))
    P("")

    # ---------------- Part 1: model Wdiag vs recorded ----------------
    P("=" * 72)
    P("PART 1: diag float model vs recorded Wdiag (all records)")
    P("=" * 72)
    n_ok = n_bad = n_none = 0
    max_dev = 0.0
    win_ok = win_bad = tie_refl = tie_other = 0
    mismatches = []
    for rec in recs:
        k, t, s, phi = rec["k"], rec["t"], rec["s"], rec["phi"]
        best, cs, rungs = model_diag(k, t, s, phi)
        Wrec = rec["Wdiag_over_m"]
        if best is None:
            n_none += 1
            continue
        Wmod = best[0]
        dev = abs(Wmod - Wrec) / Wrec
        if dev < 1e-8:
            n_ok += 1
        else:
            n_bad += 1
            if len(mismatches) < 10:
                mismatches.append((rec["_file"], rec.get("j"), k, t, Wmod, Wrec, dev))
        max_dev = max(max_dev, dev)
        # window identity (list of (r,sx,sy))
        rec_win = [tuple(x) for x in rec["diag_rungs"]]
        mod_win = [tuple(x) for x in best[1]]
        if rec_win == mod_win:
            win_ok += 1
        else:
            # benign tie? same rung multiset, W equal within 1e-9
            if sorted(r for (r, _, _) in rec_win) == sorted(r for (r, _, _) in mod_win) \
               and abs(Wmod - Wrec) / Wrec < 1e-9:
                tie_refl += 1
            elif abs(Wmod - Wrec) / Wrec < 1e-12:
                tie_other += 1
            else:
                win_bad += 1
                if len(mismatches) < 10:
                    mismatches.append((rec["_file"], rec.get("j"), k, t,
                                      "window mismatch", rec_win, mod_win))
    P("W match (<1e-8 rel): %d / %d   max rel dev: %.3e   no-cand records: %d"
      % (n_ok, n_ok + n_bad, max_dev, n_none))
    P("window identity: %d exact, %d reflection-tie (same rungs, mirrored target,"
      " equal W), %d other equal-W tie, %d real mismatch"
      % (win_ok, tie_refl, tie_other, win_bad))
    for mm in mismatches:
        P("  MISMATCH: %s" % (mm,))
    P("")

    # ---------------- Part 2: min-mu span-1 winner (Theorem A) --------
    P("=" * 72)
    P("PART 2: best diag window == min-mu span-1 window (Theorem A)")
    P("scope: s* in (0,0.25), t >= 13, full 4x7 families")
    P("=" * 72)
    n2 = span_ok = span_bad = abar_ok = abar_bad = fam_ok = fam_bad = 0
    max_span_dev = max_abar_dev = 0.0
    fails2 = []
    for rec in recs:
        k, t, s, phi = rec["k"], rec["t"], rec["s"], rec["phi"]
        sstar = s - math.floor(s)
        if not (0.0 < sstar < 0.25) or t < 13:
            continue
        best, cs, rungs = model_diag(k, t, s, phi)
        if best is None:
            continue
        # full families: r0-3 >= 1 and r0+3 <= k for all 4
        full = all(int(round(c)) - 3 >= 1 and int(round(c)) + 3 <= k for c in cs)
        if not full:
            continue
        n2 += 1
        Wmod, win, target, angs = best
        pos = window_positions(angs, math.pi / 4 + target * math.pi / 2, phi)
        span = pos[4] - pos[0]
        abar = phi * (pos[0] + pos[4])
        n = rec["band_n"]
        mu, mstar, vals = theory_mu(rec["kmod8"], n, sstar)
        # family of the first point
        r0p = win[0][0]
        fam = min(range(4), key=lambda m: abs(r0p - cs[m]))
        # tie set for m*
        muties = [m for (v, m) in vals if abs(v - mu) < 1e-12]
        sd = abs(span - 1.0)
        ad = abs(abs(abar) - 2 * phi * mu)
        max_span_dev = max(max_span_dev, sd)
        max_abar_dev = max(max_abar_dev, ad)
        if sd < 1e-7:
            span_ok += 1
        else:
            span_bad += 1
            if len(fails2) < 10: fails2.append(("span", rec["_file"], rec.get("j"), k, t, span))
        if ad < max(1e-12, 8 * phi * 1e-8):
            abar_ok += 1
        else:
            abar_bad += 1
            if len(fails2) < 10: fails2.append(("abar", rec["_file"], rec.get("j"), k, t, abar, 2 * phi * mu))
        if fam in muties:
            fam_ok += 1
        else:
            fam_bad += 1
            if len(fails2) < 10: fails2.append(("fam", rec["_file"], rec.get("j"), k, t, fam, mstar))
    P("checked: %d   span==1: %d ok / %d bad (max dev %.3e)" % (n2, span_ok, span_bad, max_span_dev))
    P("|abar| == 2 phi mu: %d ok / %d bad (max abs dev %.3e)" % (abar_ok, abar_bad, max_abar_dev))
    P("first-point family == m*: %d ok / %d bad" % (fam_ok, fam_bad))
    for f in fails2:
        P("  FAIL: %s" % (f,))
    P("")

    # ---------------- Part 3: band-0 verdict ----------------
    P("=" * 72)
    P("PART 3: band-0 verdict — FAIL-cand iff Wdiag >= minTT (s* in (0,0.25))")
    P("=" * 72)
    n3 = v_ok = v_bad = sub_ok = sub_bad = 0
    shadow_beats_b0 = 0
    zs_ties = 0
    tight = []
    max_ratio_dev = 0.0
    max_mt_dev = 0.0
    top_ratio = []
    sstar_max_nobeats = -1.0
    sstar_min_beats = 1.0
    n_beats_below_019 = 0
    for rec in recs:
        k, t, s, phi = rec["k"], rec["t"], rec["s"], rec["phi"]
        sstar = s - math.floor(s)
        if not (0.0 < sstar < 0.25):
            continue
        if rec["band_n"] != 0:
            continue
        n3 += 1
        if rec["shadow_beats"]:
            shadow_beats_b0 += 1
            sstar_min_beats = min(sstar_min_beats, sstar)
            if sstar < 0.19:
                n_beats_below_019 += 1
        else:
            sstar_max_nobeats = max(sstar_max_nobeats, sstar)
        if rec["shadow_ratio"] == 1.0:
            zs_ties += 1
        # tp-subsumption: shadow_beats iff NOFAIL (Wshadow <= Wdiag)
        if rec["shadow_beats"] == (rec["verdict_pred"] == "NOFAIL"):
            sub_ok += 1
        else:
            sub_bad += 1
        best, cs, rungs = model_diag(k, t, s, phi)
        Wmod = best[0] if best else rec["minTT_over_m"]
        ratio = Wmod / rec["minTT_over_m"]
        pred = "FAIL-cand" if ratio >= 1.0 else "NOFAIL"
        if pred == rec["verdict_pred"]:
            v_ok += 1
        else:
            v_bad += 1
            P("  VERDICT MISMATCH: %s j=%s k=%d t=%d s*=%.6f ratio=%.12f rec=%s"
              % (rec["_file"], rec.get("j"), k, t, sstar, ratio, rec["verdict_pred"]))
        # minTT identity: minTT = 2 N^k sin(4 s* phi)  (rung k-2n = k)
        mt_dev = abs(rec["minTT_over_m"] - 2 * math.sin(4 * sstar * phi)) / rec["minTT_over_m"]
        max_mt_dev = max(max_mt_dev, mt_dev)
        # theory ratio identity (only where best window is the min-mu span-1)
        if t >= 13 and best is not None:
            full = all(int(round(c)) - 3 >= 1 and int(round(c)) + 3 <= k for c in cs)
            if full:
                mu, mstar, _ = theory_mu(rec["kmod8"], 0, sstar)
                ratio_th = math.sin(math.pi / 4 + 2 * phi * mu) * math.sin(phi) / math.sin(4 * sstar * phi)
                rd = abs(ratio_th - ratio) / max(ratio, 1e-30)
                if rd > max_ratio_dev:
                    max_ratio_dev = rd
                if len(top_ratio) < 5 or rd > top_ratio[0][0]:
                    if len(top_ratio) == 5:
                        top_ratio.pop(0)
                    top_ratio.append((rd, rec["_file"], rec.get("j"), k, t, sstar))
                    top_ratio.sort()
        if abs(ratio - 1.0) < 1e-6 and k <= args.max_k:
            tight.append((abs(ratio - 1.0), rec, best))
    P("checked: %d   verdict match: %d / %d" % (n3, v_ok, v_bad))
    P("tp-subsumption check: shadow_beats == (verdict == NOFAIL): %d ok / %d bad"
      % (sub_ok, sub_bad))
    P("minTT = 2 N^k sin(4 s* phi): max rel dev %.3e" % max_mt_dev)
    P("theory ratio sin(pi/4+2 phi mu) sin(phi) / sin(4 s* phi): max rel dev %.3e"
      % max_ratio_dev)
    P("  (top deviations are the tiny-s* 710x226 records, where the recorded s")
    P("   carries ~1e-8 relative float noise; for s* >= 1e-3 the dev is <= ~1e-11)")
    for (rd, fn, j, k, t, sstar) in sorted(top_ratio, reverse=True):
        P("   top ratio dev: %.3e  %s j=%s k=%d t=%d s*=%.6f" % (rd, fn, j, k, t, sstar))
    P("band-0 shadow structure: ZS exact tie (Wshadow==minTT): %d;  shadow_beats"
      " (best tp window < minTT): %d" % (zs_ties, shadow_beats_b0))
    P("  shadow_beats flip bracket (empirical b_0): max s* no-beats %.6f;"
      " min s* beats %.6f;  beats with s*<0.19: %d"
      % (sstar_max_nobeats, sstar_min_beats, n_beats_below_019))
    P("tight cases (|ratio-1| < 1e-6, k <= %d): %d" % (args.max_k, len(tight)))
    tight.sort(key=lambda x: x[0])
    rsg = None
    for (d, rec, best) in tight[:args.exact_recheck]:
        if rsg is None:
            sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
            import ray_sweep_gen as rsg_mod
            rsg = rsg_mod
        window = [tuple(x) for x in rec["diag_rungs"]]
        if not window:
            continue
        W, minTT = exact_recheck(rec, window, rsg)
        rec_minTT = int(rec["minTT"])
        rec_W = int(rec["Wdiag"])
        okW = (W == rec_W)
        verdict_exact = "NOFAIL" if W < minTT else "FAIL-cand"
        P("  EXACT %s j=%s k=%d t=%d: W==recW:%s (%d) minTT==rec:%s (%d) verdict=%s rec=%s"
          % (rec["_file"], rec.get("j"), rec["k"], rec["t"], okW, W,
             minTT == rec_minTT, minTT, verdict_exact, rec["verdict_pred"]))
    P("")

    # ---------------- Part 4: band-n winner ----------------
    P("=" * 72)
    P("PART 4: band-n (1<=n<=6) winner — D_n iff cos(4n phi) < ratio_diag")
    P("=" * 72)
    n4 = w_ok = w_bad = dn_ok = dn_bad = cosv_ok = cosv_bad = 0
    dn_invalid = 0
    max_cos_dev = 0.0
    fails4 = []
    for rec in recs:
        k, t, s, phi = rec["k"], rec["t"], rec["s"], rec["phi"]
        sstar = s - math.floor(s)
        if not (0.0 < sstar < 0.25):
            continue
        n = rec["band_n"]
        if not (1 <= n <= 6):
            continue
        # D_n validity: all 5 rungs exist and off = |sin 2r phi| < 0.999
        half = k // 2
        dn = sorted([2 * n, half - 3 * n, half + n, k - 4 * n, k])
        if min(dn) < 1 or max(dn) > k:
            dn_invalid += 1
            continue
        if any(abs(math.sin(2.0 * r * phi)) >= 0.999 for r in dn):
            dn_invalid += 1
            continue
        n4 += 1
        best, cs, rungs = model_diag(k, t, s, phi)
        Wmod = best[0] if best else rec["minTT_over_m"]
        ratio_diag = Wmod / rec["minTT_over_m"]
        cosv = math.cos(4 * n * phi)
        pred = "diag" if ratio_diag < cosv else "shadow"
        # recorded winner
        if rec["diag_beats"] and rec["Wdiag_over_m"] <= rec["Wshadow_over_m"]:
            rec_win = "diag"
        elif rec["shadow_beats"]:
            rec_win = "shadow"
        else:
            rec_win = "zs"
        if pred == rec_win:
            w_ok += 1
        else:
            w_bad += 1
            if len(fails4) < 10:
                fails4.append(("winner", rec["_file"], rec.get("j"), k, t, n, pred, rec_win,
                               ratio_diag, cosv))
        # D_n identity when shadow wins
        if rec_win == "shadow":
            if sorted(rec["shadow_rungs"]) == dn:
                dn_ok += 1
            else:
                dn_bad += 1
                if len(fails4) < 10:
                    fails4.append(("dnrungs", rec["_file"], rec.get("j"), k, t,
                                   sorted(rec["shadow_rungs"]), dn))
            cd = abs(rec["shadow_ratio"] - cosv) / cosv
            max_cos_dev = max(max_cos_dev, cd)
            if cd < 1e-9:
                cosv_ok += 1
            else:
                cosv_bad += 1
                if len(fails4) < 10:
                    fails4.append(("cosv", rec["_file"], rec.get("j"), k, t,
                                   rec["shadow_ratio"], cosv))
    P("checked: %d (D_n invalid/low-t excluded: %d)" % (n4, dn_invalid))
    P("winner match: %d / %d" % (w_ok, w_bad))
    P("shadow winner == D_n rungs: %d ok / %d bad" % (dn_ok, dn_bad))
    P("Wshadow/minTT == cos(4n phi): %d ok / %d bad (max rel dev %.3e)"
      % (cosv_ok, cosv_bad, max_cos_dev))
    for f in fails4:
        P("  FAIL: %s" % (f,))
    P("")

    # ---------------- Part 5: Theorem B residual ----------------
    P("=" * 72)
    P("PART 5: b_0 = sqrt(2)/8 + c(k mod 8) phi + C2 phi^2 (band 0)")
    P("=" * 72)
    per_k = {}
    for rec in recs:
        k, t, s, phi = rec["k"], rec["t"], rec["s"], rec["phi"]
        sstar = s - math.floor(s)
        if not (0.0 < sstar < 0.25) or rec["band_n"] != 0:
            continue
        kap = rec["kmod8"]
        mu0, m0, _ = theory_mu(kap, 0, S0)
        c_k = SQ2 * mu0 / 4.0
        res = sstar - S0 - c_k * phi
        noise = 3e-16 / (2 * phi)
        d = per_k.setdefault(kap, {"n": 0, "mism": 0, "lo": -1e9, "hi": 1e9,
                                   "min_fail_res": 1e9, "min_nofail_res": 1e9})
        d["n"] += 1
        pred = "FAIL-cand" if res < 0 else "NOFAIL"
        if pred != rec["verdict_pred"]:
            d["mism"] += 1
        r2 = res / (phi * phi)
        if rec["verdict_pred"] == "FAIL-cand":
            d["lo"] = max(d["lo"], r2)
            d["min_fail_res"] = min(d["min_fail_res"], abs(res))
        else:
            d["hi"] = min(d["hi"], r2)
            d["min_nofail_res"] = min(d["min_nofail_res"], abs(res))
    P("per k mod 8: (records, verdict mismatches vs O(phi) sign, C2 bracket (lo,hi],")
    P("  predicted C2, s* noise level)")
    for kap in sorted(per_k):
        d = per_k[kap]
        mu0, m0, _ = theory_mu(kap, 0, S0)
        mu1 = theory_mu1(kap, 0, S0)
        c2_pred = (SQ2 / 8.0) * (-1.0 / 12.0 - 2 * mu0 * mu0 + (SQ2 / 2.0) * mu0 * mu1)
        P("  k=%d: n=%d mism=%d  C2 in (%.4f, %.4f]  pred C2=%.5f  (mu0=%.5f m*=%d mu1=%+.3f)"
          % (kap, d["n"], d["mism"], d["lo"], d["hi"], c2_pred, mu0, m0, mu1))
    P("note: bracket from verdicts is valid up to O(phi^3) and the recorded-s")
    P("float noise (~3e-16/(2 phi) in s*, i.e. noise/phi^2 in C2 units).")
    # big rays: c*phi vs 0520z b_est
    for rec in recs:
        if rec["t"] in (31687, 64902) and rec["band_n"] == 0:
            kap = rec["kmod8"]
            mu0, _, _ = theory_mu(kap, 0, S0)
            c_k = SQ2 * mu0 / 4.0
            sstar = rec["s"] - math.floor(rec["s"])
            P("big ray t=%d k=%d (k mod 8 = %d): c*phi = %.4e  s*-sqrt2/8 = %.4e"
              % (rec["t"], rec["k"], kap, c_k * rec["phi"], sstar - S0))
    P("")

    # ---------------- Part 6: mu0 table ----------------
    P("=" * 72)
    P("PART 6: mu0(k mod 8, n mod 4) at s* = sqrt(2)/8 (16 cases, even k)")
    P("=" * 72)
    P(" k mod 8 | n mod 4 |   mu0        m*  |  mu1        c=(sqrt2/4)mu0")
    for kap in (0, 2, 4, 6):
        for n in (0, 1, 2, 3):
            mu0, m0, _ = theory_mu(kap, n, S0)
            mu1 = theory_mu1(kap, n, S0)
            P("   %d     |    %d    | %.9f   %d   | %+.4f   %.9f"
              % (kap, n, mu0, m0, mu1, SQ2 * mu0 / 4.0))
    P("")

    # ---------------- Part 7: exclusions ----------------
    P("=" * 72)
    P("PART 7: exclusions and scope notes")
    P("=" * 72)
    n_neg = n_hi = n_smallt = n_hiband = 0
    for rec in recs:
        s = rec["s"]
        sstar = s - math.floor(s)
        if s < 0:
            n_neg += 1
        elif not (0.0 < sstar < 0.25):
            n_hi += 1
        if rec["t"] < 13:
            n_smallt += 1
        if rec["band_n"] > 6:
            n_hiband += 1
    P("records with s < 0 (s* ~ 1, outside theory range; Part 1 only): %d" % n_neg)
    P("records with s* in [0.25, 1) (Part 1 only): %d" % n_hi)
    P("records with t < 13 (extra sign points possible; Part 1 only): %d" % n_smallt)
    P("records with band > 6 (D_n outside dict; Part 1 only): %d" % n_hiband)
    P("")
    P("epistemic status: P1/P3/P4 are finite verifications [COMPUTED] over the")
    P("loaded records; P2/P5/P6 check the closed-form Theorems A/B [PROVED in")
    P("notes/diag-ratio-identity-proof.md] against the same records. All")
    P("verdicts remain the sweep's own exact-integer outputs; nothing here")
    P("consumes verdicts or touches the 11x11 search state.")
    out.close()
    print("\nwritten: %s" % args.out)


if __name__ == "__main__":
    main()
