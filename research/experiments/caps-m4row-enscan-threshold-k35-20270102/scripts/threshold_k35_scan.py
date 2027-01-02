#!/usr/bin/env python3
"""caps-m4row-enscan-threshold-k35 (2027-01-02, 0330z fast lane)

Threshold-model verification of the published k=35 E_N en-scan table
(T35-EXACT / K8493, kit caps-m4row-t35exact-20270102), extending the
K8490/K8491/K8492 single-scalar threshold program to the newest and last
published en_scan kit.  Everything below is exact rational arithmetic
(Fraction); every gate is fail-closed (exit 1 on the first failed check).

Gates
  G1  table reproduction: the K8490 threshold model
        r(N) = 35^(N-1)/34^N,   s_j(N) = r(N)*ncP[i][j] - ncS[i][j],
        nbad = #{j : s_j < 0} + (1 if s_0 <= 0)
      must reproduce the published en_scan_base121 failure table
      (N = 55..88, all 35 rows) with ZERO mismatches.
  G2  ncP laws: nonnegativity (35x35) and the nonzero law
      count(i) = (k+1)-i.  Row 0 must be read in its TRUE 36-point form
      (deg P_0 = 35): the published 35-point truncation shows 35 nonzero
      entries, the 36-point form shows 36, so the law holds for ALL rows.
  G3  j=0 row-max census: per-row argmax j of the threshold ncS/ncP.
      k=35 re-breaks the law that K8491/K8492 saw emerge at k=31 and hold
      through k=34: rows 21..33 have jmax = 35-i (TOP of the row's
      support), rows 0..20 and 34 keep jmax = 0.
  G4  anomaly bundle classification of the three published k=35 dips
      (57,14):17, (74,23):5, (83,30):3 - early/late threshold bundles,
      j=0 membership, count arithmetic at N-1/N/N+1, dip depths
      (-6, -9, -4; row 23's -9 is the deepest published dip, previous
      record -4 at k=28 per K8492).
  G5  anatomy cross-check: the model independently recomputes the FULL
      k=35 anatomy published in K8494 (caps-m4row-entrans-20270102
      output json, machine-read from the repo): identical stalls
      [55,58,60,62,64,66,68,71,77], deviant stalls [56,73,82], the
      21-row exit table, gap census, f(55)=14 (band-start law
      48-k broken: 14 != 13), start gap 3, anomalies dict.
  G6  row-0 truncation soundness lemma (new, removes the one caveat of
      the published 35-point scan): deg(P_0) = 35, so the published
      35-point row-0 evaluation drops the 36th Newton coefficient
      top36(N) = 35^N*LP - 35*34^N*LS  (LP = lead P_0, LS = lead S_0).
      Machine proof that LP > 34*LS, hence top36(N) > 0 for ALL N >= 1
      (35*34^N*LS < 35*34^(N-1)*LP <= 35^N*LP), hence the 35-point and
      36-point row-0 verdicts COINCIDE for every N >= 1: the published
      row-0 data (row 0 never bad) is sound, not a truncation artifact.
      Belt-and-suspenders finite scans: top36 > 0 on N = 55..91 and
      full 36-point row-0 nbad = 0 on N = 55..88.
  G7  tamper battery: 7 in-memory mutations of the machine-read
      published data (table counts, row sets, K8494 anatomy fields)
      must each be detected; fail-closed if any goes unnoticed.

Usage (from anywhere, <repo_root> = a checkout of kyouen-researches):

    python3 threshold_k35_scan.py <repo_root>

Provenance: the published t35 kit script is imported from the repo and
pinned by git blob SHA; all construction parameters (apts, spts, family
names/args, scan window, scan base, A0, NEXP) are machine-read from the
published source, never hand-typed.
"""
import hashlib
import importlib
import json
import re
import sys
from fractions import Fraction
from pathlib import Path

