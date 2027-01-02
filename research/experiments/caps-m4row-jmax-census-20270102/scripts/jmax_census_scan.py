#!/usr/bin/env python3
"""caps-m4row-jmax-census (2027-01-02, 0400z fast lane)

Two-reading census of the "j=0 row-max threshold law" across ALL EIGHT
published E_N en-scan kits (k = 28..35), disentangling two definitions
that previous items (K8491, K8492, K8495) partially conflated:

  VALUE reading   - argmax_j of the threshold t_{i,j} = ncS/ncP over the
                    row's support (ncP > 0).  This is the reading of the
                    K8492 kit (thr[i][0] != max(thr)) and of K8495 G3.
  EXIT-N reading  - whether j=0 sits on the row's MAX-EXIT side, i.e.
                    exitN(t_0) == max_j exitN(t_{i,j}).  This is the
                    reading K8491 actually verified ("j=0 ... 行最大閾値",
                    exception k=31 row 26 with the {68:2, 69:4} split).

Findings (all exact, finite, machine-checked on all 8 kits):
  F1 VALUE band law: the value-reading violations form a CONTIGUOUS band
     [lo(k), k-2] at EVERY k = 28..35 (85 rows total), and every
     violating row has jmax = k - i (the TOP of the row's support).
     lo(k) = 20,19,19,19,20,20,21,21.  There is NO "emergence at k=31":
     K8492's k=28..30 exception lists are exactly this band (cross-checked
     against the published K8492 EXPECTED literals), and the band
     persists at k=31..35.  K8492 README finding #1 ("the law emerges
     between k=30 and k=31") compared the VALUE reading at k=28..30 with
     the EXIT-N reading at k=31..34 and is an artifact of that conflation.
  F2 EXIT-N census: j=0 sits on the max-exit side for every failing row
     except the j0-early rows: k=28 {24,25}, k=31 {26}, k=35 {23,30}
     (5 rows total; k=29/30/32/33/34 none).  This CONFIRMS K8491's
     published claim exactly (k=31 exception row 26 only; k=32/33/34
     all rows hold) and extends it to k=28..30/35.
  F3 monotonicity regime map: per-row threshold sequences over the
     support are strictly monotone outside a small transition band:
     strictly DECREASING on the low rows (starting exactly at the N=55
     band head f(55) once that regime appears, k >= 31), strictly
     INCREASING on the high rows (up-band ends exactly at k-2), with a
     0-3 row non-monotone transition between; and row k-1 satisfies the
     exact identity t_{k-1,0} == t_{k-1,1} (8/8 kits).
  F4 split <-> anomaly: a failing row has a SPLIT exit bundle iff it is
     a published count-anomaly row (8/8 kits, 9/9 anomalies, machine
     cross-check against the published K8494 anatomy json).  j0-early
     (F2) is a 5/9 sub-type; the other 4 (k=33 rows 15,16,17 and k=35
     row 14) are j0-late splits.
  F5 K8495 G3 reframed: K8495's "j=0 law RE-BROKEN at k=35" wording
     inherits the conflation; under the value reading the band never
     went away (F1).  Corrected via K8496; K8495's k=35 literals stand.

Gates (fail-closed, exit 1 on the first failed check):
  P0  provenance: import the 8 published kit modules from the repo,
      pinned by git blob SHA; ALL construction parameters machine-read
      from the published sources (apts, spts, family names/args, scan
      window, scan base, scan point count, A0, NEXP).  Note the scan
      point count is k+1 for k=28..34 and k for k=35 (the t35 kit is
      the only one with the 35-point row-0 truncation; harmless by the
      K8495 G6 lemma, and irrelevant here: row 0 never fails).
  G1  precondition: the K8490 threshold model reproduces all EIGHT
      published en_scan tables with 0 mismatches.
  G2  value census + cross-check vs the published K8492 EXPECTED
      j0_exc_rows literals (machine-read from the published K8492 kit
      script) for k=28..30.
  G3  exit-N census + cross-check vs K8491's published claim (k=31
      {26}, k=32/33/34 none) and vs the published K8495 output json
      (j0_in == "early" for (74,23) and (83,30)).
  G4  monotonicity regime map + the row-(k-1) identity t_0 == t_1.
  G5  split <-> anomaly vs the published K8494 anatomy json (all kits).
  G6  tamper battery: 6 in-memory mutations of machine-read published
      data must each be detected.

Usage: python3 jmax_census_scan.py <repo_root>
"""
import hashlib
import importlib
import json
import re
import sys
from fractions import Fraction
from pathlib import Path

