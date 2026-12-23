"""diag_law_analysis.py — verification driver for the ktpi diagonal-window law.

Checks (per the notes/diag-window-law-proof.md definitions):
  A. TRUE-set break structure: for each n=1..6 break region, the true-center
     sweep winner is D_n below the break and the span-1 diagonal window above;
     all six true b_n brackets contain sqrt(2)/8.
  B. Exact W formula: for every true-center diag winner window,
     W = 2*N^k*sin(pi/4+|abar|)*sin(span*phi)  (abar = alpha-midpoint in rad,
     span in units of 2*phi)  matches the exact-integer Wdiag/minTT to ~1e-12.
  C. Coset law: the alpha/(2*phi) positions of the four diagonal families near
     alpha=0 have cyclic gaps {s*, s*, 1-3s*, s*}; every 5-consecutive subset
     spans exactly 1 unit.
  D. Coverage law (truncated sweep): with the published k//8-centered CD=3
     families, span-1 windows exist iff max_m(d_m) - min_m(d_m) <= 6 where
       d_m = s/4-F0, F1-3s/4, 5s/4-F2, F3-7s/4  (F_m = frac((2m+1)k/8)).
     At n=2 this reduces to j not congruent 0 mod 4; verified against the
     published slim records and the fresh hi reproduction.
  E. Diag ratio law: Wdiag/minTT = sin(pi/4+|abar|)*sin(phi)/sin(4s*phi)
     ~ sqrt(2)/(8s*) for span-1 windows.
"""
import json, math, sys, os

SQ2O8 = math.sqrt(2.0)/8.0
OUT = sys.argv[1] if len(sys.argv) > 1 else "outputs"
HERE = os.path.dirname(os.path.abspath(__file__))


def find_pub(fn):
    """Locate a published slim jsonl: repo kit layout, PUBSLIM env, or local pubslim/."""
    cand_roots = [
        os.environ.get("PUBSLIM") or "",
        # kit layout: research/experiments/<kit>/scripts -> sibling kits' outputs
        os.path.join(HERE, "..", "..", "ktpi-sweep-extension-2330z-20261222", "outputs"),
        os.path.join(HERE, "..", "..", "ktpi-plateau-law-0130z-20261223", "outputs"),
        os.path.join(HERE, "..", "pubslim"),  # local dev layout
    ]
    for root in cand_roots:
        if not root:
            continue
        p = os.path.join(root, fn)
        if os.path.exists(p):
            return p
    return os.path.join(cand_roots[-1], fn)


def load(p):
    recs = []
    with open(p) as f:
        for line in f:
            recs.append(json.loads(line))
    return recs


def centers(k, s):
    """c_m = (2m+1)*rho/4, rho = k/2 - s; sigma_m = +1 (m even), -1 (m odd)."""
    cs = []
    for m in range(4):
        c = (2*m+1)*k/8.0 - (2*m+1)*s/4.0
        sig = 1.0 if m % 2 == 0 else -1.0
        cs.append((c, sig))
    return cs


def alpha_units(r, m, cs):
    """alpha/(2*phi) position of rung r from family m."""
    c, sig = cs[m]
    return sig*(r - c)


def fam_of(r, k, s, tol=2.5):
    """which diagonal family (0..3) rung r belongs to (nearest center)."""
    best, bm = 1e9, None
    for m, (c, sig) in enumerate(centers(k, s)):
        d = abs(r - c)
        if d < best:
            best, bm = d, m
    return bm if best <= tol else None


