"""true_full_analysis.py — verification driver for the true-center full-range sweep.

Inputs (local):
  outputs/true-*.jsonl          raw true-mode (C=20, true diagonal centers) records
  pub/hi-*-slim.jsonl           published hi-mode (C=16, k//8 centers) slim records

Checks:
  A. verdict census: all true-mode members j=41..1300 NOFAIL (sweep criterion:
     some candidate window has W < minTT), 0 FAIL-cand.
  B. D-winner census: winner windows have D > W (no D-winner), matching the
     published sweep state; also D >= minTT census on winner windows.
  C. winner census by window identity (exact integers): the shadow scan sees
     the whole upper arc, so a diagonal winner window is found by both scans
     (Wdiag == Wshadow, same rungs). Classify per j: diag-window winner vs
     shadow-only winner; first span-1 diag win per plateau-cycle; b_n(true)
     brackets re-derived over the full range.
  D. hi vs true: verdict identical at every j; tt_pair identical (C=20 did
     not change minTT); winner-type diff census; best-W improvement census.
  E. exact W formula + ratio law on every diag winner window (extends the
     0250z 41-record verification to the full range): for a window with
     coset positions spanning `span` units (of 2*phi) centered at abar,
     W = 2*N^k*sin(pi/4+|abar_rad|)*sin(span*phi); span-1 ratio law
     Wdiag/minTT -> sqrt(2)/(8 s*).
"""
import json, math, glob, sys

sys.set_int_max_str_digits(600000)

TRUE_FILES = sorted(glob.glob("outputs/true-*.jsonl"))
HI_FILES = sorted(glob.glob("pub/hi-*-slim.jsonl"))
SQ2O8 = math.sqrt(2.0) / 8.0


def load_true():
    recs = {}
    for f in TRUE_FILES:
        for line in open(f):
            r = json.loads(line)
            j = r["j"]
            if 41 <= j <= 1300:
                recs[j] = r
    return recs


def load_hi():
    recs = {}
    for f in HI_FILES:
        for line in open(f):
            r = json.loads(line)
            j = r["j"]
            if 41 <= j <= 1300 and j not in recs:
                recs[j] = r
    return recs



def bigcmp(a: str, b: str) -> int:
    """Compare two non-negative integer decimal strings without int()."""
    a = a.lstrip("0") or "0"
    b = b.lstrip("0") or "0"
    if len(a) != len(b):
        return -1 if len(a) < len(b) else 1
    return -1 if a < b else (1 if a > b else 0)

def centers(k, s):
    cs = []
    for m in range(4):
        c = (2 * m + 1) * k / 8.0 - (2 * m + 1) * s / 4.0
        sig = 1.0 if m % 2 == 0 else -1.0
        cs.append((c, sig))
    return cs


def alpha_units(r, m, cs):
    c, sig = cs[m]
    return sig * (r - c)


def fam_of(r, k, s, tol=3.5):
    best, bm = 1e9, None
    for m, (c, sig) in enumerate(centers(k, s)):
        d = abs(r - c)
        if d < best:
            best, bm = d, m
    return bm if best <= tol else None


def diag_window_struct(rec):
    """span/abar (units of 2*phi) of the diag winner window; None if the
    rungs do not sit in the 4 diagonal families."""
    j, k, s = rec["j"], rec["k"], rec["s"]
    cs = centers(k, s)
    dr = sorted(set(p[0] for p in rec["diag_rungs"]))
    if not dr or len(dr) < 2:
        return None
    pos = []
    for r in dr:
        m = fam_of(r, k, s)
        if m is None:
            return None
        pos.append(alpha_units(r, m, cs))
    pos.sort()
    span = pos[-1] - pos[0]
    abar = (pos[-1] + pos[0]) / 2.0
    return {"span": span, "abar_u": abar, "drungs": dr}