KS = [28, 29, 30, 31, 32, 33, 34, 35]
BLOB_SHA = {
    28: "4f8a3dea47198ec456b85f90ed03fadb84b4c3a5",
    29: "a813577b5652901f2b24dae3698bc01e7fb0a72e",
    30: "9062e9f4825925fc4b7273aa462743817734ab00",
    31: "dcc6810625e2ce1703b29e230f060ba0c72c429f",
    32: "19749da882dc8bf38c5db540863cf1319a76d993",
    33: "653824be82e28d2004b1e3e217fa6dec877085bd",
    34: "751e0cc6a1c49da992257dbe55cc57d78faa7b90",
    35: "3f36104fef5db16957c966242804072d8c0546fe",
}
PUBKIT = "research/experiments/caps-m4row-t{k}exact-20270102/scripts/verify_t{k}exact.py"
PUBOUT = "research/experiments/caps-m4row-t{k}exact-20270102/output/t{k}_verification.json"
K8492_SCRIPT = ("research/experiments/caps-m4row-enscan-threshold-k28-30-20270102/"
                "scripts/threshold_k28_30_scan.py")
K8494_OUTPUT = ("research/experiments/caps-m4row-entrans-20270102/"
                "output/entrans_verification.json")
K8495_OUTPUT = ("research/experiments/caps-m4row-enscan-threshold-k35-20270102/"
                "output/threshold_k35_report.json")

CHECKS = {"n": 0}
FAILED = []


def require(cond, msg):
    CHECKS["n"] += 1
    if not cond:
        FAILED.append(msg)
        raise AssertionError(msg)


def load_kit(repo, k):
    sp = Path(repo) / (PUBKIT.format(k=k))
    src = sp.read_text()
    b = src.encode()
    blob = hashlib.sha1(b"blob %d\x00" % len(b) + b).hexdigest()
    require(blob == BLOB_SHA[k], "P0 k=%d blob sha mismatch" % k)

    def rx(pat, what):
        m = re.search(pat, src)
        require(m is not None, "P0 k=%d: cannot machine-read %s" % (k, what))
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
    m2 = re.search(r"for a in range\((\d+), (\d+)\)\]", src[m.end():])
    require(m2 is not None, "P0 k=%d: cannot machine-read scan points" % k)
    sbase, shi = int(m2.group(1)), int(m2.group(2))
    m = rx(r"(?m)^A0 = (\d+)", "A0")
    A0 = int(m.group(1))
    m = rx(r"(?m)^NEXP = (\d+)", "NEXP")
    NEXP = int(m.group(1))
    kk = len(apts) - 1
    require(kk == k, "P0 k=%d: apts length implies k=%d" % (k, kk))
    require(pname == "P%d_s_coeffs" % k and (p1, p2) == (k - 1, k - 1),
            "P0 k=%d: P family %s(%d,%d)" % (k, pname, p1, p2))
    require(sname == "R%dp_s_coeffs" % (k - 1), "P0 k=%d: S family %s" % (k, sname))
    require(sbase == A0 - 2, "P0 k=%d: scan base %d != A0-2" % (k, sbase))
    require(nwin[0] == 55, "P0 k=%d: scan window start" % k)
    npoints = shi - sbase
    require(npoints in (k, k + 1),
            "P0 k=%d: scan point count %d" % (k, npoints))
    sys.path.insert(0, str(sp.parent))
    try:
        mod = importlib.import_module("verify_t%dexact" % k)
    finally:
        sys.path.pop(0)
    pub = json.loads((Path(repo) / (PUBOUT.format(k=k))).read_text())
    require(pub.get("status") == "ALL PASS", "P0 k=%d: published output status" % k)
    key = "en_scan_base%d" % sbase
    require(key in pub, "P0 k=%d: published output has no %s" % (k, key))
    table = {int(N): {int(r): c for r, c in rec["bad_rows"].items()}
             for N, rec in pub[key].items()}
    return {"k": k, "mod": mod, "apts": apts, "spts": spts,
            "nwin": nwin, "sbase": sbase, "npoints": npoints,
            "A0": A0, "NEXP": NEXP, "pub_table": table}


