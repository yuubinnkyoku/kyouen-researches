#!/usr/bin/env python3
"""caps m4 k=58..60 en-scan prelim + a0 series extension to k=170
(2027-01-02, 0900z fast lane).

First full en-scan table computation at k = 58, 59, 60.  NO published
exit predictions exist for these k yet (the row k-1..k-4 closed-form
theorems K8500/K8501/K8503/K8505/K8506/K8507/K8508 are universal, but
their k=58..60 exit values have never been written down): this kit
MEASURES them.  Gates are fail-closed on engine-internal invariants
(model vs direct table agreement, construction gate, persistence
window) and on the published a0 characterization literals (K8511
a0series, commit 19d9664a: a0(58)=234, a0(59)=239, a0(60)=244 -
characterization values, NOT yet table-confirmed; the first-pass gate
below is the test).  Every structural quantity (exits, fail ranges,
band laws, dips, stalls) is recorded as a MEASUREMENT with
law-comparison flags, not required - a law break would be a discovery,
not a failure.

Secondary: a0series mode extends the exact a0(k) series k=49..170 by
the THRESH-FLIP characterization (pure integer arithmetic) and the
a0-k first-pass-law NEXP predictions (23x consecutive through k=57,
UNPROVEN - predictions, not table computations).  New in this run:
the increment-6 events (first at k=64) come at k=64,69,73,77,80,82,...
with SHRINKING gaps and the first increment-7 appears at k=166.

Helper layer (lines up to predicted_segments) is copied VERBATIM from
the published k46-48 kit script (commit 891f124a).  Everything is
exact rational/integer arithmetic against the PUBLISHED T35-EXACT kit
engine, pinned by git blob SHA.  Modes:

    python3 k58_60_prelim.py <repo_root> prelim58|prelim59|prelim60
    python3 k58_60_prelim.py <repo_root> a0series
    python3 k58_60_prelim.py <repo_root> n4star <15 report paths k=46..60>
"""
import hashlib
import importlib
import json
import sys
from fractions import Fraction
from pathlib import Path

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
    """(P_fn, Sp_fn) building integer s-coefficient lists of
    R_k(a,s) and R_{k-1}'(a,s), K8497 convention (mult power = k-1)."""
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
        "status": "PASS",
    }


# ------------------------------------------------------------ predictions
PRED = {
    46: {"a0": 175, "nexp": 129, "n2": 127, "n3": 126, "n4": 125},
    47: {"a0": 180, "nexp": 133, "n2": 131, "n3": 130, "n4": 129},
    48: {"a0": 184, "nexp": 136, "n2": 135, "n3": 134, "n4": 133},
}


def predicted_segments(k, p):
    """Full predicted failing sets on [N4, NEXP] from the three
    prediction logs (rows k-1..k-4 exits + segment shapes)."""
    segs = {}
    segs[p["n4"] - 1] = {k - 1: 3, k - 2: 4, k - 3: 5, k - 4: 6}
    segs[p["n4"]] = {k - 1: 3, k - 2: 4, k - 3: 5}
    segs[p["n3"]] = {k - 1: 3, k - 2: 4}
    for N in range(p["n2"], p["nexp"]):
        segs[N] = {k - 1: 3}
    segs[p["nexp"]] = {}
    return segs


# ------------------------------------------------------------------- modes

# ================================================================ prelim kit
# 2027-01-02 0745z fast lane, second deliverable.  First full en-scan
# table computation at k = 49, 50, 51 - NO published exit predictions
# exist yet for these k (the row k-1..k-4 closed-form theorems are
# universal, but their k=49..51 exit values have never been written
# down; this kit MEASURES them).  Gates are fail-closed on
# engine-internal invariants and the published a0 prelim literals
# (K8510 log, commit 891f124a: a0(49)=189, a0(50)=194, a0(51)=199);
# every structural quantity is recorded as a measurement with
# law-comparison flags, NOT required.

# published prelim literals: k=49..51 from the K8510 log (891f124a,
# table-confirmed in K8511); k=52..54 from the K8511 a0series run
# (THRESH-FLIP characterization values, not yet table-confirmed - the
# first-pass gate below is the test).
# published a0 literals: k=58..60 from the K8511 a0series run
# (THRESH-FLIP characterization values, not yet table-confirmed - the
# first-pass gate below is the test).
A0_PRELIM = {58: 234, 59: 239, 60: 244}