def analyze_true(rec, verbose=True):
    j, k, t, s = rec["j"], rec["k"], rec["t"], rec["s"]
    phi, sf = rec["phi"], rec["s_frac"]
    cs = centers(k, s)
    # --- B/E: winner diag window structure
    dr = sorted(set(p[0] for p in rec["diag_rungs"]))
    pos = []
    for r in dr:
        m = fam_of(r, k, s)
        pos.append(alpha_units(r, m, cs))
    pos.sort()
    span = pos[-1] - pos[0] if len(pos) >= 2 else 0.0
    abar = (pos[-1]+pos[0])/2.0 if len(pos) >= 2 else 0.0   # units of 2*phi
    abar_rad = 2.0*phi*abar
    # predicted W/N^k for a 5-point window with this span/abar:
    #   xspan = 2 sin(pi/4-abar_rad) sin(span*phi)
    #   yspan = 2 sin(pi/4+abar_rad) sin(span*phi)   ; W = max
    Wpred = 2.0*math.sin(math.pi/4.0+abs(abar_rad))*math.sin(span*phi)
    Wobs = rec["Wdiag_over_m"]
    minTTm = rec["minTT_over_m"]
    ratio_pred = Wpred/(2.0*math.sin(4.0*sf*phi))
    ratio_obs = Wobs/minTTm
    # --- C: coset law over all near-0 family points
    pts = []
    for m, (c, sig) in enumerate(cs):
        for r in range(int(math.floor(c))-3, int(math.floor(c))+4):
            if 1 <= r <= k:
                a = alpha_units(r, m, cs)
                if abs(a) <= 4.5:
                    pts.append(a)
    pts = sorted(set(pts))
    # cyclic gaps of the fractional parts
    fr = sorted(set(round(p - math.floor(p), 12) for p in pts))
    gaps = [fr[i+1]-fr[i] for i in range(len(fr)-1)]
    gaps.append(1.0 - fr[-1] + fr[0])
    # 5-consecutive spans
    spans5 = [pts[i+4]-pts[i] for i in range(len(pts)-4)]
    maxdev_gap = max(abs(g-sf) for g in gaps[:3]) if len(gaps) >= 4 else None
    # the wrap gap should be 1-3s* (positions {u,1-3u,5u,1-7u}, u=s*/4)
    wrap_err = min(abs(g-(1.0-3.0*sf)) for g in gaps)
    maxdev_span = max(abs(sp-1.0) for sp in spans5) if spans5 else None
    return {
        "j": j, "s": s, "sf": sf, "n": int(math.floor(s)),
        "span": span, "abar_u": abar, "abar_rad": abar_rad,
        "Wpred": Wpred, "Wobs": Wobs, "relW": abs(Wpred-Wobs)/Wobs,
        "ratio_pred": ratio_pred, "ratio_obs": ratio_obs,
        "relR": abs(ratio_pred-ratio_obs)/ratio_obs,
        "gaps": gaps, "maxdev_gap": maxdev_gap, "wrap_err": wrap_err,
        "maxdev_span": maxdev_span,
        "drungs": dr, "positions": [round(p, 4) for p in pos],
        "shadow_ratio": rec["shadow_ratio"],
        "winner": "diag" if rec["Wdiag_over_m"] <= rec["Wshadow_over_m"] else "shadow",
        "cos4nphi": math.cos(4.0*int(math.floor(s))*phi),
    }