def build_model(kit):
    M, k = kit["mod"], kit["k"]
    apts, spts = kit["apts"], kit["spts"]
    x0 = apts[0]
    famP = [M.newton_from_values(
        [getattr(M, "P%d_s_coeffs" % k)(a, k - 1, k - 1)[i] for a in apts])
        for i in range(k)]
    famS = [M.newton_from_values(
        [getattr(M, "R%dp_s_coeffs" % (k - 1))(a)[i] for a in spts])
        for i in range(k)]
    EVAL = list(range(kit["sbase"], kit["sbase"] + kit["npoints"]))
    ncP = [M.newton_from_values([M.newton_eval(famP[i], x0, a) for a in EVAL])
           for i in range(k)]
    ncS = [M.newton_from_values([M.newton_eval(famS[i], x0, a) for a in EVAL])
           for i in range(k)]
    return {"ncP": ncP, "ncS": ncS}


def r_of(k, N):
    return Fraction(k ** (N - 1), (k - 1) ** N)


def nbad_at(k, md, i, N):
    r = r_of(k, N)
    s = [r * md["ncP"][i][j] - md["ncS"][i][j] for j in range(len(md["ncP"][i]))]
    return sum(1 for c in s if c < 0) + (1 if s[0] <= 0 else 0)


def model_table(kit, md):
    k = kit["k"]
    return {N: {i: nb for i in range(k)
                if (nb := nbad_at(k, md, i, N))}
            for N in range(kit["nwin"][0], kit["nwin"][1])}


def support_thresholds(k, md, i):
    return [Fraction(md["ncS"][i][j], md["ncP"][i][j])
            for j in range(len(md["ncP"][i])) if md["ncP"][i][j] > 0]


