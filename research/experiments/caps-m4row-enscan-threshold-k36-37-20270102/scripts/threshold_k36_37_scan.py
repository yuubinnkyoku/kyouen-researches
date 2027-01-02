#!/usr/bin/env python3
"""caps-m4row-enscan-threshold-k36-37 (2027-01-02, 0430z fast lane)

Pre-publication extension of the K8490/K8491/K8492/K8495 single-scalar
threshold program to k = 36 and k = 37, BEFORE the T36/T37-EXACT kits are
published.  The k = 36 E_N scan was pre-run by the sibling lane as a
finite observation (log 101de35e, on the published T35 kit machinery);
this kit re-derives it by TWO INDEPENDENT PATHS (direct exact-integer
Newton scan vs the K8490 threshold model), cross-checks every literal
recorded in the prelim log, and extends the whole program one more k
(k = 37, whose en_scan table has never been published in any form).
It also machine-proves the row-0 truncation soundness lemma (the K8495
G6 pattern) for BOTH future kits in advance, and establishes the
jmax-band / band-start / start-gap structure across k = 35..37.

Everything below is exact rational arithmetic (Fraction) or exact
integer arithmetic; every gate is fail-closed (exit 1 on the first
failed check).  No literal object tables: every object (R_36, R_35',
R_37, R_36', families, Newton forms) is recomputed at run time from
the PUBLISHED T35-EXACT kit engine, pinned by git blob SHA.

Gates
  P0  provenance: published T35 kit script pinned by blob SHA,
      imported main-guard-safe; published t35 output ALL PASS.
  P1  a0 re-derivation (THRESH-FLIP conditions, minimality scan):
      a0(36) = 128, a0(37) = 132.
  A1  k=36 construction: integrality of R_36 / R_35' s-coefficients,
      bivariate identity 35^35 G_36 = 36^(a-36) R_36 - 36*35^(a-36) R_35'
      on a in {128,129,150} x s in 0..35, deg_a validation at
      a in {128,129,165}, family degree shapes.
  A2  k=36 scan: threshold model table vs direct exact scan,
      ZERO mismatches, N = 55..92, 500 bad entries, first pass
      N = 92 = a0(36) - 36.
  A3  k=36 prelim cross-check: every literal recorded in the published
      prelim log 101de35e (first pass 92, degenerate pair N=91/90 both
      {35:3}, tail staircase N=85..89, N=55 staircase rows 13..35
      counts 25..3 totalling 322, anomalies (56,13):22 and (83,28):8)
      must match the computed table exactly.
  A4  k=36 ncP laws: nonnegativity, prefix support j <= k-i,
      nonzero law (k+1)-i; row 0 read in its TRUE 37-point form
      (37 nonzero; the scan's 36-point form shares the first 36).
  A5  k=36 jmax census: j=0 row-max law violated exactly on rows
      22..34 with jmax = k-i (top of support); rows 0..21 and 35 keep
      jmax = 0.  Base robustness: identical census at bases 100/126/128.
  A6  k=36 anatomy: identical stalls (12) incl. the degenerate pair
      (90,91) as the final exit-missing stall, deviant stalls (55,82),
      23-row exit table, gap census, f(55) = 13 = 49-k (the 48-k
      band-start law stays broken, 2nd consecutive k), start gap 2,
      dips (56,13):-3 and (83,28):-2 both at N = exit-1,
      even-k pair type (parity alternation 5th consecutive k).
  A7  k=36 row-0 truncation soundness (G6 pattern): LP > 35*LS
      (one integer comparison) => top37(N) = 36^N LP - 36*35^N LS > 0
      for ALL N >= 1; top37 > 0 on N = 55..92; the true 37-point row-0
      verdict coincides with the 36-point scan verdict on N = 55..92.
  B1  k=37 construction (same battery as A1, divisor 36, a0=132 grid).
  B2  k=37 scan: model vs direct, ZERO mismatches, N = 55..95,
      591 bad entries, first pass N = 95 = a0(37) - 37 (the published
      7d1e1c6f forecast NEXP 95 confirmed by two paths).
  B3  k=37 ncP laws (37 rows, true 38-point row-0 form).
  B4  k=37 jmax census: violations exactly rows 23..35, jmax = k-i.
      Together with A5 and the re-derived k=35 census (C1) the band
      [k-14, k-2] with jmax = k-i holds for THREE consecutive k.
  B5  k=37 anatomy: identical stalls (14), deviant (88), solo type at
      odd k N=94 {36:3} (parity alternation 6th consecutive k),
      f(55) = 12 = 49-k (3rd consecutive), start gap 1 (series 3,2,1
      at k=35..37), MARGINAL BAND HEAD row 12 (count 3 at N=55 with
      only 2 thresholds above r(55), exits at 56; dip -24 vs the
      staircase standard 27 = deepest ever recorded in the en_scan
      program, previous record -9 at k=35 row 23 per K8495), full
      staircase (k+2)-i on rows 13..36, dip (89,31):5 (-3) at exit-1,
      row 11 clean on the whole window.
  B6  k=37 row-0 truncation soundness: LP > 36*LS => top38(N) > 0 for
      ALL N >= 1; finite scans as in A7.
  C1  k=35 jmax census re-derivation on the published t35 parameters
      (machine-read from the published source): violations exactly
      rows 21..33, jmax = k-i (matches the published K8495 G3 and the
      published K8496 F1 band [21,33]).
  D   K8496 two-reading extension to k=36/37 (published 63012e53
      covers k=28..35 only): D1 VALUE band [lo(k),k-2] extends with
      lo(36)=22, lo(37)=23 (series 20,19,19,19,20,20,21,21,22,23),
      jmax=k-i on the whole band; D2 EXIT-N census: j0-early rows
      {28} at k=36, {31} at k=37 (5 published -> 7 total); D3 regime
      map within failing rows: strictly-decreasing from f(55),
      transition band, strictly-increasing ending at k-2, tie
      identity t_{k-1,0}==t_{k-1,1} (8/8 -> 10/10); the k=36
      transition band has WIDTH 4 (first ever; published series
      0,1,2,3,3,3,3,3 -> ...,4,3); D4 split-exit-bundle iff count
      anomaly, bijection at both k (k=36 rows {13,28}, k=37 rows
      {12,31}), j0-early a 2/4 sub-type.
  G8  tamper battery: 10 mutations of pinned expectations (prelim
      literals, census band, anatomy fields, a0, G6 certificate,
      first-pass values, marginal head) must each be detected.

Usage (from anywhere, <repo_root> = a checkout of kyouen-researches):

    python3 threshold_k36_37_scan.py <repo_root>

Provenance: the published t35 kit script is imported from the repo and
pinned by git blob SHA; its published output json must be ALL PASS.
The k=36 construction parameters follow the published prelim log
101de35e (apts 48..84, spts 48..83, scan base 126 = a0(36)-2, window
N = 55..92); the k=37 parameters follow the same convention with
a0(37) = 132 (exact-confirmed in log 7d1e1c6f): apts 49..86, spts
49..85, base 130, window N = 55..95.  All shape parameters are
require()-checked, never silently assumed.
"""
import hashlib
import importlib
import json
import re
import sys
from fractions import Fraction
from pathlib import Path

