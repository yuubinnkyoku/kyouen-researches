#!/usr/bin/env python3
"""caps-m4row-enscan-threshold-k39 (2027-01-02, 0500z fast lane)

Pre-publication extension of the K8490/K8491/K8492/K8495/K8497/K8498
single-scalar threshold program to k = 39, BEFORE any T39-EXACT kit
exists (T36/T37/T38 kits all unpublished at this point; the k = 39
en_scan table has never been published in any form).  The kit computes
the k = 39 table by TWO INDEPENDENT PATHS, machine-proves the row-0
truncation soundness lemma (G6 pattern, 5th consecutive k) for the
future T39 kit in advance, extends the two-reading census and the
base-sensitivity study (established by the k=38 kit, K8498) to k=39.

Headline findings (all exact-arithmetic machine checks below):

  * a0(39) = 142, a0(40) = 146 (THRESH-FLIP re-derivation).
  * First pass N = 103 = a0(39) - 39 (two paths, 0 mismatches,
    792 bad entries, N = 55..103).
  * f(55) = 12 for the THIRD consecutive k: the band-start shift
    constant increments again (49-k at k=37, 50-k at 38, 51-k at 39)
    while f(55) itself is stuck at row 12.  Row 11 is clean at the
    canonical base (zero thresholds above r(55)) -- but, unlike at
    k=38, the break is BASE-RELATIVE: at bases <= 100 row 11 FAILS
    at N=55 with small counts (15/12/9/7/4), i.e. f(55) = 11 = 50-k
    there.
  * The head row shows a NEW marginal mode: LATE COLLAPSE.  Row 12
    enters as a full staircase row (29 = 41-12), holds 29 through
    N=56/57, then collapses to count 4 at N=58 (exit 59): dip depth
    -25, a NEW PROGRAM RECORD (previous -24 at k=37 row 12, and
    -24 was the entry-marginal mode).  Two distinct marginal-head
    modes are now catalogued: entry-marginal (k=37) and
    exit-collapse (k=39), both at odd k, both at row 12.
  * Census: violations rows 24..37, jmax = k-i, lo(39) = 24 -- the
    +1/k lo trend resumes and the [k-14, k-2] band law breaks at
    the canonical base for the SECOND consecutive k (again
    marginally: row 24 near-tie gap ~ 4.3e-4).
  * Base sensitivity (K8498 study extended): the k=39 verdict/exit
    plateau is NARROWER than k=38's (bases 110..150 vs 90..200);
    low bases grow row 11 at N=55 (f55 becomes 11); high bases
    (160/200) LOSE the two head dips (verdict shifts at N=58/61);
    the lo-row sweep at k=35..39 shows flips at every k (k=39:
    25->24 at base 100, 24->23 at base 150); the tie identity is
    base-invariant (15/15 bases).
  * Anatomy: identical stalls 18 (NEW PROGRAM RECORD; series
    0,2,4,4,7,5,10,9,12,14,14,18), including the first run of TWO
    CONSECUTIVE window-start stalls (N=55 and N=56); deviant 3;
    start gap 4 (series 3,2,1,2,4); solo type at odd k
    (N=102 {38:3}, parity alternation 8th consecutive k); dips
    (58,12):-25 (record), (61,13):-23, (71,17):-3 all at
    N = exit-1.
  * Two-reading census: j0-early is EMPTY at k=39 (all 3 split
    rows are dip-type; j0-early subtype 0/3); transition band
    [22,23,24] width 3; split <-> anomaly bijection 3/3; tie
    identity t_{38,0} == t_{38,1} (12/12).
  * G6 row-0 truncation soundness for the FUTURE T39 kit:
    LP > 38*LS (361/354 bits) => top40(N) > 0 for ALL N >= 1; the
    39-point row-0 scan is verdict-equivalent to the true 40-point
    certificate for every N >= 1 (the T39 kit can consume this).

Everything below is exact rational arithmetic (Fraction) or exact
integer arithmetic; every gate is fail-closed (exit 1 on the first
failed check).  No literal object tables: every object (R_39, R_38',
families, Newton forms) is recomputed at run time from the PUBLISHED
T35-EXACT kit engine, pinned by git blob SHA.

Gates
  P0  provenance: published T35 kit script pinned by blob SHA;
      published t35 output ALL PASS.
  P1  a0 re-derivation: a0(39) = 142, a0(40) = 146.
  A1  k=39 construction: integrality, bivariate identity
      38^38 G_39 = 39^(a-39) R_39 - 39*38^(a-39) R_38' on
      a in {142,143,150} x s in 0..38, deg_a validation.
  A2  k=39 scan: model vs direct, ZERO mismatches, N = 55..103,
      792 bad entries, first pass 103 = a0(39) - 39.
  A3  k=39 ncP laws (39 rows, true 40-point row-0 form).
  A4  k=39 jmax census at the canonical base: violations rows
      24..37, jmax = k-i, lo = 24; the [k-14,k-2] band law breaks
      at the canonical base (2nd consecutive k); row 24 near-tie
      (0 < gap < 1/1000); row 23 crossover (jmax = 0, top1-top2
      gap < 1/1000).
  A5  k=39 anatomy: identical stalls 18 (record; incl. the two
      consecutive window-start stalls N=55/56), deviant 3, f(55)=12
      (3rd consecutive k; row 11 clean at canonical), start gap 4,
      solo N=102 {38:3}, staircase 41-i rows 12..38, head-row late
      collapse (29 -> 4 at exit-1, depth -25 RECORD), dips all at
      exit-1, no other anomalies.
  A6  k=39 row-0 truncation soundness: LP > 38*LS => top40(N) > 0
      for ALL N >= 1; finite scans; 39-pt vs 40-pt equivalence.
  B1  two-reading census: lo = 24, j0-early [] (empty; subtype 0/3),
      dec 12..21, trans [22,23,24] (width 3), inc 25..37, tie
      identity 12/12, split {12,13,17} iff anomaly, bijection 3/3.
  D1  k=39 base sweep (15 bases, pinned): verdict/exit plateau at
      bases 110..150; low bases grow row 11 at N=55 (pinned counts
      15/12/9/7/4 at bases 60/70/80/90/100); high bases 160/200
      lose the head dips; count diffs confined to the dip points on
      the plateau; dip-count drift table (pinned).
  D2  lo-row base sweep at k=35..39 (12 bases each, pinned flip
      points); canonical censuses re-derived and pinned to the
      published values (k=35 [21,33], k=36 [22,34], k=37 [23,35],
      k=38 [23,36], k=39 [24,37]).
  D3  lo-row near-tie gaps at canonical bases, k=35..39: all
      0 < gap(t_jmax, t_0) < 1/1000 (exact Fractions recorded).
  D4  tie identity t_{38,0} == t_{38,1} across all 15 sweep bases.
  G8  tamper battery: 10 mutations must each be detected.

Usage (from anywhere, <repo_root> = a checkout of kyouen-researches):

    python3 threshold_k39_scan.py <repo_root>

Provenance: the published t35 kit script is imported from the repo and
pinned by git blob SHA; its published output json must be ALL PASS.
The k=39 construction follows the K8497/K8498 convention with
a0(39) = 142 (exact-confirmed by THRESH-FLIP): apts 51..90, spts
51..89, scan base 140 = a0(39)-2, window N = 55..103.  All shape
parameters are require()-checked, never silently assumed.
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
        print("usage: threshold_k39_scan.py <repo_root>")
        return 2
    repo = sys.argv[1]
    rep = {"kit": "caps-m4row-enscan-threshold-k39-20270102",
           "status": None, "checks": 0}
    try:
        M = load_published(repo)
        rep["p0_provenance"] = {"checks": CHECKS["n"],
                                "blob_sha_t35_script": BLOB_SHA_T35,
                                "published_output_all_pass": True,
                                "status": "PASS"}

        # P1: a0 re-derivation
        a039 = a0_of(39, 60, 155)
        a040 = a0_of(40, 60, 160)
        require(a039 == 142, "P1: a0(39) %d != 142" % a039)
        require(a040 == 146, "P1: a0(40) %d != 146" % a040)
        rep["p1_a0"] = {"checks": CHECKS["n"], "a0_39": 142, "a0_40": 146,
                        "status": "PASS"}

        # ================= k = 39 =================
        obj39 = build_family(M, 39)
        construction_gate(M, 39, 142, obj39, rep, "a1")
        BASE39 = 140
        NWIN39 = (55, 104)
        require(BASE39 == a039 - 2, "A2: base != a0-2")
        mt39 = model_table(39, *nc_forms(M, obj39, BASE39)[1:], NWIN39)
        dt39 = direct_table(M, 39, obj39, BASE39, NWIN39)
        mism = table_mismatches(mt39, dt39)
        require(not mism, "A2: model vs direct mismatches at N=%s" % mism[:5])
        first39 = [N for N in range(55, 104) if not mt39[N]]
        require(first39 == [103], "A2: first pass %s != [103]" % first39[:3])
        require(103 == a039 - 39, "A2: first pass != a0-k")
        nbad39 = sum(len(t) for t in mt39.values())
        require(nbad39 == 792, "A2: bad entries %d != 792" % nbad39)
        rep["a2_scan39"] = {"checks": CHECKS["n"], "mismatches": 0,
                            "window": [55, 103], "bad_entries": 792,
                            "first_pass": 103, "first_pass_is_a0_minus_k": True,
                            "note": ("k=39 en_scan table computed for the "
                                     "first time in any form (two paths)"),
                            "status": "PASS"}

        # A3: ncP laws
        EVAL39, ncP39, ncS39 = ncp_laws_gate(M, 39, obj39, BASE39, rep, "a3")

        # A4: jmax census at the canonical base
        cens39 = jmax_census(39, ncP39, ncS39)
        viol39 = [i for i in range(39) if cens39[i] != 0]
        require(viol39 == list(range(24, 38)),
                "A4: k=39 violations %s != rows 24..37" % viol39)
        for i in viol39:
            require(cens39[i] == 39 - i,
                    "A4: row %d jmax %d != k-i" % (i, cens39[i]))
        for i in range(39):
            if i not in viol39:
                require(cens39[i] == 0, "A4: row %d jmax != 0" % i)
        # the [k-14, k-2] band law breaks at the canonical base (2nd k)
        require(viol39 != list(range(39 - 14, 39 - 1)),
                "A4: band law unexpectedly continues")
        require(39 - 14 == 25 and viol39[0] == 24,
                "A4: band break shape")
        # row 24 near-tie
        ths24 = thresholds_of(39, ncP39, ncS39, 24)
        require(cens39[24] == 15, "A4: row 24 jmax != 15")
        gap24 = (ths24[15] - ths24[0]) / ths24[15]
        require(Fraction(0) < gap24 < Fraction(1, 1000),
                "A4: row 24 near-tie gap out of (0, 1/1000)")
        # crossover row 23: jmax = 0, top1-top2 gap < 1/1000
        ths23 = thresholds_of(39, ncP39, ncS39, 23)
        require(cens39[23] == 0, "A4: row 23 jmax != 0")
        vals23 = sorted(set(ths23.values()), reverse=True)
        gap23 = (vals23[0] - vals23[1]) / vals23[0]
        require(gap23 < Fraction(1, 1000),
                "A4: row 23 top1-top2 gap >= 1/1000")
        rep["a4_jmax_census39"] = {
            "checks": CHECKS["n"], "violations": viol39,
            "violation_jmax_pattern": "k-i (top of support)",
            "law_holds_rows": [0, 23, 38], "lo": 24, "band": [24, 37],
            "k14_band_law": "BREAKS at the canonical base, 2nd consecutive k (band [24,37] != [25,37])",
            "row24_near_tie": {
                "jmax": 15, "gap_exact": str(gap24),
                "gap_float": float(gap24),
                "note": ("marginal break as at k=38; lo(39)=24 resumes the "
                         "+1/k trend after the k=38 stall")},
            "row23_crossover": {"jmax": 0, "top1_top2_gap_float": float(gap23)},
            "status": "PASS"}

        # A5: anatomy
        an39 = anatomy(mt39, NWIN39, 39)
        exp_ident = [55, 56, 59, 62, 64, 65, 67, 69, 72, 74, 76, 78, 81,
                     83, 86, 89, 94, 101]
        exp_dev = [57, 60, 70]
        require(an39["identical_stalls"] == exp_ident,
                "A5: identical stalls %s" % an39["identical_stalls"])
        require(an39["deviant_stalls"] == exp_dev,
                "A5: deviant stalls %s" % an39["deviant_stalls"])
        require(an39["f55"] == 12, "A5: f55 != 12")
        require(an39["f55"] == 51 - 39,
                "A5: f55 != 51-k (3rd shift-constant increment)")
        require(an39["f55"] != 50 - 39, "A5: 50-k unexpectedly continues")
        require(an39["rows"] == 27, "A5: band rows != 27")
        require(an39["start_gap"] == 4, "A5: start gap != 4")
        require(an39["final_exit"] == 103, "A5: final exit != 103")
        # two consecutive window-start stalls
        require(mt39[55] == mt39[56] and mt39[56] == mt39[57],
                "A5: window-start stall run missing")
        # solo type at odd k
        require(mt39[102] == {38: 3} and mt39[103] == {},
                "A5: solo shape N=102")
        require(an39["exits"][38] == 103, "A5: row 38 exit != 103")
        # row 11 clean at the canonical base
        r55 = r_of(39, 55)
        ths11 = thresholds_of(39, ncP39, ncS39, 11)
        require(sum(1 for t in ths11.values() if t > r55) == 0,
                "A5: row 11 thresholds above r(55) != 0")
        for N in range(55, 104):
            require(11 not in mt39[N], "A5: row 11 bad at N=%d" % N)
        # full staircase 41-i on rows 12..38
        for i in range(12, 39):
            require(mt39[55][i] == 41 - i,
                    "A5: staircase broken at row %d" % i)
        # head-row late collapse: 29 at N=55/56/57, 4 at N=58, exit 59
        require(mt39[55][12] == 29 and 29 == 41 - 12,
                "A5: head row not a full staircase row")
        ths12 = thresholds_of(39, ncP39, ncS39, 12)
        require(sum(1 for t in ths12.values() if t > r55) == 28,
                "A5: head row thresholds above r(55) != 28")
        require(mt39[57][12] == 29 and mt39[58][12] == 4,
                "A5: head-row late collapse shape")
        require(an39["exits"][12] == 59, "A5: head row exit != 59")
        require(mt39[58][12] - 29 == -25,
                "A5: head dip depth != -25 (record)")
        # dips: shapes and N = exit-1
        exp_dips = {"58,12": 4, "61,13": 5, "71,17": 21}
        require(an39["dips"] == exp_dips, "A5: dips %s" % an39["dips"])
        for key, c in exp_dips.items():
            N, i = key.split(",")
            N, i = int(N), int(i)
            require(an39["exits"][i] == N + 1,
                    "A5: dip (%d,%d) not at exit-1" % (N, i))
        require(exp_dips["58,12"] - 29 == -25
                and exp_dips["61,13"] - 28 == -23
                and exp_dips["71,17"] - 24 == -3,
                "A5: dip depths unexpected")
        # no other count anomalies
        base55 = mt39[55]
        for N in range(56, 103):
            for i, c in mt39[N].items():
                if i in base55 and "%d,%d" % (N, i) not in exp_dips:
                    require(c == base55[i],
                            "A5: unexpected count anomaly (%d,%d)" % (N, i))
        rep["a5_anatomy39"] = {
            "checks": CHECKS["n"],
            "identical_stalls": exp_ident, "identical_count": 18,
            "deviant_stalls": exp_dev, "deviant_count": 3,
            "exits": {str(i): an39["exits"][i] for i in sorted(an39["exits"])},
            "gaps": an39["gaps"], "f55": 12,
            "band_start_law": ("f(55)=12 for the 3rd consecutive k; the shift "
                               "constant increments again (49-k@37, 50-k@38, "
                               "51-k@39); row 11 clean at the canonical base "
                               "(base-relative: fails at bases <= 100, see D1)"),
            "start_gap": 4, "start_gap_series_k35_39": [3, 2, 1, 2, 4],
            "window_start_stalls": {"N": [55, 56],
                                    "note": "first run of two consecutive window-start stalls"},
            "solo_type": {"N": 102, "shape": {38: 3},
                          "parity": "odd k; parity alternation 8th consecutive k"},
            "staircase_rows": [12, 38], "staircase_law": "41-i",
            "head_row_late_collapse": {
                "row": 12, "count_55_to_57": 29, "count_58": 4,
                "exit": 59, "depth": -25,
                "note": ("NEW PROGRAM RECORD dip depth (previous -24 at "
                         "k=37 row 12); second marginal-head mode: "
                         "entry-marginal (k=37) vs exit-collapse (k=39), "
                         "both odd k, both row 12")},
            "dips": {"58,12": {"count": 4, "depth": -25, "at_exit_minus_1": True},
                     "61,13": {"count": 5, "depth": -23, "at_exit_minus_1": True},
                     "71,17": {"count": 21, "depth": -3, "at_exit_minus_1": True}},
            "stall_series_identical_k28_39": [0, 2, 4, 4, 7, 5, 10, 9, 12, 14, 14, 18],
            "stall_series_deviant_k28_39": [1, 0, 0, 1, 0, 3, 0, 3, 2, 1, 4, 3],
            "status": "PASS"}

        # A6: G6 row-0 truncation soundness at k=39
        g6_gate(M, 39, obj39, BASE39, NWIN39, rep, "a6")

        # B1: two-reading census at k=39
        two_reading_gate(39, ncP39, ncS39, mt39, NWIN39, rep, "b1", {
            "lo": 24,
            "j0_early": [],
            "dec": list(range(12, 22)),
            "trans": [22, 23, 24],
            "inc": list(range(25, 38)),
            "split": [12, 13, 17],
            "anoms": ["58,12", "61,13", "71,17"],
        })

        # ============ D: base-sensitivity study (K8498 extended) ============
        # D1: k=39 table sweep across 15 bases (vs canonical 140)
        sweep_bases = [60, 70, 80, 90, 100, 110, 120, 130, 135, 140,
                       142, 145, 150, 160, 200]
        exp_verdict = {60: [55, 56, 59, 62, 64, 67, 69, 81],
                       70: [55, 64, 69, 81],
                       80: [55, 64, 69], 90: [55, 64, 69],
                       100: [55, 64, 69],
                       160: [58, 61], 200: [58, 61]}
        exp_counts = {60: [55, 56, 58, 59, 61, 62, 64, 67, 69, 71, 81, 95],
                      70: [55, 58, 61, 64, 69, 71, 81],
                      80: [55, 58, 61, 64, 69, 71],
                      90: [55, 58, 61, 64, 69, 71],
                      100: [55, 58, 61, 64, 69, 71],
                      110: [58, 61, 71], 120: [58, 61, 71],
                      130: [58, 61, 71], 135: [58], 140: [],
                      142: [61], 145: [58, 61], 150: [58, 61],
                      160: [58, 61], 200: [58, 61, 71]}
        exp_dip_counts = {60: (19, 18, 23), 70: (17, 17, 22),
                          80: (15, 15, 22), 90: (13, 13, 22),
                          100: (11, 11, 22), 110: (9, 10, 22),
                          120: (8, 8, 22), 130: (6, 6, 22),
                          135: (5, 5, 21), 140: (4, 5, 21),
                          142: (4, 4, 21), 145: (3, 4, 21),
                          150: (2, 3, 21), 160: (None, None, 21),
                          200: (None, None, 20)}
        exp_row11 = {60: (15, [55, 56]), 70: (12, [55]), 80: (9, [55]),
                     90: (7, [55]), 100: (4, [55])}
        ref_exits = an39["exits"]
        d1 = {}
        for base in sweep_bases:
            _, nP, nS = nc_forms(M, obj39, base)
            tb = model_table(39, nP, nS, (55, 105))
            vdiff = [N for N in range(55, 105)
                     if sorted(tb[N]) != sorted(mt39.get(N, mt39[103]))]
            # note: mt39 window is 55..103; extend comparison over 55..104
            vdiff = [N for N in range(55, 104)
                     if sorted(tb[N]) != sorted(mt39[N])]
            cdiff = [N for N in range(55, 104) if tb[N] != mt39[N]]
            ex = {}
            for i in range(39):
                if tb[55].get(i):
                    for N in range(56, 105):
                        if not tb[N].get(i):
                            ex[i] = N
                            break
            require(vdiff == exp_verdict.get(base, []),
                    "D1: base %d verdict diffs %s" % (base, vdiff))
            require(cdiff == exp_counts[base],
                    "D1: base %d count diffs %s" % (base, cdiff))
            require((ex == ref_exits) == (110 <= base <= 150),
                    "D1: base %d exit-table equality" % base)
            dc = (tb[58].get(12), tb[61].get(13), tb[71].get(17))
            require(dc == exp_dip_counts[base],
                    "D1: base %d dip counts %s" % (base, dc))
            r11 = [N for N in range(55, 105) if 11 in tb[N]]
            if base in exp_row11:
                require(tb[55].get(11) == exp_row11[base][0]
                        and r11 == exp_row11[base][1],
                        "D1: base %d row-11 shape" % base)
            else:
                require(not r11, "D1: base %d row 11 unexpectedly fails" % base)
            d1[base] = {"verdict_diffs": vdiff, "count_diffs": cdiff,
                        "exits_equal_canonical": ex == ref_exits,
                        "dip_counts": {"58,12": dc[0], "61,13": dc[1],
                                       "71,17": dc[2]},
                        "row11_Ns": r11}
        rep["d1_base_sweep_k39"] = {
            "checks": CHECKS["n"], "bases": sweep_bases,
            "verdict_exit_plateau": "bases 110..150 (NARROWER than k=38's 90..200)",
            "low_bases": ("bases <= 100 grow row 11 at N=55 (f55 becomes 11 "
                          "= 50-k there; pinned counts 15/12/9/7/4): the "
                          "k=39 f(55) break is base-relative, unlike k=38"),
            "high_bases": ("bases 160/200 lose the two head dips (verdict "
                           "shifts at N=58/61; rows 12/13 exit earlier)"),
            "count_diffs_confined_to_dip_points_on_plateau": True,
            "dip_count_drift": "monotone in base on the plateau (finite observation)",
            "per_base": d1, "status": "PASS"}

        # D2: lo-row base sweep at k=35..39
        A0map = {35: 123, 36: 128, 37: 132, 38: 137, 39: 142}
        exp_lo = {
            35: {80: 22, 90: 22, 100: 22, 105: 22, 110: 22, 115: 22,
                 120: 22, 121: 21, 123: 21, 128: 21, 150: 21, 200: 21},
            36: {80: 23, 90: 23, 100: 22, 105: 22, 110: 22, 115: 22,
                 120: 22, 126: 22, 128: 22, 133: 22, 150: 22, 200: 21},
            37: {80: 24, 90: 23, 100: 23, 105: 23, 110: 23, 115: 23,
                 120: 23, 130: 23, 132: 23, 137: 22, 150: 22, 200: 22},
            38: {80: 24, 90: 24, 100: 24, 105: 24, 110: 23, 115: 23,
                 120: 23, 135: 23, 137: 23, 142: 23, 150: 23, 200: 23},
            39: {80: 25, 90: 25, 100: 24, 105: 24, 110: 24, 115: 24,
                 120: 24, 140: 24, 142: 24, 147: 24, 150: 23, 200: 23},
        }
        canon_viol = {35: list(range(21, 34)), 36: list(range(22, 35)),
                      37: list(range(23, 36)), 38: list(range(23, 37)),
                      39: list(range(24, 38))}
        d2 = {}
        d3 = {}
        for k in (35, 36, 37, 38, 39):
            obj = obj39 if k == 39 else build_family(M, k)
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
                                   "37": [23, 35], "38": [23, 36],
                                   "39": [24, 37]},
            "finding": ("the lo-row base-drifting near-tie extends to k=39 "
                        "(flips 25->24 at base 100 and 24->23 at base 150); "
                        "the k-14 band law at k=39 breaks at the canonical "
                        "base and continues at bases <= 90"),
            "status": "PASS"}
        rep["d3_lo_near_tie"] = {
            "checks": CHECKS["n"], "per_k": d3,
            "mechanism": ("lo(k) is the t_0-vs-top-of-support crossover "
                          "row; the crossover margin is < 1e-3 at "
                          "k=35..39 (canonical bases)"),
            "status": "PASS"}

        # D4: tie identity across all sweep bases at k=39
        for base in sweep_bases:
            _, nP, nS = nc_forms(M, obj39, base)
            ths = thresholds_of(39, nP, nS, 38)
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

        trial("t1: a0(39) 142 -> 141",
              lambda: require(a039 == 141, "x"))
        trial("t2: first pass 103 -> 102",
              lambda: require(first39 == [102], "x"))
        trial("t3: bad entries 792 -> 791",
              lambda: require(nbad39 == 791, "x"))
        trial("t4: census band 24..37 -> 25..37 (k-14 continues claim)",
              lambda: require(viol39 == list(range(25, 38)), "x"))
        trial("t5: f55 12 -> 11 (50-k continues claim)",
              lambda: require(an39["f55"] == 11, "x"))
        trial("t6: identical stalls append 102",
              lambda: require(an39["identical_stalls"] == exp_ident + [102], "x"))
        trial("t7: head dip (58,12) 4 -> 5",
              lambda: require(mt39[58][12] == 5, "x"))
        trial("t8: head late collapse erased (claim count 29 at N=58)",
              lambda: require(mt39[58][12] == 29, "x"))
        trial("t9: lo(39) base-80 flip erased (claim lo=24 at base 80)",
              lambda: require(exp_lo[39][80] == 24, "x"))
        LP39 = obj39["famP"][0][39]
        LS39 = obj39["famS"][0][38]
        trial("t10: k=39 G6 certificate reversed (LP/LS < 38)",
              lambda: require(Fraction(LP39, LS39) < 38, "x"))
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
    rep["model_table_39"] = {str(N): {str(i): c for i, c in t.items()}
                             for N, t in sorted(mt39.items())}
    rep["jmax_census_39"] = cens39
    print(json.dumps(rep, indent=1, sort_keys=True))
    print("STATUS: PASS (%d checks)" % CHECKS["n"], file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