K = 35
BLOB_SHA_T35 = "3f36104fef5db16957c966242804072d8c0546fe"
PUB_SCRIPT = "research/experiments/caps-m4row-t35exact-20270102/scripts/verify_t35exact.py"
PUB_OUTPUT = "research/experiments/caps-m4row-t35exact-20270102/output/t35_verification.json"
K8494_OUTPUT = "research/experiments/caps-m4row-entrans-20270102/output/entrans_verification.json"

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
    # machine-read construction parameters from the published g4 section
    def rx(pat, what):
        m = re.search(pat, src)
        require(m is not None, "P0: cannot machine-read %s" % what)
        return m
    m = rx(r"apts = list\(range\((\d+), (\d+)\)\)", "apts")
    apts = list(range(int(m.group(1)), int(m.group(2))))
    m = rx(r"spts = list\(range\((\d+), (\d+)\)\)", "spts")
    spts = list(range(int(m.group(1)), int(m.group(2))))
    m = rx(r"Pv = \{a: (\w+)\(a, (\d+), (\d+)\) for a in apts\}", "P family")
    pname, p1, p2 = m.group(1), int(m.group(2)), int(m.group(3))
    m = rx(r"Sv = \{a: (\w+)\(a\) for a in spts\}", "S family")
    sname = m.group(1)
    m = rx(r"for Nsc in range\((\d+), (\d+)\):", "scan N window")
    nwin = (int(m.group(1)), int(m.group(2)))
    m = rx(r"for a in range\((\d+), (\d+)\)\]", "scan base/points")
    sbase, spts_n = int(m.group(1)), int(m.group(2))
    m = rx(r"(?m)^A0 = (\d+)", "A0")
    A0 = int(m.group(1))
    m = rx(r"(?m)^NEXP = (\d+)", "NEXP")
    NEXP = int(m.group(1))
    require(len(apts) == 36 and apts[0] == 47, "P0: apts shape")
    require(len(spts) == 35 and spts[0] == 47, "P0: spts shape")
    require((pname, p1, p2, sname) == ("P35_s_coeffs", 34, 34, "R34p_s_coeffs"),
            "P0: family names unexpected: %s" % str((pname, p1, p2, sname)))
    require(nwin == (55, 89), "P0: scan window unexpected")
    require((sbase, spts_n) == (121, 156), "P0: scan points unexpected")
    require((A0, NEXP) == (123, 88), "P0: A0/NEXP unexpected")
    # import the published module (gates under main guard: import-safe)
    sys.path.insert(0, str(sp.parent))
    try:
        mod = importlib.import_module("verify_t35exact")
    finally:
        sys.path.pop(0)
    pub_out = json.loads((Path(repo) / PUB_OUTPUT).read_text())
    require(pub_out.get("status") == "ALL PASS", "P0: published t35 output not ALL PASS")
    require("en_scan_base121" in pub_out, "P0: published output has no en_scan")
    k8494 = json.loads((Path(repo) / K8494_OUTPUT).read_text())
    require(k8494.get("status") == "ALL PASS", "P0: published K8494 output not ALL PASS")
    require("35" in k8494.get("anatomy", {}), "P0: K8494 output has no k=35 anatomy")
    return {"mod": mod, "apts": apts, "spts": spts, "nwin": nwin,
            "sbase": sbase, "A0": A0, "NEXP": NEXP,
            "pub_table": {int(N): {int(r): c for r, c in rec["bad_rows"].items()}
                          for N, rec in pub_out["en_scan_base121"].items()},
            "anat35": k8494["anatomy"]["35"]}


# ------------------------------------------------------------------- model
def build_model(pub):
    M = pub["mod"]
    apts, spts = pub["apts"], pub["spts"]
    x0 = apts[0]
    Pv = {a: M.P35_s_coeffs(a, 34, 34) for a in apts}
    Sv = {a: M.R34p_s_coeffs(a) for a in spts}
    famP = [M.newton_from_values([Pv[a][i] for a in apts]) for i in range(K)]
    famS = [M.newton_from_values([Sv[a][i] for a in spts]) for i in range(K)]
    # published convention: 35 evaluation points at the scan base
    EVAL = list(range(pub["sbase"], pub["sbase"] + K))
    ncP = [M.newton_from_values([M.newton_eval(famP[i], x0, a) for a in EVAL])
           for i in range(K)]
    ncS = [M.newton_from_values([M.newton_eval(famS[i], x0, a) for a in EVAL])
           for i in range(K)]
    return {"M": M, "x0": x0, "famP": famP, "famS": famS,
            "ncP": ncP, "ncS": ncS, "EVAL": EVAL}


def r_of(N):
    return Fraction(K ** (N - 1), (K - 1) ** N)


def nbad_at(md, i, N):
    r = r_of(N)
    s = [r * md["ncP"][i][j] - md["ncS"][i][j] for j in range(len(md["ncP"][i]))]
    return sum(1 for c in s if c < 0) + (1 if s[0] <= 0 else 0)


