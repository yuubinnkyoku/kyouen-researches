#!/usr/bin/env python3
"""sstar_hi_verify.py - verification driver for the s* in [1/4, 1) hi-range theory.

Checks, over all records in slim format (published 0421z sweeps 16x5 / 38x12 /
710x226 plus the 29 new hi rays):
  P1  minTT: 6-phase table for band 0 (+ band -1 special row) predicts the
      two smallest-xa rungs (tt_pair) and minTT = 2*xa(r2) exactly; the
      recomputed bigint is compared via sha256(str(int)) against the
      recorded minTT.sha256 (full bigint equality).
  P2  window reconstruction: rebuild the tp entries of the recorded
      shadow_rungs only, re-find the best 5-consecutive window, and check it
      reproduces the recorded Wshadow exactly (sha256 of the bigint, plus a
      fixed-point float cross-check rf(W, m) == Wshadow_over_m).
      Since the subset-min is always >= full-min, equality proves
      consistency of record + window.
  P3  winner classification: structural family (VTX-STRADDLE / V+4 / V+5 /
      R1+ / D@2r / VFAM(Theta) / DIAG-TP / OTHER) with closed-form W checks
      (exact bigint where the family is one-sided or vertex-based, trig-form
      ratio otherwise), plus D@2r rung-formula identity checks.
  P4  verdict theorem: band 0 ph0 FAIL iff s* <= sqrt(2)/8; band 0 ph1..ph5
      always NOFAIL; band n>=1 always NOFAIL; band -1 FAIL iff s* >= 1-sqrt(2)/8.
      Winner map (leading order) bracket report for the 29 new rays.

Usage: python3 sstar_hi_verify.py > ../../outputs/sstar-hi-verification.txt
"""
import hashlib, json, math, os, sys

sys.set_int_max_str_digits(600000)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from ray_sweep_gen import gpow, ipow, gmul, rf  # noqa: E402

SQ2 = math.sqrt(2)
B0 = SQ2 / 8.0            # ph0 FAIL boundary (leading order)
PHASES = [(0.0, 0.25), (0.25, 1/3), (1/3, 0.5), (0.5, 2/3), (2/3, 0.75), (0.75, 1.0)]
# winner-map crossover constants (phi -> 0 limits)
C = {
    1: 1 - SQ2/2,          # ph1: DIAG-TP | V+5
    2: SQ2/4,              # ph2: V+5 | DIAG-TP
    3: (2 - SQ2/2)/3,      # ph2: DIAG-TP | R1+
    4: (1 + SQ2/2)/3,      # ph3: R1+ | DIAG-TP
    5: 1 - SQ2/4,          # ph3: DIAG-TP | V+5
    6: SQ2/2,              # ph4: VFAM(4n+4) | DIAG-TP
    7: 1 - SQ2/8,          # ph5: DIAG-TP | D@(4n+4)
}

OUTDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "outputs")
BASE = os.path.dirname(os.path.abspath(__file__))
# Published 0421z sweeps are dependencies (not re-published here): the slim
# files live in the 0421z experiment dir.  Override with K0421Z_OUT for local
# runs against a copy of that dir.
DEP_0421Z_OUT = os.environ.get(
    "K0421Z_OUT",
    os.path.join(BASE, "..", "..", "ktpi-diag-coset-general-rays-0421z-20261223", "outputs"))
SLIM_FILES = [
    os.path.join(DEP_0421Z_OUT, "sweep-16x5-slim.jsonl"),
    os.path.join(DEP_0421Z_OUT, "sweep-38x12-slim.jsonl"),
    os.path.join(DEP_0421Z_OUT, "sweep-710x226-slim.jsonl"),
    os.path.join(BASE, "..", "outputs", "hi-rays-slim.jsonl"),
]


def sha_big(x):
    return hashlib.sha256(str(int(x)).encode()).hexdigest()


def recorded_sha(rec, field):
    v = rec[field]
    if isinstance(v, dict):
        return v["sha256"]
    return sha_big(v)


def load_all():
    recs = []
    for path in SLIM_FILES:
        for line in open(path):
            line = line.strip()
            if line:
                recs.append(json.loads(line))
    return recs


