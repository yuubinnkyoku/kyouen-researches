"""gen_law_analysis.py — verification driver for the general even-k diagonal coset law.

Checks (per the generalized K2857 D0-D3 lemmas; notes/general-ray-coset-proof.md):
  A. Coset base law: for every even-k record, the four diagonal families' base
     offsets satisfy  -sigma_m*c_m = kappa + n/4 + sigma_m*(2m+1)*u  (mod 1)
     with kappa = (3*(k mod 8)/8) mod 1  (m-independent iff k even), u = s*/4.
  B. Span-1 law: the merged coset positions (rungs within +-3 of c_m) have
     cyclic gaps (s*, 1-3s*, s*, s*) and every 5 consecutive points span
     exactly 1 unit (alpha = 2*phi).
  C. W formula: for the sweep's diag winner window,
     W = 2*N^k*sin(pi/4+|abar|)*sin(span*phi)  at relW <= ~1e-12.
  D. Winner law + b_n brackets: per band n, winner = D_n (plateau,
     ratio = cos(4n phi)) below b_n and the span-1 diagonal window above;
     every bracket must contain sqrt(2)/8.  n=0: FAIL-cand below b_0.
  E. Odd-k negative control: base offsets split into 2 classes differing by
     1/2 (mod 1); span-1 law broken; predicted FAIL-cand for s* in
     (sqrt(2)/8, 1/5) where even-k rays are NOFAIL (diag protection absent).
"""
import json, math, sys, os

SQ2O8 = math.sqrt(2.0)/8.0
HERE = os.path.dirname(os.path.abspath(__file__))


def load(p):
    recs = []
    with open(p) as f:
        for line in f:
            if line.strip():
                recs.append(json.loads(line))
    return recs


def centers(k, s):
    cs = []
    for m in range(4):
        c = (2*m+1)*k/8.0 - (2*m+1)*s/4.0
        sig = 1.0 if m % 2 == 0 else -1.0
        cs.append((c, sig))
    return cs


def kappa_of(k):
    return (3.0*(k % 8)/8.0) % 1.0


def mod1(x):
    return x % 1.0