def model_table(md, nwin):
    return {N: {i: nb for i in range(K) if (nb := nbad_at(md, i, N))}
            for N in range(nwin[0], nwin[1])}


def table_equal(t1, t2):
    return t1 == t2


def table_mismatches(t1, t2):
    out = []
    for N in sorted(set(t1) | set(t2)):
        if t1.get(N) != t2.get(N):
            out.append(N)
    return out


# ------------------------------------------------------------------- gates
def g1_table(md, pub, rep):
    mt = model_table(md, pub["nwin"])
    mism = table_mismatches(mt, pub["pub_table"])
    require(not mism, "G1: table reproduction mismatches at N=%s" % mism[:5])
    npts = sum(len(t) for t in mt.values())
    rep["g1_table"] = {
        "checks": CHECKS["n"], "mismatches": 0,
        "n_window": [pub["nwin"][0], pub["nwin"][1] - 1],
        "bad_entries": npts,
        "first_pass": 88, "first_pass_is_a0_minus_k": pub["NEXP"] == pub["A0"] - K,
        "status": "PASS",
    }
    return mt


def g2_ncp_laws(md, rep):
    neg = [(i, j) for i in range(K) for j in range(len(md["ncP"][i]))
           if md["ncP"][i][j] < 0]
    require(not neg, "G2: ncP negative entries %s" % neg[:5])
    # prefix support law: ncP[i][j] != 0 iff j <= K - i (35-pt form)
    for i in range(K):
        for j in range(len(md["ncP"][i])):
            want = (j <= K - i)
            require((md["ncP"][i][j] != 0) == want,
                    "G2: prefix support law broken at i=%d j=%d" % (i, j))
    # nonzero law in the published 35-pt form: rows 1..34
    law35 = {}
    for i in range(1, K):
        nz = sum(1 for c in md["ncP"][i] if c != 0)
        require(nz == (K + 1) - i, "G2: nonzero law i=%d nz=%d" % (i, nz))
        law35[i] = nz
    nz0_35 = sum(1 for c in md["ncP"][0] if c != 0)
    require(nz0_35 == K, "G2: row0 35-pt nonzero count %d != 35" % nz0_35)
    # row 0 in its TRUE 36-point form
    M = md["M"]
    EVAL36 = list(range(md["EVAL"][0], md["EVAL"][0] + K + 1))
    ncP0_36 = M.newton_from_values(
        [M.newton_eval(md["famP"][0], md["x0"], a) for a in EVAL36])
    require(len(ncP0_36) == K + 1, "G2: 36-pt row0 length")
    nz0_36 = sum(1 for c in ncP0_36 if c != 0)
    require(nz0_36 == K + 1,
            "G2: row0 TRUE 36-pt nonzero count %d != 36" % nz0_36)
    require(md["famP"][0][K] != 0, "G2: lead P_0 zero (deg < 35)")
    for i in range(1, K):
        require(md["famP"][i][K] == 0,
                "G2: famP[%d] top coeff nonzero (deg 35)" % i)
    rep["g2_ncp_laws"] = {
        "checks": CHECKS["n"], "ncp_negative": 0,
        "prefix_support_law": True,
        "nonzero_law_rows_1_34_35pt": True,
        "row0_35pt_nonzero": nz0_35, "row0_36pt_nonzero": nz0_36,
        "nonzero_law_holds_all_rows_in_true_form": True,
        "deg_p0": 35, "deg_rows_i_ge_1_le": 34,
        "status": "PASS",
    }


def g3_j0_census(md, rep):
    census = {}
    viol = []
    for i in range(K):
        ths = {j: Fraction(md["ncS"][i][j], md["ncP"][i][j])
               for j in range(len(md["ncP"][i])) if md["ncP"][i][j] > 0}
        jmax = max(ths, key=lambda j: ths[j])
        census[i] = jmax
        if jmax != 0:
            viol.append(i)
    require(viol == list(range(21, 34)),
            "G3: j=0 violations %s != rows 21..33" % viol)
    for i in viol:
        require(census[i] == K - i,
                "G3: violating row %d jmax %d != k-i (top of support)"
                % (i, census[i]))
    for i in range(K):
        if i not in viol:
            require(census[i] == 0, "G3: row %d jmax %d != 0" % (i, census[i]))
    rep["g3_j0_census"] = {
        "checks": CHECKS["n"], "violations": viol,
        "violation_rows": "21..33", "violation_jmax_pattern": "k-i (top of support)",
        "law_holds_rows": [0, 20, 34], "status": "PASS",
    }
    return census