def mode_prelim(M, k, rep):
    a0k = a0_of(k, 60, A0_PRELIM[k] + 30)
    require(a0k == A0_PRELIM[k],
            "P1: a0(%d) = %d != published prelim literal %d"
            % (k, a0k, A0_PRELIM[k]))
    obj = build_family(M, k)
    construction_gate(M, k, a0k, obj, rep, "c1")
    BASE = a0k - 2
    NEXP = a0k - k
    nwin = (55, NEXP + 7)
    EVAL, ncP, ncS = nc_forms(M, obj, BASE)
    mt = model_table(k, ncP, ncS, nwin)
    dt = direct_table(M, k, obj, BASE, nwin)
    mism = table_mismatches(mt, dt)
    require(not mism, "A2: model vs direct mismatches at N=%s" % mism[:5])
    firsts = [N for N in range(55, NEXP + 1) if not mt[N]]
    require(firsts == [NEXP],
            "A2: first pass %s != [NEXP=%d] (a0-k law break)" % (firsts[:3], NEXP))
    require(all(not mt[N] for N in range(NEXP, NEXP + 7)),
            "A2: table not clean on the persistence window")
    # exact model/direct Newton sign identity, spot-checked
    for (N, i) in ((55, k - 1), (NEXP - 2, k - 2), (NEXP - 1, k - 1)):
        r = r_of(k, N)
        ev = [k ** N * M.newton_eval(obj["famP"][i], obj["apts"][0], a)
              - k * (k - 1) ** N * M.newton_eval(obj["famS"][i],
                                                obj["spts"][0], a)
              for a in range(BASE, BASE + k)]
        nc = M.newton_from_values(ev)
        s = [r * ncP[i][j] - ncS[i][j] for j in range(len(ncP[i]))]
        scale = k * (k - 1) ** N
        require(all(nc[j] == scale * s[j] for j in range(len(s))),
                "A2: model/direct sign identity fails at N=%d i=%d" % (N, i))
    # ---- measurements: per-row fail ranges for rows k-1..k-5 ----
    rows_meas = {}
    for row in (k - 1, k - 2, k - 3, k - 4, k - 5):
        c = (k + 2) - row  # staircase count at N=55
        rng = [N for N in range(55, NEXP + 1) if mt[N].get(row) == c]
        exitN = rng[-1] + 1 if rng else None
        other = sorted({mt[N][row] for N in range(55, NEXP + 1)
                        if row in mt[N]} - {c})
        clean_after = (exitN is not None
                       and all(row not in mt[N] for N in range(exitN, NEXP + 7)))
        rows_meas[row] = {
            "staircase_count": c,
            "fail_range": [rng[0], rng[-1]] if rng else None,
            "exit": exitN,
            "count_constant_on_fail_range": not other,
            "other_counts_seen": other,
            "clean_after_exit": clean_after,
        }
    an = anatomy(mt, (55, NEXP + 1), k)
    exits = an["exits"]
    n4 = exits[k - 4]
    n2 = exits[k - 2]
    # staircase law at N=55
    base55 = mt[55]
    stair_ok = all(base55[i] == (k + 2) - i for i in base55)
    # count anomalies vs the N=55 staircase, and their location law
    anomalies = []
    for N in range(56, NEXP):
        for i, c in mt[N].items():
            if i in base55 and c != base55[i]:
                anomalies.append((N, i, c, base55[i]))
    anom_all_at_exit_minus_1 = all(N == exits[i] - 1
                                   for (N, i, c, b) in anomalies)
    # jmax census + band laws (measurements)
    cens = jmax_census(k, ncP, ncS)
    viol = [i for i in range(k) if cens[i] != 0]
    lo = viol[0] if viol else None
    band_lo, band_hi = k - 14, k - 2
    break_width = (band_lo - lo) if (lo is not None and lo < band_lo) else 0
    ths_lo = thresholds_of(k, ncP, ncS, lo) if lo is not None else {}
    jm_lo = cens[lo] if lo is not None else None
    gap_lo = None
    if lo is not None:
        gap_lo = (ths_lo[jm_lo] - ths_lo[0]) / ths_lo[jm_lo]
    # head row thresholds above r(55)
    r55 = r_of(k, 55)
    f55 = an["f55"]
    ths_head = thresholds_of(k, ncP, ncS, f55)
    head_above = sum(1 for t in ths_head.values() if t > r55)
    # G6 + ncp laws (engine soundness gates)
    g6_gate(M, k, obj, BASE, (55, NEXP + 1), rep, "g6")
    ncp_laws_gate(M, k, obj, BASE, rep, "n1")
    rep["k%d_prelim" % k] = {
        "checks": CHECKS["n"],
        "a0": a0k, "canonical_base": BASE, "nexp": NEXP,
        "first_pass_is_a0_minus_k": True,
        "persistence_window_clean": True,
        "rows_k_minus_1_to_k_minus_5": {str(r): rows_meas[r] for r in rows_meas},
        "watch_flags": {
            "row_k5_exit_is_n4_minus_1": exits[k - 5] == n4 - 1,
            "row_k5_exit": exits[k - 5], "n4": n4,
            "nexp_minus_n2_gap": NEXP - n2,
            "band_break_width": break_width,
            "band_break_width_floor_k_minus_36_over_2": (k - 36) // 2,
            "band_break_width_law_holds": break_width == (k - 36) // 2,
            "lo": lo, "lo_prior_instances": [32, 32, 33],
            "lo_pair_law_holds": lo == 23 + (k - 37) // 2,
            "f55": f55, "f55_prior_instances": [8, 8, 7],
            "head_row_drops_to_6": f55 == 6,
            "head_row_stays_7": f55 == 7,
        },
        "anatomy": {
            "f55": f55, "rows_at_55": an["rows"],
            "staircase_law_holds_at_55": stair_ok,
            "identical_stalls": an["identical_stalls"],
            "identical_count": len(an["identical_stalls"]),
            "deviant_stalls": an["deviant_stalls"],
            "deviant_count": len(an["deviant_stalls"]),
            "exits": {str(i): exits[i] for i in sorted(exits)},
            "gaps": an["gaps"], "start_gap": an["start_gap"],
            "dips": an["dips"],
            "dip_count": len(an["dips"]),
            "max_dip_depth": (max(((k + 2) - int(i.split(",")[1]) - c)
                                  for (key, c) in an["dips"].items()
                                  for i in [key]) if an["dips"] else 0),
            "count_anomalies": [list(a) for a in anomalies],
            "anomalies_all_at_exit_minus_1": anom_all_at_exit_minus_1,
            "head_row": f55,
            "head_row_thresholds_above_r55": head_above,
            "terminal_3run_length": NEXP - n2,
            "solo_shape_at_nexp_minus_1": mt[NEXP - 1],
            "pair_shape_at_nexp_minus_2": mt[NEXP - 2],
        },
        "jmax_census": {
            "violations": viol, "lo": lo,
            "violation_jmax_pattern": ("k-i" if all(cens[i] == k - i
                                                   for i in viol) else "BREAK"),
            "band_law_rows": [band_lo, band_hi],
            "band_break_width": break_width,
            "break_rows_below_band": [i for i in viol if i < band_lo],
            "lo_row_near_tie_gap_float": (float(gap_lo) if gap_lo is not None
                                          else None),
        },
        "table": {str(N): {str(i): c for i, c in t.items()}
                  for N, t in sorted(mt.items())},
        "status": "PASS",
    }


