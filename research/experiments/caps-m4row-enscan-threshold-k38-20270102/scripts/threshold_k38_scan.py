#!/usr/bin/env python3
"""caps-m4row-enscan-threshold-k38 (2027-01-02, 0500z fast lane)

Pre-publication extension of the K8490/K8491/K8492/K8495/K8497
single-scalar threshold program to k = 38, BEFORE any T38-EXACT kit
exists (the k = 38 en_scan table has never been published in any form;
even the T36/T37 kits are still unpublished at this point).  The kit
computes the k = 38 table by TWO INDEPENDENT PATHS (direct exact
Newton scan vs the K8490 threshold model), machine-proves the row-0
truncation soundness lemma (K8495 G6 pattern) for the future T38 kit
in advance, extends the K8496 two-reading census to k = 38, and adds a
NEW systematic BASE-SENSITIVITY study: the first in the program.

Headline findings (all exact-arithmetic machine checks below):

  * a0(38) = 137, a0(39) = 142 (THRESH-FLIP re-derivation).
  * First pass N = 99 = a0(38) - 38 (two paths, 0 mismatches,
    688 bad entries, N = 55..99).
  * The 49-k band-start law BREAKS at k = 38 (f(55) = 12 != 11) --
    cleanly, not marginally: row 11 has ZERO thresholds above r(55)
    and is clean on the whole window.  The law held for exactly
    three consecutive k (35, 36, 37).
  * The start-gap monotone series 3, 2, 1 breaks (back to 2).
  * k = 37's marginal band head does NOT recur: row 12 re-enters as
    a FULL staircase row (count 28 = 40-12, 27 thresholds above
    r(55)); the N = 55 failing set is a perfect staircase 40-i on
    rows 12..37.
  * The VALUE census at the canonical base: violations rows 23..36,
    jmax = k-i, so lo(38) = 23 -- the +1/k lo trend stalls (lo(37) =
    lo(38) = 23) and the [k-14, k-2] band law breaks at k = 38 AT
    THE CANONICAL BASE -- but only MARGINALLY: row 23 is a NEAR-TIE
    (gap(t_15, t_0) ~ 2.2e-4).
  * BASE SENSITIVITY (first systematic study in the program):
    - verdict/exit plateau: bases 90..200 give IDENTICAL failing-row
      sets and exit tables; count differences are confined to the
      four dip points and drift monotonically with the base; bases
      60/70/80 (windows reaching below the stable region) shift
      early-N verdicts.
    - the lo-row is a base-drifting near-tie at EVERY k = 35..38:
      lo flips 22->21 (k=35, base 121), 23->22 (k=36, base 100) and
      22->21 (k=200), 24->23 (k=37, base 90) and 23->22 (base 137),
      24->23 (k=38, base 110).  The published lo(k) series is
      canonical-base-relative; the k-14 band law at k = 38 continues
      at bases <= 105 and breaks at the canonical base.
    - gap(t_jmax, t_0) at the lo-row < 1e-3 at k = 35..38
      (4.7e-6 / 2.8e-4 / 5.0e-4 / 2.2e-4): lo(k) is the t_0-vs-
      top-of-support crossover row.
    - the tie identity t_{k-1,0} == t_{k-1,1} is base-INVARIANT
      (14/14 bases at k = 38).
  * Anatomy: identical stalls 14 (incl. the FIRST-EVER window-start
    stall at N = 55 and the (97, 98) degenerate pair {37:3} with exit
    99 -- even-k pair type, parity alternation 7th consecutive k),
    deviant stalls 4 (new program record), dips (62,14):-11,
    (67,16):-15, (85,26):-9, (89,29):-2 all at N = exit-1; the dip
    rows leave the band head for the first time (head row 12 clean;
    dips at dec-regime rows 14, 16 and inc-regime rows 26, 29).
  * Two-reading census: j0-early rows {26, 29} (7 -> 9 total),
    transition band [21, 24] WIDTH 4 (second ever, after k = 36),
    split <-> anomaly bijection 4/4 (doubled from 2/2), j0-early
    subtype 2/4, tie identity 11/11.
  * G6 row-0 truncation soundness for the FUTURE T38 kit:
    LP > 37*LS (349/342 bits) => top39(N) > 0 for ALL N >= 1; the
    38-point row-0 scan is verdict-equivalent to the true 39-point
    certificate for every N >= 1 (the T38 kit can consume this).

Everything below is exact rational arithmetic (Fraction) or exact
integer arithmetic; every gate is fail-closed (exit 1 on the first
failed check).  No literal object tables: every object (R_38, R_37',
families, Newton forms) is recomputed at run time from the PUBLISHED
T35-EXACT kit engine, pinned by git blob SHA.

Gates
  P0  provenance: published T35 kit script pinned by blob SHA,
      imported main-guard-safe; published t35 output ALL PASS.
  P1  a0 re-derivation (THRESH-FLIP conditions, minimality scan):
      a0(38) = 137, a0(39) = 142.
  A1  k=38 construction: integrality of R_38 / R_37' s-coefficients,
      bivariate identity 37^37 G_38 = 38^(a-38) R_38 - 38*37^(a-38)
      R_37' on a in {137,138,150} x s in 0..37, deg_a validation at
      a in {137,138,165}, family degree shapes.
  A2  k=38 scan: threshold model table vs direct exact scan,
      ZERO mismatches, N = 55..99, 688 bad entries, first pass
      N = 99 = a0(38) - 38.
  A3  k=38 ncP laws: nonnegativity, prefix support j <= k-i,
      nonzero law (k+1)-i; row 0 read in its TRUE 39-point form.
  A4  k=38 jmax census at the canonical base: violations exactly
      rows 23..36 with jmax = k-i; lo(38) = 23; the [k-14, k-2]
      band law breaks at the canonical base (band [23,36] != [24,36]);
      row 23 near-tie quantified (0 < gap < 1/1000); crossover row
      structure (row 22: jmax = 0, top1-top2 gap < 1/1000).
  A5  k=38 anatomy: identical stalls (14) incl. the first-ever N=55
      window-start stall and the (97,98) degenerate pair; deviant
      stalls (4, new record); f(55) = 12 (49-k law broken CLEANLY,
      row 11 fully clean); start gap 2 (series 3,2,1,2); full
      staircase 40-i on rows 12..37; no marginal head; dips
      (62,14), (67,16), (85,26), (89,29) all at N = exit-1; no
      other count anomalies.
  A6  k=38 row-0 truncation soundness (G6 pattern): LP > 37*LS
      => top39(N) > 0 for ALL N >= 1; finite scans; 38-pt vs 39-pt
      verdict equivalence.
  B1  K8496 two-reading census at k=38: lo = 23, j0-early {26,29},
      dec 12..20, trans [21,22,23,24] (width 4, second ever),
      inc 25..36, tie identity 11/11, split {14,16,26,29} iff count
      anomaly, bijection 4/4, j0-early subtype 2/4.
  D1  k=38 base sweep (14 bases): verdict/exit plateau at bases
      90..200; pinned verdict diffs at 60/70/80; count diffs
      confined to the four dip points (pinned per base); dip-count
      drift table (pinned).
  D2  lo-row base sweep at k=35..38 (12 bases each, pinned flip
      points); canonical censuses re-derived (k=35 [21,33] =
      K8495 G3 / K8496 F1, k=36 [22,34], k=37 [23,35] = K8497).
  D3  lo-row near-tie gaps at canonical bases, k=35..38: all
      0 < gap(t_jmax, t_0) < 1/1000 (exact Fractions recorded);
      row lo-1 jmax = 0 with top1-top2 gap < 1/1000.
  D4  tie identity t_{37,0} == t_{37,1} across all 14 sweep bases.
  G8  tamper battery: 10 mutations of pinned expectations must each
      be detected.

Usage (from anywhere, <repo_root> = a checkout of kyouen-researches):

    python3 threshold_k38_scan.py <repo_root>

Provenance: the published t35 kit script is imported from the repo and
pinned by git blob SHA; its published output json must be ALL PASS.
The k=38 construction follows the K8497 convention with a0(38) = 137
(exact-confirmed here by THRESH-FLIP): apts 50..88, spts 50..87, scan
base 135 = a0(38)-2, window N = 55..99.  All shape parameters are
require()-checked, never silently assumed.
"""
import hashlib
import importlib
import json
import sys
from fractions import Fraction
from pathlib import Path