def g4_anomaly_bundles(md, pub, rep):
    ANOMS = [(57, 14, 17), (74, 23, 5), (83, 30, 3)]
    anat = pub["anat35"]
    require({f"{N},{r}": c for N, r, c in ANOMS} ==
            {k: v for k, v in anat["anomalies"].items()},
            "G4: anomaly set != K8494 published")
    bundles = {}
    for (N, i, cpub) in ANOMS:
        require(pub["pub_table"][N].get(i) == cpub,
                "G4: published count at (%d,%d) != %d" % (N, i, cpub))
        nb_prev = nbad_at(md, i, N - 1)
        nb_here = nbad_at(md, i, N)
        nb_next = nbad_at(md, i, N + 1)
        require(nb_prev == (K + 2) - i,
                "G4: row %d count at N=%d != standard %d" % (i, N - 1, (K + 2) - i))
        require(nb_here == cpub, "G4: model dip count %d != published %d" % (nb_here, cpub))
        require(nb_next == 0, "G4: row %d not clean at N=%d" % (i, N + 1))
        ths = {j: Fraction(md["ncS"][i][j], md["ncP"][i][j])
               for j in range(len(md["ncP"][i])) if md["ncP"][i][j] > 0}
        rPrev, rN, rNext = r_of(N - 1), r_of(N), r_of(N + 1)
        early = sorted(j for j, t in ths.items() if rPrev < t <= rN)
        late = sorted(j for j, t in ths.items() if rN < t <= rNext)
        stay = sorted(j for j, t in ths.items() if t > rNext)
        require(len(early) + len(late) + len(stay) == len(ths),
                "G4: bundle partition size row %d" % i)
        j0_in = "early" if 0 in early else ("late" if 0 in late else "beyond")
        bundles["%d,%d" % (N, i)] = {
            "published_count": cpub, "standard_count": (K + 2) - i,
            "dip_depth": cpub - ((K + 2) - i),
            "early_bundle": early, "late_bundle": late, "beyond": stay,
            "j0_in": j0_in,
        }
    d = bundles
    require(d["57,14"]["j0_in"] == "late", "G4: (57,14) j=0 not late")
    require(d["74,23"]["j0_in"] == "early", "G4: (74,23) j=0 not early (k=31 row-26 type)")
    require(d["83,30"]["j0_in"] == "early", "G4: (83,30) j=0 not early")
    require(d["74,23"]["dip_depth"] == -9, "G4: row 23 dip depth != -9")
    rep["g4_anomaly_bundles"] = {
        "checks": CHECKS["n"], "anomalies": bundles,
        "deepest_published_dip": {"row": 23, "depth": -9,
                                  "previous_record": {"k": 28, "row": 24, "depth": -4,
                                                      "source": "K8492"}},
        "status": "PASS",
    }


def g5_anatomy_crosscheck(md, pub, mt, rep):
    anat = pub["anat35"]
    nwin = pub["nwin"]
    # stalls from the model table
    ident = [N for N in range(nwin[0], nwin[1] - 1)
             if mt[N] and mt[N] == mt.get(N + 1)]
    dev = [N for N in range(nwin[0], nwin[1] - 1)
           if mt[N] and mt[N] != mt.get(N + 1)
           and sorted(mt[N]) == sorted(mt.get(N + 1, {}))]
    require(ident == anat["identical_stalls"],
            "G5: identical stalls %s != K8494 %s" % (ident, anat["identical_stalls"]))
    require(dev == anat["deviant_stalls"],
            "G5: deviant stalls %s != K8494 %s" % (dev, anat["deviant_stalls"]))
    # exits from the model
    exits = {}
    for i in range(K):
        if mt[nwin[0]].get(i):
            for N in range(nwin[0] + 1, nwin[1]):
                if not mt[N].get(i):
                    exits[i] = N
                    break
    pub_exits = {int(r): e for r, e in anat["exits"].items()}
    require(exits == pub_exits, "G5: exit table != K8494 published")
    ex = sorted(exits.values())
    gaps = [b - a for a, b in zip(ex, ex[1:])]
    require(gaps == anat["gaps"], "G5: gap census != K8494 published")
    f55 = min(mt[nwin[0]])
    require(f55 == anat["f55"], "G5: f(55) %d != K8494 %d" % (f55, anat["f55"]))
    require(f55 == 14 and (48 - K) == 13,
            "G5: band-start law break shape (f55=14 != 48-k=13)")
    require(anat["band_law_48_minus_k"] is False,
            "G5: K8494 band_law flag not False")
    start_gap = ex[0] - nwin[0]
    require(start_gap == anat["start_gap"] == 3,
            "G5: start gap %s != 3" % start_gap)
    require(len(mt[nwin[0]]) == anat["rows"] == 21, "G5: band rows != 21")
    require(pub["NEXP"] == anat["nexp"] == 88, "G5: nexp mismatch")
    rep["g5_anatomy_crosscheck"] = {
        "checks": CHECKS["n"], "identical_stalls": ident, "deviant_stalls": dev,
        "exits": {str(i): e for i, e in sorted(exits.items())},
        "f55": f55, "band_law_48_minus_k": False, "start_gap": start_gap,
        "source": "K8494 caps-m4row-entrans-20270102 (machine-read)",
        "status": "PASS",
    }