def mode_a0series(M, rep):
    """Extend the exact a0(k) series k=49..170 by the THRESH-FLIP
    characterization (pure integer arithmetic, no family construction)
    and the a0-k first-pass-law NEXP predictions (law is 23x
    consecutive through k=57, UNPROVEN - these are predictions, not
    computations of the table first pass)."""
    series = {}
    prev = None
    for k in range(49, 171):
        a0k = a0_of(k, 60, 3000)
        series[str(k)] = {
            "a0": a0k,
            "increment": (a0k - prev) if prev is not None else None,
            "nexp_prediction_by_first_pass_law": a0k - k,
        }
        prev = a0k
    incs = [series[str(k)]["increment"] for k in range(50, 171)]
    firsts = {}
    for k in range(50, 171):
        inc = series[str(k)]["increment"]
        if inc not in firsts:
            firsts[inc] = k
    six_ks = [k for k in range(50, 171)
              if series[str(k)]["increment"] >= 6]
    six_gaps = [b - a for a, b in zip(six_ks, six_ks[1:])]
    rep["a0_series_49_170"] = {
        "checks": CHECKS["n"],
        "series": series,
        "increments_50_170": incs,
        "increment_values_seen": sorted(set(incs)),
        "first_k_of_each_increment": firsts,
        "increment6_event_ks": six_ks,
        "increment6_event_gaps": six_gaps,
        "status": "PASS",
    }


