#!/usr/bin/env python3
"""caps m4 k=46..48 en-scan threshold verification (2027-01-02, 0745z fast lane).

First-time computation of the k = 46, 47, 48 en_scan tables of the
K8490..K8499 threshold program, BEFORE any T46/T47/T48-EXACT kit
exists.  The primary purpose is to TEST THE PUBLISHED PREDICTIONS of
the row k-1/k-2/k-3/k-4 closed-form theorem kits (K8500 f27c59a4,
K8501/K8503 df16fa79/9c67b020, K8505/K8506 3bbcdd5b/67ee789f,
K8507/K8508 0dcc72e0/086947af) as recorded in the three prediction
logs (2c8b43ab row k-2, 41349e2b row k-3, d4416ab4 row k-4):

  k=46: a0=175 canon=173 NEXP=129 N4*=125 N3=126 N2=127;
        row 42 count exactly 6 on N<=124, exits 125;
        segments [125,126)={45:3,44:4,43:5}, [126,127)={45:3,44:4},
        [127,129)={45:3}.
  k=47: a0=180 canon=178 NEXP=133 N4*=129 N3=130 N2=131 (analogous).
  k=48: a0=184 canon=182 NEXP=136 N4*=133 N3=134 N2=135 (analogous).

Secondary: answer the k=46 watch items left open by the k=45 prelim
(df7ac23e): f(55)=10 (C=56) or 9; head row 5th consecutive at 10 or
drop to 9; terminal run length; band break width 4->5?; plateau
extent; a0-k first-pass law 12th/13th/14th consecutive k.

Everything is exact rational/integer arithmetic against the PUBLISHED
T35-EXACT kit engine, pinned by git blob SHA (same provenance chain as
the K8497..K8499 kits).  All gates are fail-closed.  Modes:

    python3 k46_48_scan.py <repo_root> val39 <k39_ref_json>
    python3 k46_48_scan.py <repo_root> k46|k47|k48
    python3 k46_48_scan.py <repo_root> bases46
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
def mode_val39(M, rep, repo, ref_path):
    """End-to-end validation of this pipeline against the PUBLISHED
    K8499 kit output (k=39 table, base 140) and the published T35
    en_scan (base 121) - machine-to-machine, zero transcription."""
    a039 = a0_of(39, 60, 155)
    a040 = a0_of(40, 60, 160)
    require(a039 == 142 and a040 == 146, "VAL: a0 re-derivation mismatch")
    obj39 = build_family(M, 39)
    BASE39 = 140
    mt39 = model_table(39, *nc_forms(M, obj39, BASE39)[1:], (55, 104))
    ref = json.loads(Path(ref_path).read_text())
    ref_table = {int(N): {int(i): c for i, c in t.items()}
                 for N, t in ref["model_table_39"].items()}
    require(sorted(ref_table) == list(range(55, 104)),
            "VAL: ref table window unexpected")
    mism = [N for N in range(55, 104) if mt39[N] != ref_table[N]]
    require(not mism, "VAL: k=39 table mismatch vs published K8499 at N=%s"
            % mism[:5])
    nbad = sum(len(t) for t in mt39.values())
    require(nbad == 792, "VAL: k=39 bad entries %d != 792" % nbad)
    # T35 published en_scan (base 121) reproduced with the k=35 family
    obj35 = build_family(M, 35)
    mt35 = model_table(35, *nc_forms(M, obj35, 121)[1:], (55, 89))
    t35out = json.loads((Path(repo) / PUB_OUTPUT).read_text())
    ref35 = {int(N): {int(i): c for i, c in t["bad_rows"].items()}
             for N, t in t35out["en_scan_base121"].items()}
    mism35 = [N for N in range(55, 89) if mt35[N] != ref35[N]]
    require(not mism35, "VAL: k=35 table mismatch vs published T35 at N=%s"
            % mism35[:5])
    require(mt35[88] == {} and mt35[87] == {34: 3}, "VAL: k=35 shape")
    rep["val39"] = {"checks": CHECKS["n"],
                    "k39_table_matches_published": True,
                    "k39_bad_entries": nbad,
                    "k35_table_matches_published_t35": True,
                    "status": "PASS"}


def mode_k(M, k, rep):
    p = PRED[k]
    a0k = a0_of(k, 60, p["a0"] + 25)
    require(a0k == p["a0"], "P1: a0(%d) %d != predicted %d"
            % (k, a0k, p["a0"]))
    obj = build_family(M, k)
    construction_gate(M, k, a0k, obj, rep, "c1")
    BASE = a0k - 2
    require(BASE == a0k - 2, "canonical base must be a0-2")
    NEXP = p["nexp"]
    nwin = (55, NEXP + 7)
    EVAL, ncP, ncS = nc_forms(M, obj, BASE)
    mt = model_table(k, ncP, ncS, nwin)
    dt = direct_table(M, k, obj, BASE, nwin)
    mism = table_mismatches(mt, dt)
    require(not mism, "A2: model vs direct mismatches at N=%s" % mism[:5])
    # first pass + persistence
    firsts = [N for N in range(55, NEXP + 1) if not mt[N]]
    require(firsts == [NEXP], "A2: first pass %s != [%d]"
            % (firsts[:3], NEXP))
    require(NEXP == a0k - k, "A2: first pass != a0-k (law break)")
    require(all(not mt[N] for N in range(NEXP, NEXP + 7)),
            "A2: table not clean on the persistence window")
    nbad = sum(len(mt[N]) for N in range(55, NEXP))
    # model/direct Newton sign identity (exact, spot-checked): the
    # direct Newton coefficients are k*(k-1)^N * the model s-values.
    for (N, i) in ((55, k - 1), (p["n2"] - 1, k - 2), (NEXP - 1, k - 1)):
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
    # ---- the published predictions, row by row ----
    for (row, cnt, exitN, src) in ((k - 1, 3, NEXP, "K8500"),
                                   (k - 2, 4, p["n2"], "K8501/K8503"),
                                   (k - 3, 5, p["n3"], "K8505/K8506"),
                                   (k - 4, 6, p["n4"], "K8507/K8508")):
        for N in range(55, exitN):
            require(mt[N].get(row) == cnt,
                    "PRED(%s): row %d count at N=%d is %s != %d"
                    % (src, row, N, mt[N].get(row), cnt))
        for N in range(exitN, NEXP + 7):
            require(row not in mt[N],
                    "PRED(%s): row %d fails at N=%d after exit %d"
                    % (src, row, N, exitN))
    segs = predicted_segments(k, p)
    for N in sorted(segs):
        require(mt[N] == segs[N],
                "PRED: segment at N=%d is %s != %s"
                % (N, mt[N], segs[N]))
    # staircase N4*-1 quartet is the deepest 4-row prediction point
    # ---- anatomy (measurements, recorded not required) ----
    an = anatomy(mt, (55, NEXP + 1), k)
    base55 = mt[55]
    stair_ok = all(base55[i] == (k + 2) - i for i in base55)
    anomalies = []
    for N in range(56, NEXP):
        for i, c in mt[N].items():
            if i in base55 and c != base55[i]:
                anomalies.append((N, i, c, base55[i]))
    anom_all_at_exit_minus_1 = all(N == an["exits"][i] - 1
                                   for (N, i, c, b) in anomalies)
    # jmax census at the canonical base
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
    band_head_gap = None
    if lo is not None and band_lo in cens and cens[band_lo] != 0:
        ths_bh = thresholds_of(k, ncP, ncS, band_lo)
        jmb = cens[band_lo]
        band_head_gap = (ths_bh[jmb] - ths_bh[0]) / ths_bh[jmb]
    sub1e3 = []
    if lo is not None:
        for i in viol:
            if i < band_lo:
                ths = thresholds_of(k, ncP, ncS, i)
                jm = cens[i]
                g = (ths[jm] - ths[0]) / ths[jm]
                if g < Fraction(1, 1000):
                    sub1e3.append(i)
    # head row thresholds above r(55)
    r55 = r_of(k, 55)
    f55 = an["f55"]
    ths_head = thresholds_of(k, ncP, ncS, f55)
    head_above = sum(1 for t in ths_head.values() if t > r55)
    ths_above = thresholds_of(k, ncP, ncS, f55 - 1)
    above_head_minus_1 = sum(1 for t in ths_above.values() if t > r55)
    # terminal run: pure {k-1: 3} segment length
    term_len = NEXP - p["n2"]
    # G6 + ncp laws
    g6_gate(M, k, obj, BASE, (55, NEXP + 1), rep, "g6")
    ncp_laws_gate(M, k, obj, BASE, rep, "n1")
    rep["k%d_results" % k] = {
        "checks": CHECKS["n"],
        "a0": a0k, "canonical_base": BASE, "nexp": NEXP,
        "first_pass_is_a0_minus_k": True,
        "persistence_window_clean": True,
        "bad_entries_55_to_nexp_minus_1": nbad,
        "predictions_all_verified": True,
        "predicted_segments": {str(N): segs[N] for N in sorted(segs)},
        "anatomy": {
            "f55": f55, "rows_at_55": an["rows"],
            "staircase_law_holds_at_55": stair_ok,
            "identical_stalls": an["identical_stalls"],
            "identical_count": len(an["identical_stalls"]),
            "deviant_stalls": an["deviant_stalls"],
            "deviant_count": len(an["deviant_stalls"]),
            "exits": {str(i): an["exits"][i] for i in sorted(an["exits"])},
            "gaps": an["gaps"],
            "start_gap": an["start_gap"],
            "dips": an["dips"],
            "count_anomalies": [list(a) for a in anomalies],
            "anomalies_all_at_exit_minus_1": anom_all_at_exit_minus_1,
            "head_row": f55,
            "head_row_thresholds_above_r55": head_above,
            "row_head_minus_1_thresholds_above_r55": above_head_minus_1,
            "terminal_3run_length": term_len,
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
            "band_head_gap_float": (float(band_head_gap)
                                     if band_head_gap is not None else None),
            "sub_1e3_break_rows": sub1e3,
        },
        "table": {str(N): {str(i): c for i, c in t.items()}
                  for N, t in sorted(mt.items())},
        "status": "PASS",
    }


def mode_bases46(M, rep):
    """k=46 verdict/exit plateau probe + lo-row base drift probe."""
    k = 46
    a0k = a0_of(k, 60, 200)
    require(a0k == 175, "bases: a0(46) != 175")
    obj = build_family(M, k)
    BASE = a0k - 2
    NEXP = 129
    _, ncP0, ncS0 = nc_forms(M, obj, BASE)
    mt0 = model_table(k, ncP0, ncS0, (55, NEXP + 1))
    exits0 = {}
    for i in range(k):
        if mt0[55].get(i):
            for N in range(56, NEXP + 1):
                if not mt0[N].get(i):
                    exits0[i] = N
                    break
    sweep = [80, 90, 100, 110, 120, 130, 135, 140, 145, 150, 155, 160, 165,
             168, 170, 173, 175, 180, 185, 190, 200]
    per_base = {}
    lo_sweep = {}
    lo_bases = [80, 100, 120, 140, 160, 173, 190, 200]
    for base in sweep:
        _, nP, nS = nc_forms(M, obj, base)
        tb = model_table(k, nP, nS, (55, NEXP + 1))
        ex = {}
        for i in range(k):
            if tb[55].get(i):
                for N in range(56, NEXP + 1):
                    if not tb[N].get(i):
                        ex[i] = N
                        break
        same_table = (tb == mt0)
        same_exits = (ex == exits0)
        cdiff = [N for N in range(55, NEXP + 1) if tb[N] != mt0[N]]
        per_base[base] = {"table_equal_canonical": same_table,
                          "exits_equal_canonical": same_exits,
                          "count_diffs": cdiff}
        if base in lo_bases:
            c = jmax_census(k, nP, nS)
            v = [i for i in range(k) if c[i] != 0]
            lo_sweep[base] = v[0] if v else None
    plateau = [b for b in sweep if per_base[b]["table_equal_canonical"]]
    rep["bases46"] = {
        "checks": CHECKS["n"], "canonical_base": BASE,
        "sweep": sweep, "plateau_in_sweep": plateau,
        "per_base": {str(b): per_base[b] for b in sweep},
        "lo_row_base_sweep": {str(b): lo_sweep[b] for b in lo_bases},
        "status": "PASS",
    }


def main():
    if len(sys.argv) < 3:
        print("usage: k46_48_scan.py <repo_root> "
              "val39 <k39_ref_json> | k46 | k47 | k48 | bases46")
        return 2
    repo = sys.argv[1]
    mode = sys.argv[2]
    rep = {"kit": "caps-m4row-enscan-threshold-k46-48-20270102",
           "mode": mode, "status": None, "checks": 0}
    try:
        M = load_published(repo)
        rep["p0_provenance"] = {"checks": CHECKS["n"],
                                "blob_sha_t35_script": BLOB_SHA_T35,
                                "published_output_all_pass": True,
                                "status": "PASS"}
        if mode == "val39":
            mode_val39(M, rep, repo, sys.argv[3])
        elif mode in ("k46", "k47", "k48"):
            mode_k(M, int(mode[1:]), rep)
        elif mode == "bases46":
            mode_bases46(M, rep)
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