K36 = 36
K37 = 37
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
    # machine-read the published k=35 g4 construction parameters (for C1)
    def rx(pat, what):
        m = re.search(pat, src)
        require(m is not None, "P0: cannot machine-read %s" % what)
        return m
    m = rx(r"apts = list\(range\((\d+), (\d+)\)\)", "apts")
    apts35 = list(range(int(m.group(1)), int(m.group(2))))
    m = rx(r"spts = list\(range\((\d+), (\d+)\)\)", "spts")
    spts35 = list(range(int(m.group(1)), int(m.group(2))))
    m = rx(r"for a in range\((\d+), (\d+)\)\]", "scan base/points")
    sbase35 = int(m.group(1))
    require(apts35 == list(range(47, 83)) and spts35 == list(range(47, 82))
            and sbase35 == 121, "P0: k35 params unexpected")
    return {"mod": mod, "apts35": apts35, "spts35": spts35,
            "sbase35": sbase35}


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
        for x in cs:
            require(x.denominator == 1,
                    "R%dp: non-integer s-coefficient at a=%d" % (k - 1, a))
        out = [Fraction(0)] * k
        for i, c in enumerate(cs):
            out[i] += c
            out[i + 1] += c
        for x in out:
            require(x.denominator == 1,
                    "R%dp: non-integer (s+1)-coefficient at a=%d" % (k - 1, a))
        return [int(x) for x in out]

    return P_fn, Sp_fn