K38 = 38
BLOB_SHA_T35 = "3f36104fef5db16957c966242804072d8c0546fe"
PUB_SCRIPT = "research/experiments/caps-m4row-t35exact-20270102/scripts/verify_t35exact.py"
PUB_OUTPUT = "research/experiments/caps-m4row-t35exact-20270102/output/t35_verification.json"

CHECKS = {"n": 0}
FAILED = []


def require(cond, msg):
    CHECKS["n"] += 1
    if not cond:
        FAILED.append(msg)
        raise AssertionError(msg)


# ---------------------------------------------------------------- provenance
def load_published(repo):
    sp = Path(repo) / PUB_SCRIPT
    src = sp.read_text()
    b = src.encode()
    blob = hashlib.sha1(b"blob %d\x00" % len(b) + b).hexdigest()
    require(blob == BLOB_SHA_T35,
            "P0: published t35 script blob sha %s != pin" % blob)
    sys.path.insert(0, str(sp.parent))
    try:
        mod = importlib.import_module("verify_t35exact")
    finally:
        sys.path.pop(0)
    pub_out = json.loads((Path(repo) / PUB_OUTPUT).read_text())
    require(pub_out.get("status") == "ALL PASS",
            "P0: published t35 output not ALL PASS")
    return mod


# ------------------------------------------------------------- THRESH-FLIP
def a0_of(k, lo, hi):
    """Smallest A in [lo, hi] with k^(A-2) <= (k-1)^(A-1) and
    (k-1)^A < k^(A-1); require()-checked minimality window."""
    def ok(A):
        return (k ** (A - 2) <= (k - 1) ** (A - 1)
                and (k - 1) ** A < k ** (A - 1))
    first = None
    for A in range(lo, hi + 1):
        if ok(A):
            first = A
            break
    require(first is not None, "P1: no a0 in window for k=%d" % k)
    for A in range(lo, first):
        require(not ok(A), "P1: a0(%d) minimality broken at A=%d" % (k, A))
    return first


# ------------------------------------------------------- object constructors
def make_builders(M, k):
    """Return (P_fn, Sp_fn) building the integer s-coefficient lists of
    R_k(a,s) = (k-1)^(k-1) Q_k(a, (a-(k-1)+s)/(k-1)) and
    R_{k-1}'(a,s) = (k-1)^(k-1) (s+1) Q_{k-1}(a, (a-(k-1)+s)/(k-1)),
    the (k+1)-th / (k+2)-th consumption of the S-side convention
    (mult power = divisor = k-1; established k=29, K8484)."""
    div = k - 1

    def P_fn(a):
        q, r = M.Q_of(a, k)
        require(all(x == 0 for x in r),
                "P%d: T-FACTOR division failed at a=%d" % (k, a))
        cs = M.subst_lin(q, a - div, div, div)
        for x in cs:
            require(x.denominator == 1,
                    "P%d: non-integer s-coefficient at a=%d" % (k, a))
        return [int(x) for x in cs]

    def Sp_fn(a):
        q, r = M.Q_of(a, k - 1)
        require(all(x == 0 for x in r),
                "R%dp: T-FACTOR division failed at a=%d" % (k - 1, a))
        cs = M.subst_lin(q, a - div, div, div)
        out = [Fraction(0)] * k
        for i, c in enumerate(cs):
            out[i] += c
            out[i + 1] += c
        for x in out:
            require(x.denominator == 1,
                    "R%dp: non-integer (s+1)-coefficient at a=%d" % (k - 1, a))
        return [int(x) for x in out]

    return P_fn, Sp_fn


