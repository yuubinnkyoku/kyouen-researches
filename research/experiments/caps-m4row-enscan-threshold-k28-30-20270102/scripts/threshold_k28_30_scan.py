#!/usr/bin/env python3
"""E_N en-scan threshold-model verification for the published kits k=28, 29, 30.

Completes the threshold-model verification of K8491 (k=31..34) down to the
three remaining published en_scan kits, so that every published en_scan table
(k=28..34) is reproduced from the threshold model of K8490:

    scaled Newton coefficients of E_i^N at base a0(k)-2 are
        s_j(N) = r(N) * ncP[i][j] - ncS[i][j],   r(N) = k^(N-1)/(k-1)^N,
    row i fails at N iff any s_j < 0; kit count rule
        nbad = #{j: s_j < 0} + (1 if s_0 <= 0).

famP/famS are reconstructed from the PUBLISHED kit modules with the kit's own
g4 construction parameters (apts/spts/P*/R*p functions), loaded via importlib
(the published verify scripts are import-safe: all gates run under a main
guard).  All arithmetic is exact (fractions.Fraction).  Fail-closed: any
mismatch with a published en_scan table, or any failed structural check,
exits non-zero.

Usage:
    python3 threshold_k28_30_scan.py <repo_root>
        (default repo_root = '..' relative to this script's parent)

Writes output/threshold_k28_30_report.json next to this script's parent.
"""
import importlib.util
import json
import os
import sys
from fractions import Fraction

# Published kit dirs (relative to repo root) and their g4 construction
# parameters, machine-read from the published verify_t{k}exact.py sources.
KITS = [
    dict(k=28, kit_dir="research/experiments/caps-m4row-t28exact-20270102",
         base=90, a0=92, nexp=64,
         apts=list(range(40, 69)), spts=list(range(40, 68)),
         pname="P28_s_coeffs", pargs=(27, 27), sname="R27p_s_coeffs"),
    dict(k=29, kit_dir="research/experiments/caps-m4row-t29exact-20270102",
         base=94, a0=96, nexp=67,
         apts=list(range(41, 71)), spts=list(range(41, 70)),
         pname="P29_s_coeffs", pargs=(28, 28), sname="R28p_s_coeffs"),
    dict(k=30, kit_dir="research/experiments/caps-m4row-t30exact-20270102",
         base=99, a0=101, nexp=71,
         apts=list(range(42, 73)), spts=list(range(42, 72)),
         pname="P30_s_coeffs", pargs=(29, 29), sname="R29p_s_coeffs"),
]

EXPECTED = {
    28: dict(stalls=[], j0_exc_rows=[20, 21, 22, 23, 24, 25, 26],
             stair_anom={"60": {"24": 2}, "61": {"25": 3}}),
    29: dict(stalls=[[56, 57], [60, 61], [67, 68]],
             j0_exc_rows=[19, 20, 21, 22, 23, 24, 25, 26, 27],
             stair_anom={}),
    30: dict(stalls=[[55, 56], [58, 59], [62, 63], [69, 70]],
             j0_exc_rows=[19, 20, 21, 22, 23, 24, 25, 26, 27, 28],
             stair_anom={}),
}