def construction_gate(M, k, a0, rep, tag):
    """Integrality + bivariate identity + deg_a validation + shapes."""
    P_fn, Sp_fn = make_builders(M, k)
    div = k - 1
    # bivariate identity: div^div G_k = k^(a-k) R_k - k*div^(a-k) R_{k-1}'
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
    # families
    apts = list(range(k + 12, 2 * k + 13))
    spts = list(range(k + 12, 2 * k + 12))
    require(len(apts) == k + 1 and len(spts) == k,
            "%s: family grid shape" % tag)
    Pv = {a: P_fn(a) for a in apts}
    Sv = {a: Sp_fn(a) for a in spts}
    famP = [M.newton_from_values([Pv[a][i] for a in apts]) for i in range(k)]
    famS = [M.newton_from_values([Sv[a][i] for a in spts]) for i in range(k)]
    for at in (a0, a0 + 1, 165):
        dP = P_fn(at)
        dS = Sp_fn(at)
        for i in range(k):
            require(M.newton_eval(famP[i], apts[0], at) == dP[i],
                    "%s: P deg_a mismatch a=%d i=%d" % (tag, at, i))
            require(M.newton_eval(famS[i], spts[0], at) == dS[i],
                    "%s: S deg_a mismatch a=%d i=%d" % (tag, at, i))
    # degree shapes: row 0 of P has deg_a = k, rows i>=1 deg_a <= k-1;
    # all S rows have deg_a <= k-1 (k points capture them exactly).
    require(famP[0][k] != 0, "%s: lead P_0 zero (deg < %d)" % (tag, k))
    for i in range(1, k):
        require(famP[i][k] == 0,
                "%s: famP[%d] top coeff nonzero (deg %d)" % (tag, i, k))
    for i in range(k):
        require(len(famS[i]) == k,
                "%s: famS[%d] length != k" % (tag, i))
    rep[tag + "_construction"] = {
        "checks": CHECKS["n"], "identity_grid": [a0, a0 + 1, 150],
        "deg_a_validation_points": [a0, a0 + 1, 165],
        "apts": [apts[0], apts[-1]], "spts": [spts[0], spts[-1]],
        "status": "PASS",
    }
    return {"P": P_fn, "Sp": Sp_fn, "apts": apts, "spts": spts,
            "famP": famP, "famS": famS}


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


def prelim_literals():
    """Every k=36 literal recorded in the published prelim log
    101de35e (machine-checked against the computed table in A3)."""
    return {
        "first_pass": 92,
        "pair": {91: {35: 3}, 90: {35: 3}},
        "tail": {89: {34: 4, 35: 3},
                 88: {33: 5, 34: 4, 35: 3},
                 87: {32: 6, 33: 5, 34: 4, 35: 3},
                 86: {31: 7, 32: 6, 33: 5, 34: 4, 35: 3},
                 85: {30: 8, 31: 7, 32: 6, 33: 5, 34: 4, 35: 3}},
        "n55_rows": list(range(13, 36)),
        "n55_counts": {i: 38 - i for i in range(13, 36)},
        "n55_total": 322,
        "anomalies": {"56,13": 22, "83,28": 8},
    }