def main():
    out = []
    P = out.append
    true = load_true()
    hi = load_hi()
    js = sorted(true)

    P("=== A. verdict census (true mode, C=20, true diagonal centers) ===")
    P("members: %d (j=%d..%d)" % (len(js), js[0], js[-1]))
    missing = [j for j in range(41, 1301) if j not in true]
    P("missing j in 41..1300: %s" % (missing if missing else "none"))
    nofail = sum(1 for j in js if true[j]["verdict_pred"] == "NOFAIL")
    failc = sum(1 for j in js if true[j]["verdict_pred"] != "NOFAIL")
    P("NOFAIL: %d / %d   FAIL-cand: %d" % (nofail, len(js), failc))
    beats_sh = sum(1 for j in js if true[j]["shadow_beats"])
    beats_dg = sum(1 for j in js if true[j]["diag_beats"])
    P("shadow_beats: %d  diag_beats: %d" % (beats_sh, beats_dg))

    P("")
    P("=== B. D-winner census (exact integers, true mode) ===")
    dle_sh = dle_dg = dlt_minTT = 0
    for j in js:
        r = true[j]
        Ws, Ds, Wd, Dd, mTT = (r["Wshadow"], r["Dshadow"], r["Wdiag"],
                               r["Ddiag"], r["minTT"])
        if bigcmp(Ds, Ws) <= 0:
            dle_sh += 1
        if r["diag_beats"] and bigcmp(Dd, Wd) <= 0:
            dle_dg += 1
        if bigcmp(Ds, mTT) < 0 or (r["diag_beats"] and bigcmp(Dd, mTT) < 0):
            dlt_minTT += 1
    P("shadow winner windows with D <= W (D-winners): %d" % dle_sh)
    P("diag winner windows (beating) with D <= W (D-winners): %d" % dle_dg)
    P("winner windows with D < minTT: %d" % dlt_minTT)

    P("")
    P("=== C. winner census by window identity (exact integers) ===")
    def winner_kind(r):
        if isinstance(r.get("Wshadow"), dict):
            # slim (published hi) record: compare via float over_m ratios
            Ws, Wd = float(r["Wshadow_over_m"]), float(r["Wdiag_over_m"])
            if Wd < Ws * (1 - 1e-15):
                return "diag-strict"
            if Wd > Ws * (1 + 1e-15):
                return "shadow"
            return "diag-shared"
        else:
            c = bigcmp(r["Wdiag"], r["Wshadow"])
        if c < 0:
            return "diag-strict"
        if c > 0:
            return "shadow"
        sr = sorted(r["shadow_rungs"])
        dr = sorted(set(p[0] for p in r["diag_rungs"]))
        if sr == dr:
            return "diag-shared"
        return "equal-diff-windows"
    kinds = {}
    for j in js:
        kinds.setdefault(winner_kind(true[j]), []).append(j)
    for k in sorted(kinds):
        P("%s: %d" % (k, len(kinds[k])))
    # diag winner (shared or strict) with span-1 structure
    diag_win = []
    for j in js:
        r = true[j]
        wk = winner_kind(r)
        if wk in ("diag-shared", "diag-strict"):
            st = diag_window_struct(r)
            diag_win.append((j, wk, st))
    n_span1 = sum(1 for j, wk, st in diag_win if st and abs(st["span"] - 1.0) < 0.25)
    n_struct = sum(1 for j, wk, st in diag_win if st)
    P("diag winner windows: %d  with family structure: %d  span~1: %d" %
      (len(diag_win), n_struct, n_span1))
    dj = sorted(j for j, wk, st in diag_win if st and abs(st["span"] - 1.0) < 0.25)
    runs = []
    if dj:
        st0, pr = dj[0], dj[0]
        for j in dj[1:]:
            if j == pr + 1:
                pr = j
            else:
                runs.append((st0, pr))
                st0 = pr = j
        runs.append((st0, pr))
    P("span-1 diag-win runs (contiguous): %s" % runs)
    P("first diag-window win per plateau-cycle (first diag winner j after dip j0):")
    dips = [226, 452, 678, 904, 1130]
    brackets = []
    alldiag = sorted(j for j, wk, st in diag_win)
    for n, j0 in enumerate(dips, start=1):
        hi_bound = dips[n] if n < len(dips) else 1301
        seg = [j for j in alldiag if j0 <= j < hi_bound]
        if seg:
            first = seg[0]
            prev = first - 1
            b_lo = true[prev]["s_frac"] if prev in true else None
            b_hi = true[first]["s_frac"]
            brackets.append((n, first, b_lo, b_hi))
            P("  n=%d: first diag-window win j=%d  b_%d(true) in (%s, %.6f]" %
              (n, first, n, ("%.6f" % b_lo) if b_lo is not None else "-inf", b_hi))
    for n, first, b_lo, b_hi in brackets:
        ok = (b_lo is None or b_lo < SQ2O8) and (b_hi >= SQ2O8)
        P("  bracket n=%d contains sqrt(2)/8=%.7f: %s" % (n, SQ2O8, ok))

    P("")
    P("=== D. hi (published C=16, k//8 centers) vs true (C=20, true centers) ===")
    P("hi members loaded: %d" % len(hi))
    common = sorted(set(true) & set(hi))
    P("common members: %d" % len(common))
    vdiff = [j for j in common if true[j]["verdict_pred"] != hi[j]["verdict_pred"]]
    P("verdict diffs: %d %s" % (len(vdiff), vdiff if vdiff else ""))
    ttdiff = [j for j in common if true[j]["tt_pair"] != hi[j]["tt_pair"]]
    P("tt_pair diffs: %d %s" % (len(ttdiff), ttdiff if ttdiff else ""))
    # best-W improvement: true best window strictly better than hi best window
    # (hi slim has hashed ints, so compare via the float over_m ratios)
    improve = []
    for j in common:
        rt, rh = true[j], hi[j]
        bt = min(float(rt["Wshadow_over_m"]), float(rt["Wdiag_over_m"]))
        bh = min(float(rh["Wshadow_over_m"]), float(rh["Wdiag_over_m"]))
        if bt < bh * (1 - 1e-12):
            improve.append((j, bh / bt))
    P("members where true best W strictly improves hi best W: %d" % len(improve))
    if improve:
        mx = max(improve, key=lambda x: x[1])
        P("  max improvement factor: %.6f at j=%d" % (mx[1], mx[0]))
    # winner-kind diff census
    wdiff = {}
    for j in common:
        wt, wh = winner_kind(true[j]), winner_kind(hi[j])
        if wt != wh:
            wdiff.setdefault((wh, wt), []).append(j)
    for (wh, wt), jl in sorted(wdiff.items()):
        P("winner kind hi=%s -> true=%s: %d members; j-list head: %s" %
          (wh, wt, len(jl), jl[:24]))
    # tightest member over the range (min best-ratio)
    best = min(js, key=lambda j: min(float(true[j]["Wshadow_over_m"]), float(true[j]["Wdiag_over_m"])) / float(true[j]["minTT_over_m"]))
    r = true[best]
    P("tightest member: j=%d best-ratio=%.10f (winner=%s)" %
      (best, min(float(r["Wshadow_over_m"]), float(r["Wdiag_over_m"])) / float(r["minTT_over_m"]), winner_kind(r)))

    P("")
    P("=== E. exact W formula + ratio law on all diag winner windows ===")
    relWs = []
    relRs = []
    nostruct = 0
    for j, wk, st in diag_win:
        r = true[j]
        if not st:
            nostruct += 1
            continue
        phi = r["phi"]
        sf = r["s_frac"]
        abar_rad = 2.0 * phi * st["abar_u"]
        Wpred = 2.0 * math.sin(math.pi / 4.0 + abs(abar_rad)) * math.sin(st["span"] * phi)
        Wobs = float(r["Wdiag_over_m"])
        relW = abs(Wpred - Wobs) / Wobs
        relWs.append((relW, j, st["span"]))
        if abs(st["span"] - 1.0) < 0.25 and sf < 0.25:
            # plateau regime: minTT = 2 m sin(4 s* phi) exactly (cluster
            # rungs k/2-n, k-2n), so
            #   ratio = sin(pi/4+|abar|) sin(phi) / sin(4 s* phi)  [exact]
            #   and first-order ratio -> sqrt(2)/(8 s*).
            ratio_exact = (math.sin(math.pi / 4.0 + abs(abar_rad)) *
                           math.sin(phi) / math.sin(4.0 * sf * phi))
            ratio_obs = Wobs / float(r["minTT_over_m"])
            relRs.append((abs(ratio_exact / ratio_obs - 1.0),
                          abs(math.sqrt(2.0) / (8.0 * sf) / ratio_obs - 1.0), j))
    relWs.sort()
    relRs.sort()
    P("diag winner windows with family structure: %d (without: %d)" % (len(relWs), nostruct))
    P("W-formula relW: max=%.3e (j=%d span=%.4f)  median=%.3e  min=%.3e" %
      (relWs[-1][0], relWs[-1][1], relWs[-1][2],
       relWs[len(relWs) // 2][0], relWs[0][0]))
    if relRs:
        mx_ex = max(relRs, key=lambda x: x[0])
        mx_fo = max(relRs, key=lambda x: x[1])
        P("span-1 ratio law (plateau regime, s*<0.25, minTT=2m sin(4s*phi)): n=%d" % len(relRs))
        P("  exact-form rel: max=%.3e (j=%d)  median=%.3e" %
          (mx_ex[0], mx_ex[2], relRs[len(relRs) // 2][0]))
        P("  first-order vs sqrt(2)/(8s*): max rel=%.3e (j=%d)  median=%.3e" %
          (mx_fo[1], mx_fo[2], relRs[len(relRs) // 2][1]))
    P("note: hump-regime diag winners (s*>=0.25) use other minTT rungs;")
    P("the W formula above is regime-independent and covers them all.")

    P("")
    P("TRUE-FULL-ANALYSIS: END (expect A: 1260 NOFAIL / 0 FAIL-cand;")
    P("B: 0 D-winners; C: brackets contain sqrt(2)/8; D: verdict+tt_pair")
    P("0 diffs; E: relW at float precision)")

    txt = "\n".join(out) + "\n"
    sys.stdout.write(txt)
    with open("outputs/true-full-analysis.txt", "w") as f:
        f.write(txt)


if __name__ == "__main__":
    main()