def build_family(M, k):
    """Families over the K8497-convention grid apts = [k+12, 2k+12],
    spts = [k+12, 2k+11]."""
    P_fn, Sp_fn = make_builders(M, k)
    apts = list(range(k + 12, 2 * k + 13))
    spts = list(range(k + 12, 2 * k + 12))
    require(len(apts) == k + 1 and len(spts) == k,
            "family grid shape k=%d" % k)
    Pv = {a: P_fn(a) for a in apts}
    Sv = {a: Sp_fn(a) for a in spts}
    famP = [M.newton_from_values([Pv[a][i] for a in apts]) for i in range(k)]
    famS = [M.newton_from_values([Sv[a][i] for a in spts]) for i in range(k)]
    return {"P": P_fn, "Sp": Sp_fn, "apts": apts, "spts": spts,
            "famP": famP, "famS": famS}


def construction_gate(M, k, a0, obj, rep, tag):
    """Integrality + bivariate identity + deg_a validation + shapes."""
    div = k - 1
    P_fn, Sp_fn = obj["P"], obj["Sp"]
    for a in (a0, a0 + 1, 150):
        Rv = P_fn(a)
        Sp = Sp_fn(a)
        qkv, _ = M.Q_of(a, k)
        qjm, _ = M.Q_of(a, k - 1)
        for s in range(0, k):
            v = Fraction(a - div + s, div)
            G = (k ** (a - k) * M.pval(qkv, v)
                 - k * div ** (a - k) * (s + 1) * M.pval(qjm, v))
            rhs = Fraction(k ** (a - k) * M.pval(Rv, s)
                           - k * div ** (a - k) * M.pval(Sp, s), div ** div)
            require(G == rhs, "%s: identity fail a=%d s=%d" % (tag, a, s))
    famP, famS = obj["famP"], obj["famS"]
    apts, spts = obj["apts"], obj["spts"]
    for at in (a0, a0 + 1, 165):
        dP = P_fn(at)
        dS = Sp_fn(at)
        for i in range(k):
            require(M.newton_eval(famP[i], apts[0], at) == dP[i],
                    "%s: P deg_a mismatch a=%d i=%d" % (tag, at, i))
            require(M.newton_eval(famS[i], spts[0], at) == dS[i],
                    "%s: S deg_a mismatch a=%d i=%d" % (tag, at, i))
    require(famP[0][k] != 0, "%s: lead P_0 zero (deg < %d)" % (tag, k))
    for i in range(1, k):
        require(famP[i][k] == 0,
                "%s: famP[%d] top coeff nonzero (deg %d)" % (tag, i, k))
    for i in range(k):
        require(len(famS[i]) == k, "%s: famS[%d] length != k" % (tag, i))
    rep[tag + "_construction"] = {
        "checks": CHECKS["n"], "identity_grid": [a0, a0 + 1, 150],
        "deg_a_validation_points": [a0, a0 + 1, 165],
        "apts": [apts[0], apts[-1]], "spts": [spts[0], spts[-1]],
        "status": "PASS",
    }


# ------------------------------------------------------------ scan + model
def nc_forms(M, obj, base):
    k = len(obj["famP"])
    EVAL = list(range(base, base + k))
    ncP = [M.newton_from_values(
        [M.newton_eval(obj["famP"][i], obj["apts"][0], a) for a in EVAL])
        for i in range(k)]
    ncS = [M.newton_from_values(
        [M.newton_eval(obj["famS"][i], obj["spts"][0], a) for a in EVAL])
        for i in range(k)]
    return EVAL, ncP, ncS


def r_of(k, N):
    return Fraction(k ** (N - 1), (k - 1) ** N)


def nbad_model(k, ncP, ncS, i, N):
    r = r_of(k, N)
    s = [r * ncP[i][j] - ncS[i][j] for j in range(len(ncP[i]))]
    return sum(1 for c in s if c < 0) + (1 if s[0] <= 0 else 0)


def model_table(k, ncP, ncS, nwin):
    return {N: {i: nb for i in range(k)
                if (nb := nbad_model(k, ncP, ncS, i, N))}
            for N in range(nwin[0], nwin[1])}


def direct_table(M, k, obj, base, nwin):
    out = {}
    for N in range(nwin[0], nwin[1]):
        bad = {}
        for i in range(k):
            ev = [k ** N * M.newton_eval(obj["famP"][i], obj["apts"][0], a)
                  - k * (k - 1) ** N * M.newton_eval(obj["famS"][i],
                                                    obj["spts"][0], a)
                  for a in range(base, base + k)]
            nc = M.newton_from_values(ev)
            nb = sum(1 for c in nc if c < 0) + (1 if nc[0] <= 0 else 0)
            if nb:
                bad[i] = nb
        out[N] = bad
    return out


def table_mismatches(t1, t2):
    out = []
    for N in sorted(set(t1) | set(t2)):
        if t1.get(N) != t2.get(N):
            out.append(N)
    return out


# ------------------------------------------------------------------- gates
def ncp_laws_gate(M, k, obj, base, rep, tag):
    EVAL, ncP, ncS = nc_forms(M, obj, base)
    neg = [(i, j) for i in range(k) for j in range(len(ncP[i]))
           if ncP[i][j] < 0]
    require(not neg, "%s: ncP negative entries %s" % (tag, neg[:5]))
    for i in range(k):
        for j in range(len(ncP[i])):
            require((ncP[i][j] != 0) == (j <= k - i),
                    "%s: prefix support law broken at i=%d j=%d" % (tag, i, j))
    for i in range(1, k):
        nz = sum(1 for c in ncP[i] if c != 0)
        require(nz == (k + 1) - i,
                "%s: nonzero law i=%d nz=%d" % (tag, i, nz))
    nz0_k = sum(1 for c in ncP[0] if c != 0)
    require(nz0_k == k, "%s: row0 %d-pt nonzero %d" % (tag, k, nz0_k))
    EVALbig = list(range(base, base + k + 1))
    ncP0_big = M.newton_from_values(
        [M.newton_eval(obj["famP"][0], obj["apts"][0], a) for a in EVALbig])
    require(len(ncP0_big) == k + 1, "%s: row0 big form length" % tag)
    require(sum(1 for c in ncP0_big if c != 0) == k + 1,
            "%s: row0 true %d-pt nonzero != %d" % (tag, k + 1, k + 1))
    require(ncP0_big[:k] == ncP[0],
            "%s: row0 %d-pt nc != first %d of true form" % (tag, k, k))
    rep[tag + "_ncp_laws"] = {
        "checks": CHECKS["n"], "ncp_negative": 0,
        "prefix_support_law": True, "nonzero_law_rows_1_plus": True,
        "row0_%dpt_nonzero" % k: nz0_k,
        "row0_true_%dpt_nonzero" % (k + 1): k + 1,
        "nonzero_law_holds_all_rows_in_true_form": True,
        "status": "PASS",
    }
    return EVAL, ncP, ncS