def coverage_d(k, s):
    """d_m centers of the four truncated (k//8-centered CD=3) families."""
    F = [((2*m+1)*k)//8 for m in range(4)]
    Fr = [((2*m+1)*k)/8.0 - F[m] for m in range(4)]
    d = [s/4.0 - Fr[0], Fr[1] - 3.0*s/4.0, 5.0*s/4.0 - Fr[2], Fr[3] - 7.0*s/4.0]
    return d, max(d)-min(d)


def main():
    print("=== A/B/C/E: true-center sweep verification ===")
    allbr = {}
    for nn in range(1, 7):
        p = os.path.join(OUT, "true-n%d.jsonl" % nn)
        if not os.path.exists(p):
            print("missing", p); continue
        recs = load(p)
        prev_winner = None
        brk = None
        for rec in recs:
            a = analyze_true(rec)
            n = a["n"]
            # winner classification: diag window wins iff Wdiag <= Wshadow
            is_diag = a["winner"] == "diag" and a["span"] < 1.5
            if prev_winner is not None and (not prev_winner) and is_diag and brk is None:
                brk = rec["j"]
            prev_winner = is_diag
            print("j=%d n=%d s*=%.6f span=%.4f abar=%.3f relW=%.2e relR=%.2e "
                  "gaps=[%s] wrap_err=%.2e span5dev=%.2e winner=%s ratio=%.8f cos4nphi=%.8f" %
                  (a["j"], n, a["sf"], a["span"], a["abar_u"], a["relW"], a["relR"],
                   ",".join("%.4f" % g for g in a["gaps"]), a["wrap_err"],
                   a["maxdev_span"] if a["maxdev_span"] is not None else -1,
                   a["winner"], a["ratio_obs"], a["cos4nphi"]))
        if recs:
            sf_prev = None
            for rec in recs:
                a = analyze_true(rec)
                if a["winner"] == "diag" and a["span"] < 1.5:
                    allbr[nn] = (sf_prev, a["sf"])
                    break
                sf_prev = a["sf"]
    print()
    print("=== A: true b_n brackets (first diag-win j) vs sqrt(2)/8 = %.7f ===" % SQ2O8)
    for nn in sorted(allbr):
        lo, hi = allbr[nn]
        ok = (lo is None or lo < SQ2O8) and (hi >= SQ2O8)
        print("n=%d: b_n in (%s, %.6f]  contains sqrt(2)/8: %s" %
              (nn, ("%.6f" % lo) if lo is not None else "-inf", hi, ok))
    print()
    print("=== D: coverage law, truncated families (published slim + hi repro) ===")
    # n=2 region from published plateau-n2-slim + fresh hi repro
    # pubslim inputs live in the published kits (repo-relative), see find_pub()
    files = {
        2: ["plateau-n2-slim.jsonl"],
        3: ["sweep-601-780-slim.jsonl"],
        4: ["sweep-781-950-slim.jsonl"],
        5: ["sweep-1131-1300-slim.jsonl"],
        6: ["plateau-n6-c20-slim.jsonl"],
    }
    for nn, fl in files.items():
        for fn in fl:
            p = find_pub(fn)
            if not os.path.exists(p):
                print("missing", p); continue
            recs = load(p)
            bad = 0
            tot = 0
            for rec in recs:
                s = rec["s"]
                if int(math.floor(s)) != nn:
                    continue
                sf = rec["s_frac"]
                if not (0.15 < sf < 0.26):
                    continue
                k = rec["k"]
                d, spread = coverage_d(k, s)
                # predicted span-1 existence
                pred = spread <= 6.0
                # observed: does the truncated diag window look span-1?
                # span-1 windows have 5 rungs from 4 distinct families near c_m
                dr = sorted(set(p[0] for p in rec["diag_rungs"]))
                cs = centers(k, s)
                fams = set()
                okpos = True
                for r in dr:
                    m = fam_of(r, k, s)
                    if m is None:
                        okpos = False
                        break
                    fams.add(m)
                obs = okpos and len(fams) == 4
                tot += 1
                if pred != obs:
                    bad += 1
                    if bad <= 3:
                        print("  MISMATCH n=%d j=%d pred=%s obs=%s spread=%.4f d=%s" %
                              (nn, rec["j"], pred, obs, spread, ["%.3f" % x for x in d]))
            print("n=%d (%s): %d members checked (s* in (0.15,0.26)), %d mismatches" %
                  (nn, fn, tot, bad))
    print()
    print("=== D2: fresh hi reproduction (published C=16) j=493..497 ===")
    p = os.path.join(OUT, "repro-hi-493-497.jsonl")
    if os.path.exists(p):
        for rec in load(p):
            k, s = rec["k"], rec["s"]
            d, spread = coverage_d(k, s)
            dr = sorted(set(q[0] for q in rec["diag_rungs"]))
            cs = centers(k, s)
            fams = set()
            for r in dr:
                m = fam_of(r, k, s)
                if m is not None:
                    fams.add(m)
            # W-formula check for the truncated diag window (any span)
            pos = sorted(alpha_units(r, fam_of(r, k, s), cs) for r in dr)
            span = pos[-1]-pos[0]
            abar_rad = 2.0*rec["phi"]*(pos[-1]+pos[0])/2.0
            Wpred = 2.0*math.sin(math.pi/4.0+abs(abar_rad))*math.sin(span*rec["phi"])
            relW = abs(Wpred-rec["Wdiag_over_m"])/rec["Wdiag_over_m"]
            print("j=%d spread=%.4f pred-span1=%s obs-4fam=%s j%%4=%d span=%.4f relW=%.2e diag_rungs=%s" %
                  (rec["j"], spread, spread <= 6.0, len(fams) == 4, rec["j"] % 4, span, relW, dr))
    print()
    print("=== D3: S+_2 does not beat minTT at the n=2 final break j=497 ===")
    p = os.path.join(OUT, "repro-hi-493-497.jsonl")
    if os.path.exists(p):
        for rec in load(p):
            if rec["j"] != 497:
                continue
            k, s, phi, sf = rec["k"], rec["s"], rec["phi"], rec["s_frac"]
            # K2856 Lemma B: ratio(S+_2) = cos((4n+1+3s*)phi) sin((1-s*)phi) / sin(4s* phi)
            r_sp = math.cos((9.0+3.0*sf)*phi)*math.sin((1.0-sf)*phi)/math.sin(4.0*sf*phi)
            print("j=497: S+_2 formula ratio = %.8f  (> 1: %s)  vs diag winner ratio %.8f" %
                  (r_sp, r_sp > 1.0, rec["shadow_ratio"]))
    print()
    print("=== F: published (truncated) break members are S+_n windows; true vs published breaks ===")
    pubbrk = {3: ("sweep-601-780-slim.jsonl", 724), 4: ("sweep-781-950-slim.jsonl", 950),
              5: ("sweep-1131-1300-slim.jsonl", 1175), 6: ("plateau-n6-c20-slim.jsonl", 1401)}
    truebrk = {1: 266, 2: 492, 3: 718, 4: 944, 5: 1170, 6: 1396}
    for nn, (fn, jb) in sorted(pubbrk.items()):
        p = find_pub(fn)
        if not os.path.exists(p):
            print("missing", p); continue
        for rec in load(p):
            if rec["j"] != jb:
                continue
            k = rec["k"]
            n = nn
            sp = sorted([2*n+1, k//2-3*n-1, k//2+n+1, k-4*n-1, k])
            print("n=%d published break j=%d shadow_rungs=%s  S+_n=%s  match=%s  ratio=%.8f" %
                  (nn, jb, sorted(rec["shadow_rungs"]), sp,
                   sorted(rec["shadow_rungs"]) == sp, rec["shadow_ratio"]))
    print()
    print("true breaks (first diag win, true-center sweep) vs published truncated breaks:")
    pubstr = {1: "266 (same)", 2: "493 / final 497", 3: "724", 4: "950", 5: "1175", 6: "1401"}
    for nn in range(1, 7):
        print("  n=%d: true j=%d   published truncated break: %s" %
              (nn, truebrk[nn], pubstr[nn]))
    print()
    print("DIAG-LAW-ANALYSIS: done")


if __name__ == "__main__":
    main()