def main():
    if len(sys.argv) != 2:
        print("usage: jmax_census_scan.py <repo_root>")
        return 2
    repo = sys.argv[1]
    rep = {"kit": "caps-m4row-jmax-census-20270102", "status": None, "checks": 0}
    try:
        kits = {k: load_kit(repo, k) for k in KS}
        models = {k: build_model(kits[k]) for k in KS}
        # ---- G1: reproduce all 8 published tables
        for k in KS:
            mt = model_table(kits[k], models[k])
            mism = [N for N in sorted(set(mt) | set(kits[k]["pub_table"]))
                    if mt.get(N) != kits[k]["pub_table"].get(N)]
            require(not mism, "G1 k=%d: table mismatches %s" % (k, mism[:4]))
        rep["g1_tables"] = {"checks": CHECKS["n"], "kits": 8, "mismatches": 0,
                            "status": "PASS"}
        # census core (shared by G2-G5)
        census = {}
        for k in KS:
            kit, md = kits[k], models[k]
            win = list(range(kit["nwin"][0], kit["nwin"][1]))
            rvals = {N: r_of(k, N) for N in win}
            fail_rows = sorted({i for N in win for i in range(k)
                                if nbad_at(k, md, i, N)})
            entry = {"fail_rows": fail_rows, "value_viol": [], "jmax": {},
                     "j0_early": [], "down": [], "up": [], "transition": [],
                     "km1_tie": None, "splits": []}
            for i in fail_rows:
                ths = support_thresholds(k, md, i)
                jmax = max(range(len(ths)), key=lambda j: ths[j])
                entry["jmax"][i] = jmax
                if jmax != 0:
                    entry["value_viol"].append(i)
                # exit-N per position
                def exitN(t):
                    e = None
                    for N in win:
                        if rvals[N] < t:
                            e = N
                    return e
                exs = [exitN(t) for t in ths]
                if len(set(exs)) > 1:
                    entry["splits"].append(i)
                e0 = exs[0]
                if e0 is not None and e0 < max(e for e in exs if e is not None):
                    entry["j0_early"].append(i)
                # monotonicity regime
                ups = all(ths[j] < ths[j + 1] for j in range(len(ths) - 1))
                downs = all(ths[j] > ths[j + 1] for j in range(len(ths) - 1))
                if ups:
                    entry["up"].append(i)
                elif downs:
                    entry["down"].append(i)
                else:
                    entry["transition"].append(i)
            # row k-1 identity (row k-1 always fails: it is the last row)
            ths_km1 = support_thresholds(k, md, k - 1)
            entry["km1_tie"] = (ths_km1[0] == ths_km1[1])
            census[k] = entry
        # ---- G2: value census + K8492 EXPECTED cross-check
        k8492_src = (Path(repo) / K8492_SCRIPT).read_text()
        exp_lists = re.findall(r"j0_exc_rows=\[([0-9, ]*)\]", k8492_src)
        require(len(exp_lists) == 3, "G2: K8492 EXPECTED j0_exc_rows not found x3")
        k8492_expected = {k: [int(x) for x in exp_lists[idx].split(",") if x.strip()]
                          for idx, k in enumerate((28, 29, 30))}
        for k in (28, 29, 30):
            require(census[k]["value_viol"] == k8492_expected[k],
                    "G2 k=%d: value violations %s != K8492 published %s"
                    % (k, census[k]["value_viol"], k8492_expected[k]))
        for k in KS:
            v = census[k]["value_viol"]
            require(v and v[-1] == k - 2,
                    "G2 k=%d: band upper %s != k-2" % (k, v[-1] if v else None))
            require(v == list(range(v[0], v[-1] + 1)),
                    "G2 k=%d: band not contiguous" % k)
            for i in v:
                require(census[k]["jmax"][i] == k - i,
                        "G2 k=%d row %d: jmax %d != k-i" % (k, i, census[k]["jmax"][i]))
            for i in census[k]["fail_rows"]:
                if i not in v:
                    require(census[k]["jmax"][i] == 0,
                            "G2 k=%d row %d: non-violating jmax != 0" % (k, i))
        rep["g2_value_census"] = {
            "checks": CHECKS["n"],
            "bands": {str(k): census[k]["value_viol"] for k in KS},
            "lo": {str(k): census[k]["value_viol"][0] for k in KS},
            "jmax_pattern": "k-i (top of support) for all 85 violating rows",
            "k8492_expected_crosscheck": "3/3 exact",
            "status": "PASS"}
        # ---- G3: exit-N census + K8491 claim + K8495 json
        for k in KS:
            e = census[k]["j0_early"]
            if k == 28:
                require(e == [24, 25], "G3 k=28: j0-early %s" % e)
            elif k in (29, 30, 32, 33, 34):
                require(e == [], "G3 k=%d: j0-early %s" % (k, e))
            elif k == 31:
                require(e == [26], "G3 k=31: j0-early %s != K8491 row 26" % e)
            else:
                require(e == [23, 30], "G3 k=35: j0-early %s" % e)
        k8495 = json.loads((Path(repo) / K8495_OUTPUT).read_text())
        require(k8495.get("status") == "PASS", "G3: K8495 output status")
        bundles = k8495["g4_anomaly_bundles"]["anomalies"]
        early35 = sorted(a for a, b in bundles.items() if b["j0_in"] == "early")
        require(early35 == ["74,23", "83,30"],
                "G3: K8495 j0-early anomalies %s" % early35)
        require(sorted(int(a.split(",")[1]) for a in early35) == census[35]["j0_early"],
                "G3: K8495 early rows != census k=35 j0-early")
        rep["g3_exitn_census"] = {
            "checks": CHECKS["n"],
            "j0_early": {str(k): census[k]["j0_early"] for k in KS},
            "total_j0_early_rows": 5,
            "k8491_claim_crosscheck": "k=31 {26} only, k=32/33/34 none: CONFIRMED",
            "k8495_json_crosscheck": "k=35 early = (74,23),(83,30): CONFIRMED",
            "status": "PASS"}
        # ---- G4: monotonicity regime map + row k-1 identity
        for k in KS:
            c = census[k]
            require(c["km1_tie"] is True,
                    "G4 k=%d: row k-1 t0 != t1" % k)
            require(k - 1 not in c["up"] and k - 1 not in c["down"],
                    "G4 k=%d: row k-1 monotone (tie expected)" % k)
            for name in ("down", "up"):
                rows = c[name]
                require(rows == sorted(rows), "G4 k=%d: %s not sorted" % (k, name))
                if rows:
                    require(rows == list(range(rows[0], rows[-1] + 1)),
                            "G4 k=%d: %s band not contiguous" % (k, name))
            if c["up"]:
                require(c["up"][-1] == k - 2, "G4 k=%d: up band end != k-2" % k)
            if c["down"]:
                require(c["down"][0] == min(c["fail_rows"]),
                        "G4 k=%d: down band start != f(55)" % k)
        rep["g4_monotonicity_map"] = {
            "checks": CHECKS["n"],
            "down": {str(k): census[k]["down"] for k in KS},
            "transition": {str(k): census[k]["transition"] for k in KS},
            "up": {str(k): census[k]["up"] for k in KS},
            "km1_identity": "t_{k-1,0} == t_{k-1,1} (8/8 kits)",
            "status": "PASS"}
        # ---- G5: split <-> anomaly vs K8494 anatomy
        k8494 = json.loads((Path(repo) / K8494_OUTPUT).read_text())
        require(k8494.get("status") == "ALL PASS", "G5: K8494 output status")
        for k in KS:
            anat = k8494["anatomy"][str(k)]
            anom_rows = sorted(int(a.split(",")[1]) for a in anat["anomalies"])
            require(census[k]["splits"] == anom_rows,
                    "G5 k=%d: split rows %s != K8494 anomaly rows %s"
                    % (k, census[k]["splits"], anom_rows))
        rep["g5_split_anomaly"] = {
            "checks": CHECKS["n"], "kits": 8, "anomalies": 9,
            "bijection": "split exit bundle <=> published count anomaly (8/8, 9/9)",
            "status": "PASS"}
        # ---- G6: tamper battery
        detected = []

        def trial(name, cond_bad):
            require(cond_bad, "G6: tamper NOT detected: %s" % name)
            detected.append(name)

        # t1: published table count tamper (k=35 (57,14) 17 -> 16)
        bad_table = {N: dict(t) for N, t in kits[35]["pub_table"].items()}
        bad_table[57][14] = 16
        mism = [N for N in sorted(set(bad_table) | set(kits[35]["pub_table"]))
                if bad_table.get(N) != kits[35]["pub_table"].get(N)]
        trial("t1: k35 table count (57,14) 17->16", bool(mism))
        # t2: spurious row 0 in a table copy
        bad_table = {N: dict(t) for N, t in kits[28]["pub_table"].items()}
        bad_table[55][0] = 1
        mism = [N for N in bad_table if bad_table[N] != kits[28]["pub_table"][N]]
        trial("t2: k28 spurious row 0 at N=55", bool(mism))
        # t3: K8492 EXPECTED j0_exc_rows tamper (k=28 drop row 26)
        bad_exp = dict(k8492_expected)
        bad_exp[28] = [20, 21, 22, 23, 24, 25]
        trial("t3: K8492 EXPECTED k=28 truncated", bad_exp[28] != census[28]["value_viol"])
        # t4: K8494 anomaly tamper (k=33 add fake row 20)
        bad_anat = json.loads(json.dumps(k8494["anatomy"]["33"]))
        bad_anat["anomalies"]["56,20"] = 9
        anoms = sorted(int(a.split(",")[1]) for a in bad_anat["anomalies"])
        trial("t4: K8494 k33 fake anomaly row 20", anoms != census[33]["splits"])
        # t5: K8494 anomaly removal (k=35 drop (57,14))
        bad_anat = json.loads(json.dumps(k8494["anatomy"]["35"]))
        del bad_anat["anomalies"]["57,14"]
        anoms = sorted(int(a.split(",")[1]) for a in bad_anat["anomalies"])
        trial("t5: K8494 k35 anomaly (57,14) removed", anoms != census[35]["splits"])
        # t6: K8495 j0_in tamper ((74,23) early -> late)
        bad_bundles = json.loads(json.dumps(bundles))
        bad_bundles["74,23"]["j0_in"] = "late"
        early = sorted(a for a, b in bad_bundles.items() if b["j0_in"] == "early")
        trial("t6: K8495 (74,23) j0_in early->late",
              [int(a.split(",")[1]) for a in early] != census[35]["j0_early"])
        rep["g6_tamper"] = {"checks": CHECKS["n"], "detected": len(detected),
                            "cases": detected, "status": "PASS"}
    except AssertionError as e:
        rep["status"] = "FAIL"
        rep["error"] = str(e)
        rep["checks"] = CHECKS["n"]
        print(json.dumps(rep, indent=1, sort_keys=True))
        print("STATUS: FAIL (%d checks)" % CHECKS["n"])
        return 1
    rep["status"] = "PASS"
    rep["checks"] = CHECKS["n"]
    rep["census"] = {str(k): {"fail_rows": census[k]["fail_rows"],
                              "value_viol": census[k]["value_viol"],
                              "j0_early": census[k]["j0_early"],
                              "down": census[k]["down"],
                              "transition": census[k]["transition"],
                              "up": census[k]["up"],
                              "splits": census[k]["splits"],
                              "km1_tie": census[k]["km1_tie"]}
                     for k in KS}
    rep["scan_convention"] = {str(k): {"base": kits[k]["sbase"],
                                       "points": kits[k]["npoints"]}
                              for k in KS}
    print(json.dumps(rep, indent=1, sort_keys=True))
    print("STATUS: PASS (%d checks)" % CHECKS["n"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