def jmax_census(k, ncP, ncS):
    cens = {}
    for i in range(k):
        ths = {j: Fraction(ncS[i][j], ncP[i][j])
               for j in range(len(ncP[i])) if ncP[i][j] > 0}
        cens[i] = max(ths, key=lambda j: ths[j])
    return cens


def thresholds_of(k, ncP, ncS, i):
    return {j: Fraction(ncS[i][j], ncP[i][j])
            for j in range(len(ncP[i])) if ncP[i][j] > 0}


def anatomy(mt, nwin, k):
    ident = [N for N in range(nwin[0], nwin[1] - 1)
             if mt[N] and mt[N] == mt.get(N + 1)]
    dev = [N for N in range(nwin[0], nwin[1] - 1)
           if mt[N] and mt[N] != mt.get(N + 1)
           and sorted(mt[N]) == sorted(mt.get(N + 1, {}))]
    exits = {}
    for i in range(k):
        if mt[nwin[0]].get(i):
            for N in range(nwin[0] + 1, nwin[1]):
                if not mt[N].get(i):
                    exits[i] = N
                    break
    ex = sorted(exits.values())
    gaps = [b - a for a, b in zip(ex, ex[1:])]
    dips = {}
    for i in exits:
        Nf = exits[i] - 1
        c = mt[Nf].get(i)
        if c is not None and c != (k + 2) - i:
            dips["%d,%d" % (Nf, i)] = c
    return {"identical_stalls": ident, "deviant_stalls": dev,
            "exits": exits, "gaps": gaps, "f55": min(mt[nwin[0]]),
            "rows": len(mt[nwin[0]]), "start_gap": ex[0] - nwin[0],
            "final_exit": ex[-1], "dips": dips}


def g6_gate(M, k, obj, base, nwin, rep, tag):
    LP = obj["famP"][0][k]
    LS = obj["famS"][0][k - 1]
    require(LP > 0 and LS > 0, "%s: lead signs not positive" % tag)
    require(LP > (k - 1) * LS,
            "%s: LP <= (k-1)*LS (soundness lemma fails)" % tag)
    for N in (1, 2, 55, nwin[1] - 1, nwin[1] + 3):
        lhs = k * (k - 1) ** N * LS
        mid = k * (k - 1) ** (N - 1) * LP
        rhs = k ** N * LP
        require(lhs < mid and mid <= rhs,
                "%s: monotone chain fails at N=%d" % (tag, N))
    top_neg = [N for N in range(nwin[0], nwin[1] + 4)
              if k ** N * LP - k * (k - 1) ** N * LS <= 0]
    require(not top_neg, "%s: top nonpositive at %s" % (tag, top_neg[:3]))
    EVALbig = list(range(base, base + k + 1))
    _, ncP, ncS = nc_forms(M, obj, base)
    bad_big = []
    diffs = []
    for N in range(nwin[0], nwin[1]):
        ev = [k ** N * M.newton_eval(obj["famP"][0], obj["apts"][0], a)
              - k * (k - 1) ** N * M.newton_eval(obj["famS"][0],
                                                obj["spts"][0], a)
              for a in EVALbig]
        nc = M.newton_from_values(ev)
        nb = sum(1 for c in nc if c < 0) + (1 if nc[0] <= 0 else 0)
        if nb:
            bad_big.append((N, nb))
        if nb != nbad_model(k, ncP, ncS, 0, N):
            diffs.append(N)
    require(not bad_big,
            "%s: true %d-pt row-0 verdict differs (nonzero) at %s"
            % (tag, k + 1, bad_big[:3]))
    require(not diffs,
            "%s: %d-pt vs %d-pt row-0 verdict differs at %s"
            % (tag, k + 1, k, diffs[:3]))
    rep[tag + "_row0_truncation_soundness"] = {
        "checks": CHECKS["n"], "deg_p0": k, "deg_s0_lead": k - 1,
        "lp_bits": LP.bit_length(), "ls_bits": LS.bit_length(),
        "integer_certificate": "LP > (k-1)*LS",
        "lemma": ("top%d(N) = k^N*LP - k*(k-1)^N*LS > 0 for ALL N >= 1"
                  % (k + 1)),
        "conclusion": ("the %d-point row-0 evaluation is verdict-equivalent "
                       "to the true %d-point certificate for every N >= 1; "
                       "row 0 truly never fails on N = %d..%d"
                       % (k, k + 1, nwin[0], nwin[1] - 1)),
        "status": "PASS",
    }