def exact_rung(k, t, r):
    """xa, ha bigints for rung r (same construction as the generator)."""
    N = t * t + 1
    w = gpow((t, -1), 2 * r)
    npow = ipow(N, k - r)
    return abs(w[1] * npow), abs(w[0] * npow)


def mval_of(k, t):
    return ipow(t * t + 1, k)


def phase_of(sfrac):
    for p, (lo, hi) in enumerate(PHASES):
        if lo < sfrac < hi:
            return p
    return -1


def minTT_pair(p, k, n):
    """Predicted (r1, r2) = two smallest-xa rungs; band 0, phase p."""
    half = k // 2
    tbl = {
        0: (half - n, k - 2 * n),
        1: (half - n, k - 2 * n - 1),
        2: (k - 2 * n - 1, half - n),
        3: (k - 2 * n - 1, half - n - 1),
        4: (half - n - 1, k - 2 * n - 1),
        5: (half - n - 1, k - 2 * n - 2),
    }
    return tbl[p]


def avals(p, sfrac):
    """The four smallest fold-values a_1..a_4 (phi units), band 0 phase p."""
    s = sfrac
    tbl = {
        0: [2*s, 4*s, 2-4*s, 2-2*s],
        1: [2*s, 2-4*s, 4*s, 2-2*s],
        2: [2-4*s, 2*s, 2-2*s, 4*s],
        3: [4*s-2, 2-2*s, 2*s, 4-4*s],
        4: [2-2*s, 4*s-2, 4-4*s, 2*s],
        5: [2-2*s, 4-4*s, 4*s-2, 2*s],
    }
    return tbl[p]


def d2r_rungs(p, k, n, r):
    """Predicted rung set of the D@2r window, band 0 phase p (ordered by a)."""
    half = k // 2
    tbl = {
        0: [k-2*n-r, half-n-r, r, half-n+r, k-2*n+r],
        1: [k-2*n-1+r, half-n-r, r, half-n+r, k-2*n-r-1],
        2: [half-n-r, k-2*n-1+r, r, k-2*n-r-1, half-n+r],
        3: [half-n+r-1, k-2*n-r-1, r, k-2*n-1+r, half-n-r-1],
        4: [k-2*n-r-1, half-n+r-1, r, half-n-r-1, k-2*n-1+r],
        5: [k-2*n-2+r, half-n+r-1, r, half-n-r-1, k-2*n-r-2],
    }
    return tbl[p]


def d2r_feasible(p, k, n, r):
    half = k // 2
    rungs = d2r_rungs(p, k, n, r)
    if min(rungs) < 1 or max(rungs) > k:
        return False
    lim = {0: 2*n, 1: 2*n+1, 2: 2*n+1, 3: 2*n+1, 4: 2*n+1, 5: 2*n+2}[p]
    return r <= lim