def load_module(path):
    spec = importlib.util.spec_from_file_location("kitmod_%d" % abs(hash(path)), path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def F(x):
    return x if isinstance(x, Fraction) else Fraction(x)


def analyze(repo_root, kit, checks):
    k = kit["k"]
    script = os.path.join(repo_root, kit["kit_dir"], "scripts", "verify_t%dexact.py" % k)
    outjson = os.path.join(repo_root, kit["kit_dir"], "output", "t%d_verification.json" % k)
    m = load_module(script)
    apts, spts = kit["apts"], kit["spts"]
    Pfn = getattr(m, kit["pname"])
    Sfn = getattr(m, kit["sname"])
    Pv = {a: Pfn(a, *kit["pargs"]) for a in apts}
    Sv = {a: Sfn(a) for a in spts}
    famP = [m.newton_from_values([F(Pv[a][i]) for a in apts]) for i in range(k)]
    famS = [m.newton_from_values([F(Sv[a][i]) for a in spts]) for i in range(k)]
    base = kit["base"]
    ncP, ncS = [], []
    for i in range(k):
        ncP.append([F(c) for c in m.newton_from_values(
            [m.newton_eval(famP[i], apts[0], a) for a in range(base, base + k + 1)])])
        ncS.append([F(c) for c in m.newton_from_values(
            [m.newton_eval(famS[i], spts[0], a) for a in range(base, base + k + 1)])])
    thr = [[(ncS[i][j] / ncP[i][j] if ncP[i][j] != 0 else None) for j in range(k + 1)]
           for i in range(k)]

    def r(N):
        return Fraction(k ** (N - 1), (k - 1) ** N)

    def pred_bad(N):
        bad = {}
        for i in range(k):
            cnt = 0
            for j in range(k + 1):
                s = (-ncS[i][j] if ncP[i][j] == 0
                     else r(N) * ncP[i][j] - ncS[i][j])
                if s < 0:
                    cnt += 1
            s0 = (-ncS[i][0] if ncP[i][0] == 0 else r(N) * ncP[i][0] - ncS[i][0])
            if s0 <= 0:
                cnt += 1
            if cnt:
                bad[i] = cnt
        return bad

    published = json.load(open(outjson))["en_scan_base%d" % base]
    pub_Ns = sorted(int(N) for N in published.keys())
    nlo, nhi = pub_Ns[0], pub_Ns[-1]
    mismatches = []
    allpass_first = None
    for N in pub_Ns:
        pb = pred_bad(N)
        pub_entry = published[str(N)]
        pub_bad = {int(i): c for i, c in pub_entry["bad_rows"].items()}
        ok_pass = (len(pb) == 0) == bool(pub_entry["all_rows_pass"])
        if pb != pub_bad or not ok_pass:
            mismatches.append([N, "table mismatch",
                               {"pred": {str(i): c for i, c in pb.items()},
                                "pub": pub_entry["bad_rows"]}])
        checks[0] += 1 + len(pub_bad) + 1
        if len(pb) == 0 and allpass_first is None:
            allpass_first = N
    ncP_nonneg = all(c >= 0 for i in range(k) for c in ncP[i])
    nonzero_law = all(sum(1 for c in ncP[i] if c != 0) == (k + 1) - i
                       for i in range(k))
    j0_exc = sorted({i for N in pub_Ns for i in pred_bad(N)
                     if any(t is not None for t in thr[i]) and thr[i][0] is not None
                     and thr[i][0] != max(t for t in thr[i] if t is not None)})
    stalls = []
    prev = None
    for N in pub_Ns:
        pb = pred_bad(N)
        if prev is not None and pb == prev[1]:
            stalls.append([N - 1, N])
        prev = (N, pb)
    exit_ok = all(not any(thr[i][j] is not None and r(N) < thr[i][j] <= r(N2)
                          for i in range(k) for j in range(k + 1))
                  for (N, N2) in stalls)
    nonstall_ok = all(any(thr[i][j] is not None and r(N) < thr[i][j] <= r(N + 1)
                          for i in range(k) for j in range(k + 1))
                      for N in pub_Ns[:-1] if pred_bad(N) != pred_bad(N + 1))
    stair_anom = {}
    for N in pub_Ns:
        for i, c in pred_bad(N).items():
            if c != (k + 2) - i:
                stair_anom.setdefault(str(N), {})[str(i)] = c
    band = pred_bad(nlo)
    band_ok = bool(band) and min(band) == 48 - k and max(band) == k - 1
    first_pass_ok = allpass_first == kit["nexp"]
    checks[0] += 8
    # cross-check against the recorded expectations (fail-closed on drift)
    exp = EXPECTED[k]
    hard_ok = (mismatches == [] and ncP_nonneg and nonzero_law and exit_ok
               and nonstall_ok and first_pass_ok and band_ok
               and stalls == exp["stalls"] and j0_exc == exp["j0_exc_rows"]
               and stair_anom == exp["stair_anom"])
    pred_table = {str(N): {str(i): c for i, c in pred_bad(N).items()} for N in pub_Ns}
    return {
        "k": k, "a0": kit["a0"], "nexp": kit["nexp"], "base": base,
        "published_scan_range": [nlo, nhi],
        "mismatches": mismatches,
        "table_reproduced_EXACT": mismatches == [],
        "first_all_pass_N": allpass_first,
        "first_pass_equals_nexp": first_pass_ok,
        "ncP_all_nonneg": ncP_nonneg,
        "nonzero_law_kp1_minus_i": nonzero_law,
        "j0_rowmax_exception_rows": j0_exc,
        "stalls": stalls,
        "n_stalls": len(stalls),
        "stall_equals_missing_exit": exit_ok,
        "nonstall_has_exit": nonstall_ok,
        "staircase_anomalies": stair_anom,
        "band_Nlo_rows": [min(band), max(band)] if band else None,
        "band_matches_48k_to_k1": band_ok,
        "pred_table": pred_table,
        "ALL_CHECKS_PASS": hard_ok,
    }


def main():
    repo_root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")
    checks = [0]
    results = []
    ok_all = True
    for kit in KITS:
        res = analyze(repo_root, kit, checks)
        results.append(res)
        ok_all = ok_all and res["ALL_CHECKS_PASS"]
        print("k=%d: EXACT=%s stalls=%d j0_exc=%s stair_anom=%s ALL_PASS=%s" % (
            res["k"], res["table_reproduced_EXACT"], res["n_stalls"],
            res["j0_rowmax_exception_rows"], res["staircase_anomalies"],
            res["ALL_CHECKS_PASS"]), flush=True)
    outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "threshold_k28_30_report.json"), "w") as f:
        json.dump({"status": "PASS" if ok_all else "FAIL",
                   "checks": checks[0], "results": results}, f, indent=1, default=str)
    print("status=%s checks=%d" % ("PASS" if ok_all else "FAIL", checks[0]), flush=True)
    sys.exit(0 if ok_all else 1)


if __name__ == "__main__":
    main()