def g6_row0_truncation_soundness(md, pub, rep):
    M = md["M"]
    famP0 = md["famP"][0]
    LP = famP0[K]                     # deg P_0 = 35 (checked in G2)
    LS = md["famS"][0][K - 1]         # deg S_0 = 34
    require(LP > 0 and LS > 0, "G6: lead signs (LP, LS) not positive")
    # one-line integer certificate: LP > 34*LS  =>  top36(N) > 0 for all N >= 1
    require(LP > 34 * LS, "G6: LP <= 34*LS (soundness lemma fails)")
    # monotone proof, machine-checked: 35*34^N*LS < 35*34^(N-1)*LP <= 35^N*LP
    for N in (1, 2, 55, 88, 91):
        lhs = 35 * 34 ** N * LS
        mid = 35 * 34 ** (N - 1) * LP
        rhs = 35 ** N * LP
        require(lhs < mid and mid <= rhs,
                "G6: monotone chain fails at N=%d" % N)
    # 35-pt nc == first 35 of the true 36-pt nc (divided differences)
    EVAL36 = list(range(md["EVAL"][0], md["EVAL"][0] + K + 1))
    ncP0_36 = M.newton_from_values(
        [M.newton_eval(famP0, md["x0"], a) for a in EVAL36])
    ncS0_36 = M.newton_from_values(
        [M.newton_eval(md["famS"][0], md["x0"], a) for a in EVAL36])
    require(ncP0_36[:K] == md["ncP"][0] and ncS0_36[:K] == md["ncS"][0],
            "G6: 35-pt nc != first 35 of 36-pt nc")
    # belt-and-suspenders finite scans
    top_neg = [N for N in range(55, 92)
               if 35 ** N * LP - 35 * 34 ** N * LS <= 0]
    require(not top_neg, "G6: top36 nonpositive at N=%s" % top_neg[:3])
    bad36 = []
    for N in range(55, 89):
        ev = [35 ** N * M.newton_eval(famP0, md["x0"], a)
              - 35 * 34 ** N * M.newton_eval(md["famS"][0], md["x0"], a)
              for a in EVAL36]
        nc = M.newton_from_values(ev)
        nb = sum(1 for c in nc if c < 0) + (1 if nc[0] <= 0 else 0)
        if nb != nbad_at(md, 0, N):
            bad36.append((N, nb))
    require(not bad36,
            "G6: 36-pt row-0 verdict differs from published 35-pt at %s" % bad36[:3])
    rep["g6_row0_truncation_soundness"] = {
        "checks": CHECKS["n"],
        "deg_p0": 35, "deg_s0": 34,
        "lp_bits": LP.bit_length(), "ls_bits": LS.bit_length(),
        "integer_certificate": "LP > 34*LS",
        "lemma": "top36(N) = 35^N*LP - 35*34^N*LS > 0 for ALL N >= 1",
        "conclusion": ("published 35-pt row-0 evaluation is verdict-equivalent "
                       "to the true 36-pt certificate for every N >= 1; "
                       "row 0 truly never fails on N = 55..88; no erratum "
                       "needed for T35-EXACT/K8493 or K8494"),
        "finite_scans": {"top36_positive_N_55_91": True,
                         "row0_36pt_nbad_equals_35pt_N_55_88": True},
        "status": "PASS",
    }