def two_reading_gate(k, ncP, ncS, mt, nwin, rep, tag, expect):
    """K8496 two-reading census (VALUE / EXIT-N readings), regime map
    and split<->anomaly bijection at one k."""
    thr = []
    for i in range(k):
        thr.append([Fraction(ncS[i][j], ncP[i][j])
                    for j in range(len(ncP[i])) if ncP[i][j] > 0])
    jmaxs = {}
    for i in range(k):
        jmaxs[i] = max(range(len(thr[i])), key=lambda j: thr[i][j])
    lo = None
    for i in range(k):
        if jmaxs[i] != 0:
            lo = i
            break
    require(lo == expect["lo"],
            "%s D1: lo(k)=%s != %d" % (tag, lo, expect["lo"]))
    for i in range(lo, k - 1):
        require(jmaxs[i] == k - i,
                "%s D1: band row %d jmax %d != k-i" % (tag, i, jmaxs[i]))
    for i in range(k):
        if i < lo or i == k - 1:
            require(jmaxs[i] == 0, "%s D1: row %d jmax != 0" % (tag, i))

    def exitN(t):
        e = nwin[0] - 1
        for N in range(nwin[0], nwin[1]):
            if r_of(k, N) < t:
                e = N
        return e
    fail_rows = sorted(mt[nwin[0]])
    j0_early = []
    for i in fail_rows:
        ex0 = exitN(thr[i][0])
        exmax = max(exitN(t) for t in thr[i])
        if ex0 < exmax:
            j0_early.append(i)
    require(j0_early == expect["j0_early"],
            "%s D2: j0-early rows %s != %s"
            % (tag, j0_early, expect["j0_early"]))
    dec, inc, trans = [], [], []
    for i in fail_rows:
        if i == k - 1:
            continue
        t = thr[i]
        if all(t[j] > t[j + 1] for j in range(len(t) - 1)):
            dec.append(i)
        elif all(t[j] < t[j + 1] for j in range(len(t) - 1)):
            inc.append(i)
        else:
            trans.append(i)
    require(dec == expect["dec"], "%s D3: dec rows %s != %s"
            % (tag, dec, expect["dec"]))
    require(trans == expect["trans"], "%s D3: transition rows %s != %s"
            % (tag, trans, expect["trans"]))
    require(inc == expect["inc"], "%s D3: inc rows %s != %s"
            % (tag, inc, expect["inc"]))
    require(inc[-1] == k - 2, "%s D3: inc band does not end at k-2" % tag)
    require(dec[0] == min(fail_rows),
            "%s D3: dec regime does not start at f(55)" % tag)
    require(thr[k - 1][0] == thr[k - 1][1],
            "%s D3: tie identity t_{k-1,0}==t_{k-1,1} fails" % tag)
    split = []
    for i in fail_rows:
        exs = {exitN(t) for t in thr[i]}
        if len(exs) > 1:
            split.append(i)
    require(split == expect["split"],
            "%s D4: split rows %s != %s" % (tag, split, expect["split"]))
    anom_rows = sorted({int(key.split(",")[1]) for key in expect["anoms"]})
    require(split == anom_rows,
            "%s D4: split rows %s != anomaly rows %s"
            % (tag, split, anom_rows))
    rep[tag + "_two_reading"] = {
        "checks": CHECKS["n"], "lo": lo, "band": [lo, k - 2],
        "jmax_pattern": "k-i on the whole band",
        "j0_early": j0_early, "dec_rows": [dec[0], dec[-1]],
        "transition": trans, "inc_rows": [inc[0], inc[-1]],
        "transition_width": len(trans),
        "tie_identity_row_k_minus_1": True,
        "split_rows": split, "split_is_anomaly_bijection": True,
        "status": "PASS",
    }