def check_prelim(mt, lit):
    """Comparator: computed k=36 table vs pinned prelim literals.
    Returns list of mismatch strings (empty = exact match)."""
    out = []
    first = [N for N in sorted(mt) if not mt[N]]
    if not first or first[0] != lit["first_pass"]:
        out.append("first_pass %s != %d" % (first[:1], lit["first_pass"]))
    for N, bd in lit["pair"].items():
        if mt.get(N) != bd:
            out.append("pair N=%d: %s != %s" % (N, mt.get(N), bd))
    for N, bd in lit["tail"].items():
        if mt.get(N) != bd:
            out.append("tail N=%d: %s != %s" % (N, mt.get(N), bd))
    n55 = mt[55]
    if sorted(n55) != lit["n55_rows"]:
        out.append("n55 rows %s != %s" % (sorted(n55), lit["n55_rows"]))
    for i, c in lit["n55_counts"].items():
        if n55.get(i) != c:
            out.append("n55 count (%d) %s != %d" % (i, n55.get(i), c))
    if sum(n55.values()) != lit["n55_total"]:
        out.append("n55 total %d != %d" % (sum(n55.values()), lit["n55_total"]))
    for key, c in lit["anomalies"].items():
        N, i = key.split(",")
        if mt[int(N)].get(int(i)) != c:
            out.append("anomaly (%s): %s != %d"
                       % (key, mt[int(N)].get(int(i)), c))
    return out