def classify(rec, rungs_a, a4small):
    """Structural classification of the recorded shadow window.
    rungs_a: dict r -> a_rad (float). a4small: list of (a, r) 4 smallest.
    Returns (family, detail)."""
    k, t = rec["k"], rec["t"]
    half = k // 2
    n = int(rec["s"] // 1)
    sfrac = rec["s_frac"]
    p = phase_of(sfrac)
    wr = rec["shadow_rungs"]
    phi = rec["phi"]
    mval = mval_of(k, t)

    if 0 in wr:
        nz = [r for r in wr if r != 0]
        if set(nz) == set(rec["tt_pair"]):
            return "VTX-STRADDLE", "vertex straddle over the minTT pair"
        if p >= 0 and set(nz) == set(r for _, r in a4small):
            return "V+4", "vertex + 4 smallest-a rungs"
        return "VTX-OTHER", "vertex window, rungs %s" % nz

    wa = sorted(rungs_a[r] / phi for r in wr)
    if p >= 0:
        av = avals(p, sfrac)
        # V+5 = VFAM(2): the 5 smallest-a rungs (a1+a4 = a2+a3 = 2)
        five = sorted(list(av) + [2.0])
        if max(abs(x - y) for x, y in zip(wa, five)) < 1e-4 * max(1.0, wa[0]):
            return "V+5", "5 smallest-a window (= VFAM(2))"
        # R1+(2r): {2r-a1, 2r, 2r+a1, 2r+a2, 2r+a3}, r >= 1
        for r in range(1, 9):
            pat = sorted([2*r - av[0], float(2*r), 2*r + av[0], 2*r + av[1], 2*r + av[2]])
            if max(abs(x - y) for x, y in zip(wa, pat)) < 1e-4 * max(1.0, wa[0]):
                if r == 1:
                    return "R1+", "rung-1 straddle window (R1+(2))"
                lim = {0: 2*n, 1: 2*n+1, 2: 2*n+1, 3: 2*n+1, 4: 2*n+1, 5: 2*n+2}[p]
                return "R1+(%d)" % (2*r), "deep R1+ window, center 2r=%d (r<=%d)" % (2*r, lim)
        # D@2r: symmetric {2r-a2, 2r-a1, 2r, 2r+a1, 2r+a2}
        for r in range(1, 8):
            if d2r_feasible(p, k, n, r):
                pred = d2r_rungs(p, k, n, r)
                if sorted(pred) == sorted(wr):
                    return "D@%d" % (2 * r), "rung set matches D@2r formula (r=%d)" % r
        # VFAM(Theta) shifted: {T-a4, T-a3, T-a2, T-a1, T}
        for T in [4 * n + 4, 4 * n + 2, 4 * n]:
            vf = sorted([T - av[3], T - av[2], T - av[1], T - av[0], float(T)])
            if max(abs(x - y) for x, y in zip(wa, vf)) < 1e-4 * max(1.0, wa[0]):
                return "VFAM(%d)" % T, "shifted v-family, Theta=%d" % T
    # DIAG-TP: rungs near the diag cosets c_m
    cm = [(2 * m + 1) * k / 8.0 - (2 * m + 1) * rec["s"] / 4.0 for m in range(4)]
    if all(any(abs(r - c) <= 1.51 for c in cm) for r in wr):
        return "DIAG-TP", "rungs within +-1 of diag cosets"
    return "OTHER", "a-values %s" % ["%.4f" % x for x in wa]


def closed_form_W(rec, family):
    """Exact bigint W for one-sided / vertex families; None for DIAG-TP/OTHER."""
    k, t = rec["k"], rec["t"]
    phi = rec["phi"]
    wr = [r for r in rec["shadow_rungs"] if r != 0]
    xa = {}
    ha = {}
    for r in set(wr):
        xa[r], ha[r] = exact_rung(k, t, r)
    if family == "V+4":
        return max(xa.values())
    if family == "VTX-STRADDLE":
        return 2 * max(xa.values())
    # one-sided 5-rung window: W = max(xspan, yspan)
    a_of = {r: math.asin(abs(math.sin(2.0 * r * phi))) for r in set(wr)}
    rmin = min(wr, key=lambda r: a_of[r])
    rmax = max(wr, key=lambda r: a_of[r])
    xspan = xa[rmax] - xa[rmin]
    yspan = ha[rmin] - ha[rmax]
    return max(xspan, yspan)


def trig_ratio(rec, family):
    """Closed-form W/minTT ratio (trig), for the note; None if not applicable."""
    k = rec["k"]
    n = int(rec["s"] // 1)
    sfrac = rec["s_frac"]
    p = phase_of(sfrac)
    phi = rec["phi"]
    if p < 0:
        return None
    av = avals(p, sfrac)
    a1, a2 = av[0], av[1]
    if family == "D@2":
        return math.cos(2 * phi)
    if family.startswith("D@"):
        r = int(family[2:]) // 2
        return math.cos(2 * r * phi)
    if family == "V+5":
        return math.cos((1 + a1 / 2) * phi) * math.sin((1 - a1 / 2) * phi) / math.sin(a2 * phi)
    if family == "R1+":
        return math.cos((2 + av[2] + av[3]) / 2 * phi) * math.sin((2 + av[2] - av[3]) / 2 * phi) / math.sin(a2 * phi)
    if family.startswith("VFAM"):
        T = int(family[5:-1])
        return math.cos((T - av[3] / 2) * phi) * math.sin(av[3] * phi / 2) / math.sin(a2 * phi)
    if family == "V+4":
        return math.sin(av[3] * phi) / (2 * math.sin(a2 * phi))
    return None


def main():
    recs = load_all()
    print("loaded %d records" % len(recs))
    p1_fail, p2_fail, p3_fail, p4_fail = [], [], [], []
    rows = []
    for rec in sorted(recs, key=lambda r: (r["s_frac"])):
        k, t = rec["k"], rec["t"]
        half = k // 2
        n = int(rec["s"] // 1)
        sfrac = rec["s_frac"]
        p = phase_of(sfrac)
        phi = rec["phi"]
        mval = mval_of(k, t)
        band = n if n <= 0 else "n>=%d" % n
        # ---- P1: minTT pair + exact minTT
        if n == -1:
            pred = (half, k)
            pp = "band-1"
        elif p >= 0:
            pred = minTT_pair(p, k, n)
            pp = "ph%d" % p
        else:
            pred = None
            pp = "EDGE"
        minTT_sha = recorded_sha(rec, "minTT")
        if pred:
            ok_pair = sorted(rec["tt_pair"]) == sorted(pred)
            xa2, _ = exact_rung(k, t, pred[1])
            ok_val = sha_big(2 * xa2) == minTT_sha
            if not (ok_pair and ok_val):
                p1_fail.append((k, t, rec["tt_pair"], pred, ok_pair, ok_val))
        # ---- P2: window reconstruction from recorded wrungs
        wr = rec["shadow_rungs"]
        tp = []
        for r in wr:
            if r == 0:
                tp.append((math.pi / 2, 0, mval, 0))
                continue
            xa, ha = exact_rung(k, t, r)
            off = abs(math.sin(2.0 * r * phi))
            if off < 0.999:
                a = math.asin(off)
                tp.append((math.pi / 2 - a, xa, ha, r))
                tp.append((math.pi / 2 + a, -xa, ha, r))
            else:
                tp.append((math.pi / 2, 0, mval, r))
        tp.sort()
        best = None
        for i in range(len(tp) - 4):
            q = tp[i:i + 5]
            xs_ = [e[1] for e in q]
            ys_ = [e[2] for e in q]
            Wv = max(max(xs_) - min(xs_), max(ys_) - min(ys_))
            if best is None or Wv < best[0]:
                best = (Wv, q)
        Wsha = recorded_sha(rec, "Wshadow")
        ok_p2 = best is not None and sha_big(best[0]) == Wsha \
            and rf(best[0], mval) == rec["Wshadow_over_m"] \
            and sorted(set(e[3] for e in best[1])) == sorted(set(wr))
        if not ok_p2:
            p2_fail.append((k, t, best[0] if best else None, rec.get("Wshadow_over_m")))
        # ---- P3: classification + closed form
        rungs_a = {r: math.asin(abs(math.sin(2.0 * r * phi))) for r in wr if r != 0}
        allr = set(range(1, 21)) | set(range(max(1, half - 20), min(k, half + 20) + 1)) | set(range(max(1, k - 40), k + 1))
        allr = {r for r in allr if 1 <= r <= k}
        aa = sorted((math.asin(abs(math.sin(2.0 * r * phi))), r) for r in allr)
        a4small = aa[:4]
        fam, detail = classify(rec, rungs_a, a4small)
        cf = closed_form_W(rec, fam)
        ok_cf = None
        if cf is not None:
            ok_cf = sha_big(cf) == Wsha
            if not ok_cf:
                p3_fail.append((k, t, fam, "closed-form sha mismatch", rec.get("Wshadow_over_m")))
        tr = trig_ratio(rec, fam)
        ok_tr = None
        if tr is not None:
            ok_tr = abs(tr - rec["shadow_ratio"]) < 1e-6
            if not ok_tr:
                p3_fail.append((k, t, fam, tr, rec["shadow_ratio"]))
        # ---- P4: verdict
        if n >= 1:
            pred_v = "NOFAIL"
        elif n == 0 and p == 0:
            pred_v = "FAIL-cand" if sfrac <= B0 else "NOFAIL"
        elif n == 0 and p >= 1:
            pred_v = "NOFAIL"
        elif n == -1:
            pred_v = "FAIL-cand" if sfrac >= 1 - B0 else "NOFAIL"
        else:
            pred_v = None
        ok_v = pred_v is None or pred_v == rec["verdict_pred"]
        if not ok_v:
            p4_fail.append((k, t, pred_v, rec["verdict_pred"]))
        # winner-map prediction (leading order, data-corrected n-layered map)
        pred_fam = None
        if n == -1:
            pred_fam = "VTX-STRADDLE" if sfrac >= 1 - B0 else "SIGMA-IMAGE"
        elif p >= 0:
            deep = (n >= 1)
            if p == 0:
                if n == 0:
                    pred_fam = "VTX-STRADDLE" if sfrac <= B0 else "DIAG-TP"
                else:
                    pred_fam = "D@%d" % (4 * n) if sfrac < B0 else "DIAG-TP"
            elif p == 1:
                if sfrac < C[1]:
                    pred_fam = "DIAG-TP"
                else:
                    pred_fam = "V+5" if n == 0 else "VFAM(%d)" % (4 * n + 2)
            elif p == 2:
                if sfrac < C[2]:
                    pred_fam = "D@2" if n == 0 else "D@%d" % (4 * n + 2)
                elif sfrac < C[3]:
                    pred_fam = "DIAG-TP"
                else:
                    pred_fam = "R1+" if n == 0 else "R1+(%d)" % (4 * n + 2)
            elif p == 3:
                if sfrac < C[4]:
                    pred_fam = "R1+" if n == 0 else "R1+(%d)" % (4 * n + 2)
                elif sfrac < C[5]:
                    pred_fam = "DIAG-TP"
                else:
                    pred_fam = "VFAM(4)" if n == 0 else "VFAM(%d)" % (4 * n + 4)
            elif p == 4:
                if sfrac < C[6]:
                    pred_fam = "VFAM(4)" if n == 0 else "VFAM(%d)" % (4 * n + 4)
                else:
                    pred_fam = "DIAG-TP"
            elif p == 5:
                if sfrac < C[7]:
                    pred_fam = "DIAG-TP"
                else:
                    pred_fam = "D@4" if n == 0 else "D@%d" % (4 * n + 4)
        rows.append((k, t, n, sfrac, pp, rec["tt_pair"], fam, rec["shadow_ratio"],
                     rec["verdict_pred"], pred_fam, ok_cf, ok_tr))

    print("\n=== P1 minTT table: %d records, %d failures ===" % (len(recs), len(p1_fail)))
    for f in p1_fail:
        print("  FAIL", f)
    print("\n=== P2 window reconstruction: %d failures ===" % len(p2_fail))
    for f in p2_fail:
        print("  FAIL", f)
    print("\n=== P3 classification + closed forms: %d failures ===" % len(p3_fail))
    for f in p3_fail:
        print("  FAIL", f)
    print("\n=== P4 verdict theorem: %d failures ===" % len(p4_fail))
    for f in p4_fail:
        print("  FAIL", f)

    print("\n=== per-record table ===")
    print("k,t,n,s*,phase,tt_pair,family,ratio,verdict,map_pred,cf_ok,tr_ok")
    for row in rows:
        print(",".join(str(x) for x in row))

    # winner-map agreement stats (all bands, phases 0..5)
    agree = tot = 0
    for (k, t, n, sfrac, pp, tp_, fam, ratio, verd, pred_fam, cf, tr) in rows:
        if pred_fam is None:
            continue
        tot += 1
        if fam == pred_fam:
            agree += 1
        else:
            print("map-mismatch k=%d t=%d n=%d s*=%.6f pred=%s obs=%s" % (k, t, n, sfrac, pred_fam, fam))
    print("\nwinner-map leading-order agreement: %d/%d" % (agree, tot))


if __name__ == "__main__":
    main()