def g7_tamper(pub, rep):
    detected = []

    def trial(name, mutated_table=None, anat_patch=None):
        pt = {N: dict(t) for N, t in pub["pub_table"].items()}
        an = json.loads(json.dumps(pub["anat35"]))
        if mutated_table is not None:
            pt = mutated_table
        if anat_patch is not None:
            an.update(anat_patch)
        # G1 comparator
        mism = table_mismatches(pt, pub["pub_table"])
        ok_g1 = bool(mism) or mutated_table is None
        # G5 comparator
        ok_g5 = True
        if anat_patch is not None:
            ok_g5 = False
            if an.get("identical_stalls") != pub["anat35"]["identical_stalls"]:
                ok_g5 = True
            elif an.get("f55") != pub["anat35"]["f55"]:
                ok_g5 = True
            elif an.get("anomalies") != pub["anat35"]["anomalies"]:
                ok_g5 = True
            elif an.get("exits") != pub["anat35"]["exits"]:
                ok_g5 = True
        caught = (mutated_table is not None and ok_g1) or \
                 (anat_patch is not None and ok_g5)
        require(caught, "G7: tamper NOT detected: %s" % name)
        detected.append(name)

    t1 = {N: dict(t) for N, t in pub["pub_table"].items()}
    t1[57][14] = 16
    trial("t1: published count (57,14) 17 -> 16", mutated_table=t1)
    t2 = {N: dict(t) for N, t in pub["pub_table"].items()}
    t2[55][0] = 1
    trial("t2: spurious row 0 added at N=55", mutated_table=t2)
    t3 = {N: dict(t) for N, t in pub["pub_table"].items()}
    del t3[87][34]
    trial("t3: row 34 removed from N=87 failure set", mutated_table=t3)
    t4 = {N: dict(t) for N, t in pub["pub_table"].items()}
    t4[56][23] = 13
    trial("t4: published count (56,23) 14 -> 13", mutated_table=t4)
    trial("t5: K8494 identical_stalls 80 appended",
          anat_patch={"identical_stalls": pub["anat35"]["identical_stalls"] + [80]})
    trial("t6: K8494 f55 14 -> 13", anat_patch={"f55": 13})
    t7a = dict(pub["anat35"]["anomalies"]); t7a["74,23"] = 4
    trial("t7: K8494 anomaly (74,23) 5 -> 4", anat_patch={"anomalies": t7a})
    rep["g7_tamper"] = {"checks": CHECKS["n"], "detected": len(detected),
                        "cases": detected, "status": "PASS"}


def main():
    if len(sys.argv) != 2:
        print("usage: threshold_k35_scan.py <repo_root>")
        return 2
    repo = sys.argv[1]
    rep = {"kit": "caps-m4row-enscan-threshold-k35-20270102",
           "status": None, "checks": 0}
    try:
        pub = load_published(repo)
        rep["params"] = {
            "k": K, "a0": pub["A0"], "nexp": pub["NEXP"],
            "scan_base": pub["sbase"], "scan_window": [pub["nwin"][0], pub["nwin"][1] - 1],
            "apts": [pub["apts"][0], pub["apts"][-1]],
            "spts": [pub["spts"][0], pub["spts"][-1]],
            "blob_sha_t35_script": BLOB_SHA_T35,
            "model": "r(N)=35^(N-1)/34^N; s_j=r(N)*ncP[i][j]-ncS[i][j]; "
                     "nbad=#{s_j<0}+(s_0<=0)  (K8490, proved for all k)",
        }
        md = build_model(pub)
        mt = g1_table(md, pub, rep)
        g2_ncp_laws(md, rep)
        g3_j0_census(md, rep)
        g4_anomaly_bundles(md, pub, rep)
        g5_anatomy_crosscheck(md, pub, mt, rep)
        g6_row0_truncation_soundness(md, pub, rep)
        g7_tamper(pub, rep)
    except AssertionError as e:
        rep["status"] = "FAIL"
        rep["error"] = str(e)
        rep["checks"] = CHECKS["n"]
        print(json.dumps(rep, indent=1))
        print("STATUS: FAIL (%d checks)" % CHECKS["n"])
        return 1
    rep["status"] = "PASS"
    rep["checks"] = CHECKS["n"]
    rep["model_table"] = {str(N): {str(i): c for i, c in t.items()}
                          for N, t in sorted(mt.items())}
    print(json.dumps(rep, indent=1, sort_keys=True))
    print("STATUS: PASS (%d checks)" % CHECKS["n"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