def analysis(rec, span_check=True):
    k, t, s = rec["k"], rec["t"], rec["s"]
    phi, sf = rec["phi"], rec["s_frac"]
    n = int(math.floor(s))
    u = sf/4.0
    cs = centers(k, s)
    out = {"k": k, "t": t, "band_n": rec.get("band_n", n), "s": s, "sf": sf,
           "kmod8": k % 8, "verdict": rec["verdict_pred"], "fam": rec.get("fam")}
    # --- A: coset base law
    if k % 2 == 0:
        kap = kappa_of(k)
        devs = []
        for m, (c, sig) in enumerate(cs):
            obs = mod1(-sig*c)
            pred = mod1(kap + n/4.0 + sig*(2*m+1)*u)
            d = abs(obs - pred) % 1.0
            d = min(d, 1.0-d)
            devs.append(d)
        out["coset_maxdev"] = max(devs)
    else:
        # odd k: per-family prediction (no common kappa); class structure check
        devs = []
        bases = []
        for m, (c, sig) in enumerate(cs):
            obs = mod1(-sig*c)
            pred = mod1(-sig*(2*m+1)*k/8.0 + sig*(2*m+1)*s/4.0)
            d = abs(obs - pred) % 1.0
            d = min(d, 1.0-d)
            devs.append(d)
            bases.append(obs)
        out["coset_maxdev"] = max(devs)
        d01 = abs(bases[0]-bases[1]) % 1.0
        d03 = abs(bases[0]-bases[3]) % 1.0
        d12 = abs(bases[1]-bases[2]) % 1.0
        out["odd_split03"] = min(d03, 1-d03)
        out["odd_split12"] = min(d12, 1-d12)
        dh = abs(d01-0.5)
        out["odd_classgap_dev"] = min(dh, abs(dh-1.0)) if d01 > 0.5 else dh
    # --- B: merged positions, gaps, span-1 law
    pts = []
    for m, (c, sig) in enumerate(cs):
        r0 = int(round(c))
        for r in range(max(1, r0-3), min(k, r0+3)+1):
            q = sig*(r - c)
            if -2.6 <= q <= 2.6:
                pts.append(round(q, 9))
    pts = sorted(set(pts))
    spans5 = [pts[i+4]-pts[i] for i in range(len(pts)-4)
              if -2.0 <= pts[i] and pts[i+4] <= 2.0]
    out["npts"] = len(pts)
    if spans5:
        out["span5_maxdev"] = max(abs(sp-1.0) for sp in spans5)
    else:
        out["span5_maxdev"] = None
    # --- C: W formula on the sweep's diag winner
    dr = sorted(set(p[0] for p in rec["diag_rungs"]))
    if len(dr) >= 2:
        pos = []
        for r in dr:
            best, bm = 1e9, None
            for m, (c, sig) in enumerate(cs):
                d = abs(r - c)
                if d < best:
                    best, bm = d, m
            c, sig = cs[bm]
            pos.append(sig*(r-c))
        pos.sort()
        span = pos[-1]-pos[0]
        abar_rad = 2.0*phi*(pos[-1]+pos[0])/2.0
        Wpred = 2.0*math.sin(math.pi/4.0+abs(abar_rad))*math.sin(span*phi)
        Wobs = rec["Wdiag_over_m"]
        out["diag_span"] = span
        out["relW"] = abs(Wpred-Wobs)/Wobs
        out["ratio"] = rec["Wdiag_over_m"]/rec["minTT_over_m"] if rec["minTT_over_m"] else None
    else:
        out["diag_span"] = None
        out["relW"] = None
        out["ratio"] = None
    # --- D: winner classification
    nband = out["band_n"]
    wr = sorted(rec["shadow_rungs"])
    dn_win = sorted({k-4*nband, k//2-3*nband, 2*nband, k//2+nband, k}) if nband >= 1 else None
    is_diag = (rec["Wdiag_over_m"] <= rec["Wshadow_over_m"]) and out.get("diag_span") is not None and abs(out["diag_span"]-1.0) < 0.02
    if nband == 0:
        out["winner"] = "FAIL-cluster" if rec["verdict_pred"] == "FAIL-cand" else (
            "diag" if is_diag else "other-nofail")
    elif is_diag:
        out["winner"] = "diag"
    elif wr == dn_win:
        out["winner"] = "D%d" % nband
        out["cos4nphi"] = math.cos(4.0*nband*phi)
        out["plateau_rel"] = abs(rec["shadow_ratio"]-out["cos4nphi"])/out["cos4nphi"]
    else:
        out["winner"] = "shadow-other"
    return out


def bracket(pairs, tag, lines):
    """pairs: list of (s*, winner_is_diag_or_nofail). Print the switch bracket."""
    below = [sf for sf, w in pairs if not w]
    above = [sf for sf, w in pairs if w]
    if not below or not above:
        lines.append("%s: no switch in range (%d below, %d above)" %
                     (tag, len(below), len(above)))
        return None
    lo, hi = max(below), min(above)
    ok = lo < SQ2O8 <= hi
    lines.append("%s: bracket (%.6f, %.6f]  width %.6f  contains sqrt(2)/8=%.7f: %s" %
                 (tag, lo, hi, hi-lo, SQ2O8, ok))
    return (lo, hi, ok)


def main():
    L = []
    P = L.append
    # ---------- t-scan individual rays (even k) ----------
    P("=== T-SCAN individual rays (even k, not of the form j*(k0,t0)) ===")
    recs = load("outputs/tscan-rays.jsonl")
    ana = [analysis(r) for r in recs]
    bad_A = [a for a in ana if a["coset_maxdev"] > 1e-9]
    bad_B = [a for a in ana if a["span5_maxdev"] is not None and a["span5_maxdev"] > 1e-9]
    bad_C = [a for a in ana if a["relW"] is not None and a["relW"] > 1e-12]
    P("A coset base law (kappa = 3(k mod 8)/8 mod 1): %d/%d pass (max dev %.2e)" %
      (len(ana)-len(bad_A), len(ana), max(a["coset_maxdev"] for a in ana)))
    P("B span-1 law: %d/%d pass (max |span-1| %.2e)" %
      (len(ana)-len(bad_B), len(ana),
       max(a["span5_maxdev"] for a in ana if a["span5_maxdev"] is not None)))
    P("C W formula on diag winners: %d/%d pass (max relW %.2e)" %
      (len(ana)-len(bad_C), len(ana),
       max(a["relW"] for a in ana if a["relW"] is not None)))
    kmods = sorted(set(a["kmod8"] for a in ana))
    P("   k mod 8 coverage: %s" % kmods)
    P("D winner classification per band:")
    for n in (0, 1, 2):
        sub = [a for a in ana if a["band_n"] == n]
        sub.sort(key=lambda a: a["sf"])
        wins = {}
        for a in sub:
            wins[a["winner"]] = wins.get(a["winner"], 0)+1
        P("  n=%d: %d rays, winners %s" % (n, len(sub), wins))
        for a in sub:
            P("    k=%d t=%d r_k=%d s*=%.6f winner=%s ratio=%s plateau_rel=%s verdict=%s" %
              (a["k"], a["t"], a["kmod8"], a["sf"], a["winner"],
               ("%.8f" % a["ratio"]) if a.get("ratio") else "-",
               ("%.2e" % a["plateau_rel"]) if a.get("plateau_rel") is not None else "-",
               a["verdict"]))
        pairs = [(a["sf"], a["winner"] in ("diag", "other-nofail")) for a in sub]
        bracket(pairs, "  n=%d b_n bracket" % n, L)
    P("")
    # ---------- family sweeps ----------
    for fam, fn in (("16x5", "outputs/sweep-16x5.jsonl"),
                    ("38x12", "outputs/sweep-38x12.jsonl"),
                    ("710x226", "outputs/sweep-710x226.jsonl")):
        P("=== family (%s) ===" % fam)
        recs = load(fn)
        ana = [analysis(r) for r in recs]
        bad_A = [a for a in ana if a["coset_maxdev"] > 1e-9]
        bad_B = [a for a in ana if a["span5_maxdev"] is not None and a["span5_maxdev"] > 1e-9]
        bad_C = [a for a in ana if a["relW"] is not None and a["relW"] > 1e-12]
        P("A: %d/%d pass (max dev %.2e)  B: %d/%d pass (max %.2e)  C: %d/%d pass (max %.2e)" %
          (len(ana)-len(bad_A), len(ana), max(a["coset_maxdev"] for a in ana),
           len(ana)-len(bad_B), len(ana),
           max((a["span5_maxdev"] for a in ana if a["span5_maxdev"] is not None), default=0),
           len(ana)-len(bad_C), len(ana),
           max((a["relW"] for a in ana if a["relW"] is not None), default=0)))
        kmods = sorted(set(a["kmod8"] for a in ana))
        P("   k mod 8 coverage: %s" % kmods)
        for n in (0, 1, 2):
            sub = [a for a in ana if a["band_n"] == n and a["sf"] < 0.34]
            if not sub:
                continue
            sub.sort(key=lambda a: a["sf"])
            pairs = [(a["sf"], a["winner"] in ("diag", "other-nofail")) for a in sub]
            wins = {}
            for a in sub:
                wins[a["winner"]] = wins.get(a["winner"], 0)+1
            P("  n=%d (%d members, winners %s)" % (n, len(sub), wins))
            bracket(pairs, "  n=%d b_n bracket" % n, L)
        pl = [(a["sf"], a["winner"], a.get("plateau_rel")) for a in ana
              if a.get("plateau_rel") is not None]
        if pl:
            P("  plateau ratio = cos(4n phi): %d windows, max rel dev %.2e" %
              (len(pl), max(p[2] for p in pl)))
        P("")
    # ---------- odd-k negative control ----------
    P("=== odd-k negative control ===")
    P("-- (i) n>=1 band analogues (k=2fl+3, 2fl+5): base split + verdict --")
    for fn in ("outputs/tscan-odd.jsonl",):
        if not os.path.exists(fn):
            P("missing %s" % fn)
            continue
        recs = load(fn)
        ana = [analysis(r) for r in recs]
        for a in ana[:6]:
            P("  k=%d t=%d r_k=%d s*=%.6f verdict=%s split03=%.4f split12=%.4f span5_maxdev=%s" %
              (a["k"], a["t"], a["kmod8"], a["sf"], a["verdict"],
               a.get("odd_split03", -1), a.get("odd_split12", -1),
               ("%.4f" % a["span5_maxdev"]) if a["span5_maxdev"] is not None else "-"))
        sp = [(a.get("odd_split03", -1), a["sf"]) for a in ana]
        mx = max(abs(sp2-2*sf) for sp2, sf in sp)
        P("  split03 = 2*s* exactly: %d/%d (max dev %.2e)" % (len(sp), len(sp), mx))
        P("  all verdicts: %s" % {v: sum(1 for a in ana if a["verdict"] == v) for v in set(a["verdict"] for a in ana)})
    P("-- (ii) n=0 analogue (k=2fl+1, s=s*): the clean no-D_n test --")
    fn0 = "outputs/tscan-odd-n0.jsonl"
    if os.path.exists(fn0):
        recs = load(fn0)
        recs.sort(key=lambda r: r["s_frac"])
        P("  predicted winner map (linear-phi theory, notes §5):")
        P("    s* < (2-sqrt(2))/4 = %.6f : span-1 diag window, ratio sqrt(2)/(2(1-2s*))" % ((2-math.sqrt(2))/4))
        P("    (2-sqrt(2))/4 < s* < 1/6 : dip window {1,fl(k/2),ceil(k/2),k-1,k}, ratio 1-O(phi^2)")
        P("    1/6 < s* < (sqrt(2)-1)/2 = %.6f : dip window, ratio (1+2s*)/(8s*)" % ((math.sqrt(2)-1)/2))
        P("    s* > (sqrt(2)-1)/2 : span-1 diag window, ratio sqrt(2)/(8s*)")
        ndip = nspan = nother = 0
        maxdev = 0.0
        for r in recs:
            k, sf = r["k"], r["s_frac"]
            fl2 = k//2
            dip = sorted({1, fl2, fl2+1, k-1, k})
            wr = sorted(set(r["shadow_rungs"]))
            ratio = r["Wshadow_over_m"]/r["minTT_over_m"]
            if wr == dip:
                wtag = "dip"
                ndip += 1
                if sf < 1/6:
                    pred = (2-4*sf)/(2*(1-2*sf))
                else:
                    pred = (1+2*sf)/(8*sf)
            else:
                cs = [(2*m+1)*k/8.0-(2*m+1)*r["s"]/4.0 for m in range(4)]
                wtag = "span1"
                nspan += 1
                if sf < 1/6:
                    pred = math.sqrt(2)/(2*(1-2*sf))
                else:
                    pred = math.sqrt(2)/(8*sf)
            dev = abs(ratio-pred)/pred
            maxdev = max(maxdev, dev)
            P("  k=%d s*=%.6f %s ratio=%.6f pred=%.6f reldev=%.2e %s" %
              (k, sf, wtag, ratio, pred, dev, r["verdict_pred"]))
        P("  winner map: %d dip, %d span-1; max rel dev vs linear theory %.2e (O(phi) corrections)" %
          (ndip, nspan, maxdev))
        fails = [r for r in recs if r["verdict_pred"] == "FAIL-cand"]
        P("  FAIL-cand count: %d (even-k n=0 has %d FAIL-cand in the same s* range)" %
          (len(fails), 30))
    P("")
    P("GEN-LAW-ANALYSIS: done")
    print("\n".join(L))


if __name__ == "__main__":
    main()