def two_reading_gate(k, ncP, ncS, mt, nwin, rep, tag, expect):
    """K8496 two-reading census extension (VALUE / EXIT-N readings),
    regime map and split<->anomaly bijection at one k."""
    thr = []
    for i in range(k):
        thr.append([Fraction(ncS[i][j], ncP[i][j])
                    for j in range(len(ncP[i])) if ncP[i][j] > 0])
    # D1 VALUE band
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
    # D2 EXIT-N reading: exitN(t) = max{N in window : r(N) < t},
    # or nwin[0]-1 if the threshold never fails inside the window.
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
    # D3 regime map within failing rows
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
    # D4 split exit bundle iff count anomaly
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
        print("usage: threshold_k36_37_scan.py <repo_root>")
        return 2
    repo = sys.argv[1]
    rep = {"kit": "caps-m4row-enscan-threshold-k36-37-20270102",
           "status": None, "checks": 0}
    try:
        pub = load_published(repo)
        M = pub["mod"]
        rep["p0_provenance"] = {"checks": CHECKS["n"],
                                "blob_sha_t35_script": BLOB_SHA_T35,
                                "published_output_all_pass": True,
                                "status": "PASS"}

        # P1: a0 re-derivation
        a036 = a0_of(36, 60, 140)
        a037 = a0_of(37, 60, 145)
        require(a036 == 128, "P1: a0(36) %d != 128" % a036)
        require(a037 == 132, "P1: a0(37) %d != 132" % a037)
        rep["p1_a0"] = {"checks": CHECKS["n"], "a0_36": 128, "a0_37": 132,
                        "status": "PASS"}

        # ================= k = 36 =================
        obj36 = construction_gate(M, 36, 128, rep, "a1")
        BASE36 = 126
        NWIN36 = (55, 93)
        require(BASE36 == a036 - 2, "A2: base != a0-2")
        mt36 = model_table(36, *nc_forms(M, obj36, BASE36)[1:], NWIN36)
        dt36 = direct_table(M, 36, obj36, BASE36, NWIN36)
        mism = table_mismatches(mt36, dt36)
        require(not mism, "A2: model vs direct mismatches at N=%s" % mism[:5])
        first36 = [N for N in range(55, 93) if not mt36[N]]
        require(first36 == [92], "A2: first pass %s != [92]" % first36[:3])
        require(92 == a036 - 36, "A2: first pass != a0-k")
        nbad36 = sum(len(t) for t in mt36.values())
        require(nbad36 == 500, "A2: bad entries %d != 500" % nbad36)
        rep["a2_scan36"] = {"checks": CHECKS["n"], "mismatches": 0,
                            "window": [55, 92], "bad_entries": 500,
                            "first_pass": 92, "first_pass_is_a0_minus_k": True,
                            "status": "PASS"}

        # A3: prelim cross-check
        lit = prelim_literals()
        mism = check_prelim(mt36, lit)
        require(not mism, "A3: prelim literal mismatches %s" % mism[:5])
        rep["a3_prelim_crosscheck"] = {
            "checks": CHECKS["n"], "source": "log 101de35e (pinned literals)",
            "mismatches": 0, "status": "PASS"}

        # A4: ncP laws
        EVAL36, ncP36, ncS36 = ncp_laws_gate(M, 36, obj36, BASE36, rep, "a4")

        # A5: jmax census + base robustness
        cens36 = jmax_census(36, ncP36, ncS36)
        viol36 = [i for i in range(36) if cens36[i] != 0]
        require(viol36 == list(range(22, 35)),
                "A5: k=36 violations %s != rows 22..34" % viol36)
        for i in viol36:
            require(cens36[i] == 36 - i,
                    "A5: row %d jmax %d != k-i" % (i, cens36[i]))
        for i in range(36):
            if i not in viol36:
                require(cens36[i] == 0, "A5: row %d jmax != 0" % i)
        robust = {}
        for base in (100, 126, 128):
            _, nP, nS = nc_forms(M, obj36, base)
            c = jmax_census(36, nP, nS)
            robust[base] = [i for i in range(36) if c[i] != 0]
            require(robust[base] == viol36,
                    "A5: census not base-robust at base %d" % base)
        rep["a5_jmax_census36"] = {
            "checks": CHECKS["n"], "violations": viol36,
            "violation_jmax_pattern": "k-i (top of support)",
            "law_holds_rows": [0, 21, 35], "base_robustness": robust,
            "status": "PASS"}

        # A6: anatomy
        an36 = anatomy(mt36, NWIN36, 36)
        exp_ident = [57, 59, 60, 62, 64, 66, 68, 70, 73, 75, 78, 90]
        exp_dev = [55, 82]
        require(an36["identical_stalls"] == exp_ident,
                "A6: identical stalls %s" % an36["identical_stalls"])
        require(an36["deviant_stalls"] == exp_dev,
                "A6: deviant stalls %s" % an36["deviant_stalls"])
        require(an36["f55"] == 13 and 48 - 36 == 12,
                "A6: f55 %d != 49-k" % an36["f55"])
        require(an36["f55"] == 49 - 36, "A6: f55 != 49-k (shifted law)")
        require(an36["rows"] == 23, "A6: band rows != 23")
        require(an36["start_gap"] == 2, "A6: start gap != 2")
        require(an36["final_exit"] == 92, "A6: final exit != 92")
        require(an36["dips"] == {"56,13": 22, "83,28": 8},
                "A6: dips %s" % an36["dips"])
        # dips sit at N = exit - 1 (dip-exit law) with depths -3 / -2
        require(mt36[56][13] == 22 and mt36[55][13] == 25,
                "A6: (56,13) dip depth != -3")
        require(mt36[83][28] == 8 and mt36[82][28] == 10,
                "A6: (83,28) dip depth != -2")
        # degenerate pair (90, 91) = final identical stall (exit-missing)
        require(mt36[90] == {35: 3} and mt36[91] == {35: 3},
                "A6: degenerate pair shape")
        require(90 in an36["identical_stalls"],
                "A6: pair not an identical stall")
        # no other count anomalies anywhere (outside the recorded dips)
        base55 = mt36[55]
        known_dips = {"56,13", "83,28"}
        for N in range(56, 92):
            for i, c in mt36[N].items():
                if i in base55 and "%d,%d" % (N, i) not in known_dips:
                    require(c == base55[i],
                            "A6: unexpected count anomaly (%d,%d)" % (N, i))
        rep["a6_anatomy36"] = {
            "checks": CHECKS["n"],
            "identical_stalls": exp_ident, "deviant_stalls": exp_dev,
            "identical_count": len(exp_ident), "deviant_count": len(exp_dev),
            "exits": {str(i): an36["exits"][i] for i in sorted(an36["exits"])},
            "gaps": an36["gaps"], "f55": 13, "band_law_48_minus_k": False,
            "shifted_band_start_49_minus_k": True, "start_gap": 2,
            "dips": {"56,13": {"count": 22, "depth": -3, "at_exit_minus_1": True},
                     "83,28": {"count": 8, "depth": -2, "at_exit_minus_1": True}},
            "degenerate_pair": {"N": [90, 91], "shape": {35: 3},
                                "type": "identical stall (exit-missing)"},
            "failure_type": "pair (even k; parity alternation 5th consecutive k)",
            "stall_series_identical_k28_36": [0, 2, 4, 4, 7, 5, 10, 9, 12],
            "stall_series_deviant_k28_36": [1, 0, 0, 1, 0, 3, 0, 3, 2],
            "status": "PASS"}

        # A7: G6 row-0 truncation soundness at k=36
        g6_gate(M, 36, obj36, BASE36, NWIN36, rep, "a7")

        # A8: K8496 two-reading extension at k=36
        two_reading_gate(36, ncP36, ncS36, mt36, NWIN36, rep, "a8", {
            "lo": 22,
            "j0_early": [28],
            "dec": list(range(13, 20)),
            "trans": [20, 21, 22, 23],
            "inc": list(range(24, 35)),
            "split": [13, 28],
            "anoms": ["56,13", "83,28"],
        })

        # ================= k = 37 =================
        obj37 = construction_gate(M, 37, 132, rep, "b1")
        BASE37 = 130
        NWIN37 = (55, 96)
        require(BASE37 == a037 - 2, "B2: base != a0-2")
        mt37 = model_table(37, *nc_forms(M, obj37, BASE37)[1:], NWIN37)
        dt37 = direct_table(M, 37, obj37, BASE37, NWIN37)
        mism = table_mismatches(mt37, dt37)
        require(not mism, "B2: model vs direct mismatches at N=%s" % mism[:5])
        first37 = [N for N in range(55, 96) if not mt37[N]]
        require(first37 == [95], "B2: first pass %s != [95]" % first37[:3])
        require(95 == a037 - 37, "B2: first pass != a0-k")
        nbad37 = sum(len(t) for t in mt37.values())
        require(nbad37 == 591, "B2: bad entries %d != 591" % nbad37)
        rep["b2_scan37"] = {"checks": CHECKS["n"], "mismatches": 0,
                            "window": [55, 95], "bad_entries": 591,
                            "first_pass": 95, "first_pass_is_a0_minus_k": True,
                            "forecast_source": "log 7d1e1c6f (NEXP 95)",
                            "status": "PASS"}

        # B3: ncP laws
        EVAL37, ncP37, ncS37 = ncp_laws_gate(M, 37, obj37, BASE37, rep, "b3")

        # B4: jmax census
        cens37 = jmax_census(37, ncP37, ncS37)
        viol37 = [i for i in range(37) if cens37[i] != 0]
        require(viol37 == list(range(23, 36)),
                "B4: k=37 violations %s != rows 23..35" % viol37)
        for i in viol37:
            require(cens37[i] == 37 - i,
                    "B4: row %d jmax %d != k-i" % (i, cens37[i]))
        for i in range(37):
            if i not in viol37:
                require(cens37[i] == 0, "B4: row %d jmax != 0" % i)
        # C1: k=35 census re-derivation on published params (machine-read)
        Pv35 = {a: M.P35_s_coeffs(a, 34, 34) for a in pub["apts35"]}
        Sv35 = {a: M.R34p_s_coeffs(a) for a in pub["spts35"]}
        famP35 = [M.newton_from_values([Pv35[a][i] for a in pub["apts35"]])
                  for i in range(35)]
        famS35 = [M.newton_from_values([Sv35[a][i] for a in pub["spts35"]])
                  for i in range(35)]
        EVAL35b = list(range(pub["sbase35"], pub["sbase35"] + 35))
        nP35 = [M.newton_from_values(
            [M.newton_eval(famP35[i], 47, a) for a in EVAL35b]) for i in range(35)]
        nS35 = [M.newton_from_values(
            [M.newton_eval(famS35[i], 47, a) for a in EVAL35b]) for i in range(35)]
        cens35 = jmax_census(35, nP35, nS35)
        viol35 = [i for i in range(35) if cens35[i] != 0]
        require(viol35 == list(range(21, 34)),
                "C1: k=35 violations %s != rows 21..33 (K8495 G3)" % viol35)
        for i in viol35:
            require(cens35[i] == 35 - i, "C1: row %d jmax != k-i" % i)
        # band [k-14, k-2] for three consecutive k
        require(viol35 == list(range(35 - 14, 35 - 1))
                and viol36 == list(range(36 - 14, 36 - 1))
                and viol37 == list(range(37 - 14, 37 - 1)),
                "B4: band [k-14,k-2] does not hold for k=35..37")
        rep["b4_jmax_census37"] = {
            "checks": CHECKS["n"], "violations": viol37,
            "violation_jmax_pattern": "k-i (top of support)",
            "law_holds_rows": [0, 22, 36], "status": "PASS"}
        rep["c1_jmax_census35_recheck"] = {
            "checks": CHECKS["n"], "violations": viol35,
            "source": "published t35 params machine-read; matches K8495 G3",
            "status": "PASS"}
        rep["band_conjecture"] = {
            "statement": ("K8496 F1 VALUE band law [lo(k), k-2] with "
                          "jmax = k-i extends to k = 36 (band [22,34]) and "
                          "k = 37 (band [23,35]); lo(k) series k=28..37: "
                          "20,19,19,19,20,20,21,21,22,23"),
            "kind": "finite observation (extends published K8496 F1; "
                    "NOT a universal claim)",
            "k38_watch": "lo(38)=24 would continue the +1/k trend (speculative)",
        }

        # B5: k=37 anatomy
        an37 = anatomy(mt37, NWIN37, 37)
        exp_ident37 = [56, 58, 59, 61, 63, 64, 66, 68, 70, 72, 74, 77, 80, 83]
        require(an37["identical_stalls"] == exp_ident37,
                "B5: identical stalls %s" % an37["identical_stalls"])
        require(an37["deviant_stalls"] == [88],
                "B5: deviant stalls %s" % an37["deviant_stalls"])
        require(an37["f55"] == 12 and an37["f55"] == 49 - 37,
                "B5: f55 %d != 49-k" % an37["f55"])
        require(48 - 37 == 11, "B5: 48-k sanity")
        require(an37["rows"] == 25, "B5: band rows != 25")
        require(an37["start_gap"] == 1, "B5: start gap != 1")
        require(an37["final_exit"] == 95, "B5: final exit != 95")
        # solo type at odd k
        require(mt37[94] == {36: 3} and mt37[93] == {35: 4, 36: 3},
                "B5: solo shape N=94/93")
        # marginal band head row 12
        require(mt37[55][12] == 3, "B5: head row 12 count != 3")
        require(an37["exits"][12] == 56, "B5: head row 12 exit != 56")
        r55 = r_of(37, 55)
        ths12 = [Fraction(ncS37[12][j], ncP37[12][j])
                 for j in range(len(ncP37[12])) if ncP37[12][j] > 0]
        require(sum(1 for t in ths12 if t > r55) == 2,
                "B5: head row 12 thresholds above r(55) != 2")
        ths11 = [Fraction(ncS37[11][j], ncP37[11][j])
                 for j in range(len(ncP37[11])) if ncP37[11][j] > 0]
        require(sum(1 for t in ths11 if t > r55) == 0,
                "B5: row 11 thresholds above r(55) != 0")
        for N in range(55, 96):
            require(11 not in mt37[N], "B5: row 11 bad at N=%d" % N)
        # full staircase on rows 13..36 at N=55
        for i in range(13, 37):
            require(mt37[55][i] == 39 - i,
                    "B5: staircase broken at row %d" % i)
        # head dip depth -24 vs staircase standard 27 (deepest ever)
        require(mt37[55][12] - 27 == -24,
                "B5: head dip depth != -24")
        # dip (89,31): 5 at exit-1, depth -3
        require(mt37[89][31] == 5 and mt37[88][31] == 8,
                "B5: (89,31) dip shape")
        require(an37["exits"][31] == 90, "B5: row 31 exit != 90")
        # no other count anomalies (outside the recorded dips)
        base5537 = mt37[55]
        known_dips37 = {"89,31"}
        for N in range(56, 95):
            for i, c in mt37[N].items():
                if i in base5537 and "%d,%d" % (N, i) not in known_dips37:
                    require(c == base5537[i],
                            "B5: unexpected count anomaly (%d,%d)" % (N, i))
        rep["b5_anatomy37"] = {
            "checks": CHECKS["n"],
            "identical_stalls": exp_ident37, "identical_count": 14,
            "deviant_stalls": [88],
            "exits": {str(i): an37["exits"][i] for i in sorted(an37["exits"])},
            "gaps": an37["gaps"], "f55": 12,
            "band_law_48_minus_k": False, "shifted_band_start_49_minus_k": True,
            "start_gap": 1, "start_gap_series_k35_37": [3, 2, 1],
            "failure_type": "solo (odd k; parity alternation 6th consecutive k)",
            "marginal_band_head": {
                "row": 12, "count_at_55": 3, "thresholds_above_r55": 2,
                "exit": 56, "staircase_standard": 27, "dip_depth": -24,
                "note": ("deepest dip ever recorded in the en_scan program; "
                         "previous record -9 at k=35 row 23 (K8495); first "
                         "marginal band head (enters with count 3, exits "
                         "immediately); row 11 clean on the whole window")},
            "staircase_rows": [13, 36], "staircase_law": "39-i",
            "dips": {"55,12": {"count": 3, "depth": -24},
                     "89,31": {"count": 5, "depth": -3}},
            "stall_series_identical_k28_37": [0, 2, 4, 4, 7, 5, 10, 9, 12, 14],
            "stall_series_deviant_k28_37": [1, 0, 0, 1, 0, 3, 0, 3, 2, 1],
            "status": "PASS"}

        # B6: G6 at k=37
        g6_gate(M, 37, obj37, BASE37, NWIN37, rep, "b6")

        # B7: K8496 two-reading extension at k=37
        two_reading_gate(37, ncP37, ncS37, mt37, NWIN37, rep, "b7", {
            "lo": 23,
            "j0_early": [31],
            "dec": list(range(12, 21)),
            "trans": [21, 22, 23],
            "inc": list(range(24, 36)),
            "split": [12, 31],
            "anoms": ["55,12", "89,31"],
        })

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

        import copy
        # t1: prelim pair shape mutated
        lit1 = prelim_literals(); lit1["pair"][91] = {35: 2}
        trial("t1: prelim pair N=91 {35:3} -> {35:2}",
              lambda: require(not check_prelim(mt36, lit1), "x"))
        # t2: prelim N=55 total mutated
        lit2 = prelim_literals(); lit2["n55_total"] = 321
        trial("t2: prelim n55 total 322 -> 321",
              lambda: require(not check_prelim(mt36, lit2), "x"))
        # t3: prelim anomaly mutated
        lit3 = prelim_literals(); lit3["anomalies"]["56,13"] = 23
        trial("t3: prelim anomaly (56,13) 22 -> 23",
              lambda: require(not check_prelim(mt36, lit3), "x"))
        # t4: first pass mutated
        lit4 = prelim_literals(); lit4["first_pass"] = 91
        trial("t4: prelim first pass 92 -> 91",
              lambda: require(not check_prelim(mt36, lit4), "x"))
        # t5: k=36 census band mutated
        trial("t5: k=36 jmax band 22..34 -> 21..34",
              lambda: require(viol36 == list(range(21, 35)), "x"))
        # t6: k=36 anatomy identical stalls mutated
        trial("t6: k=36 identical stalls append 93",
              lambda: require(an36["identical_stalls"] == exp_ident + [93], "x"))
        # t7: G6 certificate mutated (reversed inequality LP/LS < 35)
        LP36 = obj36["famP"][0][36]; LS36 = obj36["famS"][0][35]
        trial("t7: k=36 G6 certificate reversed (LP/LS < 35)",
              lambda: require(Fraction(LP36, LS36) < 35, "x"))
        # t8: a0(36) mutated
        trial("t8: a0(36) 128 -> 127",
              lambda: require(a036 == 127, "x"))
        # t9: k=37 marginal head count mutated
        trial("t9: k=37 head row 12 count 3 -> 4",
              lambda: require(mt37[55][12] == 4, "x"))
        # t10: band-start healing claim (f55 = 48-k) mutated
        trial("t10: k=36 band-start healing claim f55 = 12",
              lambda: require(an36["f55"] == 12, "x"))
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
    rep["model_table_36"] = {str(N): {str(i): c for i, c in t.items()}
                             for N, t in sorted(mt36.items())}
    rep["model_table_37"] = {str(N): {str(i): c for i, c in t.items()}
                             for N, t in sorted(mt37.items())}
    rep["jmax_census"] = {"35": cens35, "36": cens36, "37": cens37}
    print(json.dumps(rep, indent=1, sort_keys=True))
    print("STATUS: PASS (%d checks)" % CHECKS["n"], file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