def main():
    if len(sys.argv) != 2:
        print("usage: threshold_k38_scan.py <repo_root>")
        return 2
    repo = sys.argv[1]
    rep = {"kit": "caps-m4row-enscan-threshold-k38-20270102",
           "status": None, "checks": 0}
    try:
        M = load_published(repo)
        rep["p0_provenance"] = {"checks": CHECKS["n"],
                                "blob_sha_t35_script": BLOB_SHA_T35,
                                "published_output_all_pass": True,
                                "status": "PASS"}

        # P1: a0 re-derivation
        a038 = a0_of(38, 60, 150)
        a039 = a0_of(39, 60, 155)
        require(a038 == 137, "P1: a0(38) %d != 137" % a038)
        require(a039 == 142, "P1: a0(39) %d != 142" % a039)
        rep["p1_a0"] = {"checks": CHECKS["n"], "a0_38": 137, "a0_39": 142,
                        "status": "PASS"}

        # ================= k = 38 =================
        obj38 = build_family(M, 38)
        construction_gate(M, 38, 137, obj38, rep, "a1")
        BASE38 = 135
        NWIN38 = (55, 100)
        require(BASE38 == a038 - 2, "A2: base != a0-2")
        mt38 = model_table(38, *nc_forms(M, obj38, BASE38)[1:], NWIN38)
        dt38 = direct_table(M, 38, obj38, BASE38, NWIN38)
        mism = table_mismatches(mt38, dt38)
        require(not mism, "A2: model vs direct mismatches at N=%s" % mism[:5])
        first38 = [N for N in range(55, 100) if not mt38[N]]
        require(first38 == [99], "A2: first pass %s != [99]" % first38[:3])
        require(99 == a038 - 38, "A2: first pass != a0-k")
        nbad38 = sum(len(t) for t in mt38.values())
        require(nbad38 == 688, "A2: bad entries %d != 688" % nbad38)
        rep["a2_scan38"] = {"checks": CHECKS["n"], "mismatches": 0,
                            "window": [55, 99], "bad_entries": 688,
                            "first_pass": 99, "first_pass_is_a0_minus_k": True,
                            "note": ("k=38 en_scan table computed for the "
                                     "first time in any form (two paths)"),
                            "status": "PASS"}

        # A3: ncP laws
        EVAL38, ncP38, ncS38 = ncp_laws_gate(M, 38, obj38, BASE38, rep, "a3")

        # A4: jmax census at the canonical base
        cens38 = jmax_census(38, ncP38, ncS38)
        viol38 = [i for i in range(38) if cens38[i] != 0]
        require(viol38 == list(range(23, 37)),
                "A4: k=38 violations %s != rows 23..36" % viol38)
        for i in viol38:
            require(cens38[i] == 38 - i,
                    "A4: row %d jmax %d != k-i" % (i, cens38[i]))
        for i in range(38):
            if i not in viol38:
                require(cens38[i] == 0, "A4: row %d jmax != 0" % i)
        # the [k-14, k-2] band law breaks at the canonical base
        require(viol38 != list(range(38 - 14, 38 - 1)),
                "A4: band law unexpectedly continues")
        require(38 - 14 == 24 and viol38[0] == 23,
                "A4: band break shape")
        # row 23 near-tie: 0 < gap(t_jmax, t_0) < 1/1000
        ths23 = thresholds_of(38, ncP38, ncS38, 23)
        require(cens38[23] == 15, "A4: row 23 jmax != 15")
        gap23 = (ths23[15] - ths23[0]) / ths23[15]
        require(Fraction(0) < gap23 < Fraction(1, 1000),
                "A4: row 23 near-tie gap out of (0, 1/1000)")
        # crossover row structure: row 22 jmax = 0, top1-top2 gap < 1/1000
        ths22 = thresholds_of(38, ncP38, ncS38, 22)
        require(cens38[22] == 0, "A4: row 22 jmax != 0")
        vals22 = sorted(set(ths22.values()), reverse=True)
        gap22 = (vals22[0] - vals22[1]) / vals22[0]
        require(gap22 < Fraction(1, 1000),
                "A4: row 22 top1-top2 gap >= 1/1000")
        rep["a4_jmax_census38"] = {
            "checks": CHECKS["n"], "violations": viol38,
            "violation_jmax_pattern": "k-i (top of support)",
            "law_holds_rows": [0, 22, 37], "lo": 23, "band": [23, 36],
            "k14_band_law": "BREAKS at the canonical base (band [23,36] != [24,36])",
            "row23_near_tie": {
                "jmax": 15, "gap_exact": str(gap23),
                "gap_float": float(gap23),
                "note": ("marginal break: flips to jmax=0 at bases <= 105 "
                         "(see D2); lo(38)=lo(37)=23, the +1/k lo trend "
                         "stalls")},
            "row22_crossover": {"jmax": 0, "top1_top2_gap_float": float(gap22)},
            "status": "PASS"}

        # A5: anatomy
        an38 = anatomy(mt38, NWIN38, 38)
        exp_ident = [55, 57, 58, 60, 63, 65, 68, 70, 72, 74, 76, 79, 81, 97]
        exp_dev = [61, 66, 84, 88]
        require(an38["identical_stalls"] == exp_ident,
                "A5: identical stalls %s" % an38["identical_stalls"])
        require(an38["deviant_stalls"] == exp_dev,
                "A5: deviant stalls %s" % an38["deviant_stalls"])
        require(an38["f55"] == 12, "A5: f55 != 12")
        require(an38["f55"] != 49 - 38,
                "A5: 49-k law unexpectedly continues")
        require(an38["f55"] == 50 - 38,
                "A5: f55 != 50-k")
        require(an38["rows"] == 26, "A5: band rows != 26")
        require(an38["start_gap"] == 2, "A5: start gap != 2")
        require(an38["final_exit"] == 99, "A5: final exit != 99")
        # first-ever window-start stall
        require(mt38[55] == mt38[56], "A5: N=55 window-start stall missing")
        # degenerate pair (97, 98) {37:3} with exit 99
        require(mt38[97] == {37: 3} and mt38[98] == {37: 3},
                "A5: degenerate pair shape")
        require(mt38[99] == {}, "A5: N=99 not clean")
        require(an38["exits"][37] == 99, "A5: row 37 exit != 99")
        # row 11 fully clean (clean break of 49-k)
        r55 = r_of(38, 55)
        ths11 = thresholds_of(38, ncP38, ncS38, 11)
        require(sum(1 for t in ths11.values() if t > r55) == 0,
                "A5: row 11 thresholds above r(55) != 0")
        for N in range(55, 100):
            require(11 not in mt38[N], "A5: row 11 bad at N=%d" % N)
        # row 12 full staircase (no marginal head recurrence)
        require(mt38[55][12] == 28 and 28 == 40 - 12,
                "A5: row 12 not a full staircase row")
        ths12 = thresholds_of(38, ncP38, ncS38, 12)
        require(sum(1 for t in ths12.values() if t > r55) == 27,
                "A5: row 12 thresholds above r(55) != 27")
        # full staircase 40-i on rows 12..37 (whole failing set)
        for i in range(12, 38):
            require(mt38[55][i] == 40 - i,
                    "A5: staircase broken at row %d" % i)
        # dips: shapes and N = exit-1
        exp_dips = {"62,14": 15, "67,16": 9, "85,26": 5, "89,29": 9}
        require(an38["dips"] == exp_dips, "A5: dips %s" % an38["dips"])
        for key, c in exp_dips.items():
            N, i = key.split(",")
            N, i = int(N), int(i)
            require(an38["exits"][i] == N + 1,
                    "A5: dip (%d,%d) not at exit-1" % (N, i))
            require(c - (40 - i) in (-11, -15, -9, -2),
                    "A5: dip depth unexpected")
        # head row 12 clean of dips (dip rows leave the band head)
        require(12 not in [int(k.split(",")[1]) for k in exp_dips],
                "A5: head row 12 unexpectedly has a dip")
        # no other count anomalies
        base55 = mt38[55]
        for N in range(56, 99):
            for i, c in mt38[N].items():
                if i in base55 and "%d,%d" % (N, i) not in exp_dips:
                    require(c == base55[i],
                            "A5: unexpected count anomaly (%d,%d)" % (N, i))
        rep["a5_anatomy38"] = {
            "checks": CHECKS["n"],
            "identical_stalls": exp_ident, "identical_count": 14,
            "deviant_stalls": exp_dev, "deviant_count": 4,
            "exits": {str(i): an38["exits"][i] for i in sorted(an38["exits"])},
            "gaps": an38["gaps"], "f55": 12,
            "band_start_law": "49-k broken after 3 consecutive k; f55 = 50-k at k=38 (row 11 fully clean: break is robust)",
            "start_gap": 2, "start_gap_series_k35_38": [3, 2, 1, 2],
            "window_start_stall": {"N": 55,
                                   "note": "first ever in the program"},
            "degenerate_pair": {"N": [97, 98], "shape": {37: 3},
                                "type": "identical stall (exit-missing)"},
            "failure_type": "pair (even k; parity alternation 7th consecutive k)",
            "staircase_rows": [12, 37], "staircase_law": "40-i",
            "marginal_head_recurrence": False,
            "row12_thresholds_above_r55": 27,
            "dips": {"62,14": {"count": 15, "depth": -11, "at_exit_minus_1": True},
                     "67,16": {"count": 9, "depth": -15, "at_exit_minus_1": True},
                     "85,26": {"count": 5, "depth": -9, "at_exit_minus_1": True},
                     "89,29": {"count": 9, "depth": -2, "at_exit_minus_1": True}},
            "dip_rows_leave_band_head": True,
            "stall_series_identical_k28_38": [0, 2, 4, 4, 7, 5, 10, 9, 12, 14, 14],
            "stall_series_deviant_k28_38": [1, 0, 0, 1, 0, 3, 0, 3, 2, 1, 4],
            "status": "PASS"}

        # A6: G6 row-0 truncation soundness at k=38
        g6_gate(M, 38, obj38, BASE38, NWIN38, rep, "a6")

        # B1: K8496 two-reading census at k=38
        two_reading_gate(38, ncP38, ncS38, mt38, NWIN38, rep, "b1", {
            "lo": 23,
            "j0_early": [26, 29],
            "dec": list(range(12, 21)),
            "trans": [21, 22, 23, 24],
            "inc": list(range(25, 37)),
            "split": [14, 16, 26, 29],
            "anoms": ["62,14", "67,16", "85,26", "89,29"],
        })

        # ============ D: base-sensitivity study (new) ============
        # D1: k=38 table sweep across 14 bases
        sweep_bases = [60, 70, 80, 90, 100, 110, 120, 130, 135, 137,
                       140, 150, 160, 200]
        exp_verdict = {60: [57, 60, 63, 65, 79], 70: [57, 60, 65],
                       80: [57, 65]}
        exp_counts = {60: [57, 60, 62, 63, 65, 67, 79, 85, 89],
                      70: [57, 60, 62, 65, 67, 85, 89],
                      80: [57, 62, 65, 67, 85, 89],
                      90: [62, 67, 85, 89], 100: [62, 67, 85, 89],
                      110: [62, 67, 85, 89], 120: [62, 67, 85, 89],
                      130: [], 135: [], 137: [62], 140: [62, 67],
                      150: [62, 67, 89], 160: [62, 67, 85, 89],
                      200: [62, 67, 85, 89]}
        exp_dip_counts = {60: (21, 17, 2, 4), 70: (20, 16, 2, 4),
                          80: (19, 15, 3, 5), 90: (18, 14, 3, 6),
                          100: (18, 13, 3, 7), 110: (17, 12, 4, 7),
                          120: (16, 11, 4, 8), 130: (15, 9, 5, 9),
                          135: (15, 9, 5, 9), 137: (14, 9, 5, 9),
                          140: (14, 8, 5, 9), 150: (13, 7, 5, 11),
                          160: (12, 6, 6, 11), 200: (9, 2, 7, 11)}
        ref_exits = an38["exits"]
        d1 = {}
        for base in sweep_bases:
            _, nP, nS = nc_forms(M, obj38, base)
            tb = model_table(38, nP, nS, NWIN38)
            vdiff = [N for N in range(55, 100)
                     if sorted(tb[N]) != sorted(mt38[N])]
            cdiff = [N for N in range(55, 100) if tb[N] != mt38[N]]
            ex = {}
            for i in range(38):
                if tb[55].get(i):
                    for N in range(56, 100):
                        if not tb[N].get(i):
                            ex[i] = N
                            break
            ev = vdiff if base in exp_verdict else []
            require(vdiff == exp_verdict.get(base, []),
                    "D1: base %d verdict diffs %s" % (base, vdiff))
            require(cdiff == exp_counts[base],
                    "D1: base %d count diffs %s" % (base, cdiff))
            require((ex == ref_exits) == (base >= 90),
                    "D1: base %d exit-table equality" % base)
            dc = (tb[62].get(14), tb[67].get(16), tb[85].get(26),
                  tb[89].get(29))
            require(dc == exp_dip_counts[base],
                    "D1: base %d dip counts %s" % (base, dc))
            d1[base] = {"verdict_diffs": vdiff, "count_diffs": cdiff,
                        "exits_equal_canonical": ex == ref_exits,
                        "dip_counts": {"62,14": dc[0], "67,16": dc[1],
                                       "85,26": dc[2], "89,29": dc[3]}}
        rep["d1_base_sweep_k38"] = {
            "checks": CHECKS["n"], "bases": sweep_bases,
            "verdict_exit_plateau": "bases 90..200: identical failing-row sets and exit tables",
            "off_plateau": ("bases 60/70/80 shift early-N verdicts "
                            "(windows reaching below the stable region)"),
            "count_diffs_confined_to_dip_points": True,
            "dip_count_drift": "monotone in base on the plateau (finite observation)",
            "per_base": d1, "status": "PASS"}

        # D2: lo-row base sweep at k=35..38
        A0map = {35: 123, 36: 128, 37: 132, 38: 137}
        exp_lo = {
            35: {80: 22, 90: 22, 100: 22, 105: 22, 110: 22, 115: 22,
                 120: 22, 121: 21, 123: 21, 128: 21, 150: 21, 200: 21},
            36: {80: 23, 90: 23, 100: 22, 105: 22, 110: 22, 115: 22,
                 120: 22, 126: 22, 128: 22, 133: 22, 150: 22, 200: 21},
            37: {80: 24, 90: 23, 100: 23, 105: 23, 110: 23, 115: 23,
                 120: 23, 130: 23, 132: 23, 137: 22, 150: 22, 200: 22},
            38: {80: 24, 90: 24, 100: 24, 105: 24, 110: 23, 115: 23,
                 120: 23, 135: 23, 137: 23, 142: 23, 150: 23, 200: 23},
        }
        canon_viol = {35: list(range(21, 34)), 36: list(range(22, 35)),
                      37: list(range(23, 36)), 38: list(range(23, 37))}
        d2 = {}
        d3 = {}
        for k in (35, 36, 37, 38):
            obj = obj38 if k == 38 else build_family(M, k)
            base_canon = A0map[k] - 2
            got_lo = {}
            for base in sorted(exp_lo[k]):
                _, nP, nS = nc_forms(M, obj, base)
                c = jmax_census(k, nP, nS)
                v = [i for i in range(k) if c[i] != 0]
                lo = v[0] if v else None
                require(lo == exp_lo[k][base],
                        "D2: k=%d base %d lo %s != %d"
                        % (k, base, lo, exp_lo[k][base]))
                for i in v:
                    require(c[i] == k - i,
                            "D2: k=%d base %d row %d jmax != k-i"
                            % (k, base, i))
                got_lo[base] = lo
                if base == base_canon:
                    require(v == canon_viol[k],
                            "D2: k=%d canonical census %s" % (k, v))
            d2[k] = got_lo
            # D3: lo-row near-tie gap at the canonical base
            _, nP, nS = nc_forms(M, obj, base_canon)
            lo = exp_lo[k][base_canon]
            ths = thresholds_of(k, nP, nS, lo)
            jm = max(ths, key=lambda j: ths[j])
            require(jm == k - lo, "D3: k=%d lo-row jmax" % k)
            gap = (ths[jm] - ths[0]) / ths[jm]
            require(Fraction(0) < gap < Fraction(1, 1000),
                    "D3: k=%d lo-row gap out of (0,1/1000)" % k)
            ths_u = thresholds_of(k, nP, nS, lo - 1)
            jmu = max(ths_u, key=lambda j: ths_u[j])
            require(jmu == 0, "D3: k=%d row lo-1 jmax != 0" % k)
            vals_u = sorted(set(ths_u.values()), reverse=True)
            gap_u = (vals_u[0] - vals_u[1]) / vals_u[0]
            require(gap_u < Fraction(1, 1000),
                    "D3: k=%d row lo-1 top1-top2 gap >= 1/1000" % k)
            d3[k] = {"lo_row": lo, "jmax": jm,
                      "gap_exact": str(gap), "gap_float": float(gap),
                      "row_lo_minus_1_top1_top2_gap_float": float(gap_u)}
        rep["d2_lo_base_sweep"] = {
            "checks": CHECKS["n"], "per_k": d2,
            "canonical_censuses": {"35": [21, 33], "36": [22, 34],
                                   "37": [23, 35], "38": [23, 36]},
            "finding": ("the lo-row is a base-drifting near-tie at every "
                        "k=35..38 (lo flips by 1 across the swept bases); "
                        "the published lo(k) series is canonical-base-"
                        "relative; the k-14 band law at k=38 continues at "
                        "bases <= 105 and breaks at the canonical base"),
            "refines": ("K8497 A5 k=36 base-robustness (which held at "
                        "bases 100/126/128) - not contradicted: the k=36 "
                        "flip sits at bases 80/90 and 200"),
            "status": "PASS"}
        rep["d3_lo_near_tie"] = {
            "checks": CHECKS["n"], "per_k": d3,
            "mechanism": ("lo(k) is the t_0-vs-top-of-support crossover "
                          "row; the crossover margin is < 1e-3 at "
                          "k=35..38 (canonical bases)"),
            "status": "PASS"}

        # D4: tie identity across all sweep bases at k=38
        for base in sweep_bases:
            _, nP, nS = nc_forms(M, obj38, base)
            ths = thresholds_of(38, nP, nS, 37)
            require(ths[0] == ths[1],
                    "D4: tie identity fails at base %d" % base)
        rep["d4_tie_base_invariance"] = {
            "checks": CHECKS["n"], "bases": sweep_bases,
            "tie_identity_holds_at_all_bases": True, "status": "PASS"}

        # G8: tamper battery
        detected = []

        def trial(name, fn):
            try:
                fn()
            except AssertionError:
                detected.append(name)
                CHECKS["n"] += 1
                return
            raise AssertionError("G8: tamper NOT detected: %s" % name)

        trial("t1: a0(38) 137 -> 136",
              lambda: require(a038 == 136, "x"))
        trial("t2: first pass 99 -> 98",
              lambda: require(first38 == [98], "x"))
        trial("t3: bad entries 688 -> 687",
              lambda: require(nbad38 == 687, "x"))
        trial("t4: census band 23..36 -> 24..36 (k-14 continues claim)",
              lambda: require(viol38 == list(range(24, 37)), "x"))
        trial("t5: f55 12 -> 11 (49-k continues claim)",
              lambda: require(an38["f55"] == 11, "x"))
        trial("t6: identical stalls append 99",
              lambda: require(an38["identical_stalls"] == exp_ident + [99], "x"))
        trial("t7: dip (62,14) 15 -> 16",
              lambda: require(mt38[62][14] == 16, "x"))
        trial("t8: claim (89,31) is a count anomaly (split rows append 31)",
              lambda: require(mt38[89][31] != base55[31], "x"))
        trial("t9: lo(38) base-100 flip erased (claim lo=23 at base 100)",
              lambda: require(exp_lo[38][100] == 23, "x"))
        LP38 = obj38["famP"][0][38]
        LS38 = obj38["famS"][0][37]
        trial("t10: k=38 G6 certificate reversed (LP/LS < 37)",
              lambda: require(Fraction(LP38, LS38) < 37, "x"))
        rep["g8_tamper"] = {"checks": CHECKS["n"], "detected": len(detected),
                            "cases": detected, "status": "PASS"}

    except AssertionError as e:
        rep["status"] = "FAIL"
        rep["error"] = str(e)
        rep["checks"] = CHECKS["n"]
        print(json.dumps(rep, indent=1, sort_keys=True))
        print("STATUS: FAIL (%d checks)" % CHECKS["n"], file=sys.stderr)
        return 1
    rep["status"] = "PASS"
    rep["checks"] = CHECKS["n"]
    rep["model_table_38"] = {str(N): {str(i): c for i, c in t.items()}
                             for N, t in sorted(mt38.items())}
    rep["jmax_census_38"] = cens38
    print(json.dumps(rep, indent=1, sort_keys=True))
    print("STATUS: PASS (%d checks)" % CHECKS["n"], file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