def n4star_closed_form(k):
    """K8508 E2 published closed form (base-free):
    N4*(k) = min{N: k^(N+k-4)*(3k^3+k^2+k+1) >= 3(k-4)(k-1)^(N+k-1)}.
    Transcribed from the K8508 item title (086947af)."""
    require(k >= 9, "N4S: k=%d outside the K8508 chain domain k>=9" % k)
    for N in range(2, 4 * k):
        lhs = k ** (N + k - 4) * (3 * k ** 3 + k ** 2 + k + 1)
        rhs = 3 * (k - 4) * (k - 1) ** (N + k - 1)
        if lhs >= rhs:
            return N
    raise AssertionError("N4S: no crossing for k=%d" % k)


def mode_n4star(M, rep, paths):
    """Crosscheck the K8508 E2 exit law (row k-4 table exit == N4*
    closed form) at k = 46..N against the measured reports passed
    as argv (any consecutive run from k=46; e.g. the published
    k46-48 kit + published k49-51 kit + published k52-54 kit +
    this kit's k55-57 outputs = 12 reports).  Extends the
    published canonical census (k=9..45, 37/37) and the K8510
    verification (k=46..48)."""
    rows = []
    for path in paths:
        r = json.loads(Path(path).read_text())
        mode = r.get("mode", "")
        require(mode[:1] in ("k", "p"), "N4S: bad mode %r in %s" % (mode, path))
        if mode[0] == "k":
            k = int(mode[1:])
            key = "k%d_results" % k
        else:
            k = int(mode.replace("prelim", ""))
            key = "k%d_prelim" % k
        require(r.get("status") == "PASS", "N4S: report %s not PASS" % path)
        res = r[key]
        exitN = res["anatomy"]["exits"][str(k - 4)]
        n4 = n4star_closed_form(k)
        require(exitN == n4,
                "N4S: k=%d row k-4 table exit %d != N4* closed form %d"
                % (k, exitN, n4))
        rows.append({"k": k, "row_k4_table_exit": exitN,
                     "n4star_closed_form": n4, "match": True})
    ks = [r_["k"] for r_ in rows]
    require(ks == list(range(46, 46 + len(ks))),
            "N4S: expected consecutive k in order from 46, got %s" % ks)
    rep["n4star_crosscheck_46_60"] = {
        "checks": CHECKS["n"], "rows": rows, "matches": len(rows),
        "law": "K8508 E2: row k-4 table exit == N4*(k) closed form",
        "prior_verification": "k=9..45 canonical census 37/37 (K8508) "
                               "+ k=46..48 (K8510) + k=46..54 9/9 (K8512) "
                               "+ k=46..57 12/12 (K8513)",
        "status": "PASS",
    }


def main():
    if len(sys.argv) < 3:
        print("usage: k58_60_prelim.py <repo_root> "
              "prelim58|prelim59|prelim60|a0series")
        print("       k58_60_prelim.py <repo_root> n4star "
              "<r46> ... <r60> (15 consecutive reports)")
        return 2
    repo = sys.argv[1]
    mode = sys.argv[2]
    rep = {"kit": "caps-m4row-enscan-prelim-k58-60-20270102",
           "mode": mode, "status": None, "checks": 0}
    try:
        M = load_published(repo)
        rep["p0_provenance"] = {"checks": CHECKS["n"],
                                "blob_sha_t35_script": BLOB_SHA_T35,
                                "published_output_all_pass": True,
                                "status": "PASS"}
        if mode in ("prelim58", "prelim59", "prelim60"):
            mode_prelim(M, int(mode[6:8]), rep)
        elif mode == "a0series":
            mode_a0series(M, rep)
        elif mode == "n4star":
            mode_n4star(M, rep, sys.argv[3:])
        else:
            print("unknown mode %s" % mode)
            return 2
    except AssertionError as e:
        rep["status"] = "FAIL"
        rep["error"] = str(e)
        rep["checks"] = CHECKS["n"]
        print(json.dumps(rep, indent=1, sort_keys=True))
        print("STATUS: FAIL (%d checks)" % CHECKS["n"], file=sys.stderr)
        return 1
    rep["status"] = "PASS"
    rep["checks"] = CHECKS["n"]
    print(json.dumps(rep, indent=1, sort_keys=True))
    print("STATUS: PASS (%d checks)" % CHECKS["n"], file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
