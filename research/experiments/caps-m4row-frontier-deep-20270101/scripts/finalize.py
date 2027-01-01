#!/usr/bin/env python3
"""Merge all FRONTIER-DEEP scan outputs into the final census JSON
with exact-law summaries. Zeros are replaced by counts (they are
provably the in-band structural zeros, checked separately)."""

import json
import sys
from math import ceil


def load(p):
    with open(p) as f:
        return json.load(f)


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else "../output"
    scans = []
    for r in load(f"{outdir}/deep_results.json")["scans"]:
        r = dict(r)
        r["zeros_count"] = len(r.pop("zeros"))
        r["zero_formula_ok"] = (r["zeros_count"] ==
                                len([k for k in range(10, r["k_hi"] + 1)
                                     if k <= (r["j"] - 1) // r["v"]]))
        scans.append(r)
    for fn in ("v1_ext.json", "v3_ext.json", "vhi_ext.json"):
        for r in load(f"{outdir}/{fn}"):
            r = dict(r)
            r["zeros_count"] = len(r.pop("zeros"))
            r["zero_formula_ok"] = (r["zeros_count"] ==
                                    len([k for k in range(10, r["k_hi"] + 1)
                                         if k <= (r["j"] - 1) // r["v"]]))
            scans.append(r)
    by = {}
    for r in scans:
        by.setdefault(r["v"], {})[r["j"]] = r

    # ---- law summaries
    fr1 = {j: r["frontier"] for j, r in by[1].items()}
    conj1 = {"law": "k_frontier(j,1) = ceil(13j/3)+1 for j >= 5",
             "checked": sorted(j for j in fr1 if j >= 5),
             "matches": sum(1 for j in fr1 if j >= 5 and fr1[j] == ceil(13*j/3)+1),
             "total": sum(1 for j in fr1 if j >= 5)}
    fr2 = {j: r["frontier"] for j, r in by[2].items()}
    E2 = {0: 28, 1: 30, 2: 25, 3: 27, 4: 29, 5: 31, 6: 26}
    def law2(j):
        if j == 1:
            return 10
        e = 32 if (j % 7 == 2 and 16 <= j <= 51) else E2[j % 7]
        return (47 * j + e) // 7
    conj2 = {"law": ("k_frontier(j,2) = (47j + e_{j mod 7})/7, e=[28,30,25,27,29,31,26], "
                     "except j=1 -> 10 and j mod 7 = 2 with 16<=j<=51 uses e=32"),
             "checked": sorted(fr2),
             "matches": sum(1 for j in fr2 if fr2[j] == law2(j)),
             "total": len(fr2)}
    fr3 = {j: r["frontier"] for j, r in by[3].items()}
    def law3(j):
        # slip table: parity-dev constants with slips at 23,48,75,102,129
        def g(j):
            if j % 2 == 0:
                if j <= 46: return 30
                if j <= 100: return 32
                return 34
            else:
                if j <= 21: return 29
                if j <= 73: return 31
                if j <= 127: return 33
                return 35
        return (33 * j + g(j)) // 2
    conj3 = {"law": ("CONJ-FRONT3(ceil((33j+29)/2)) refuted for j>=23; exact slip law "
                     "k_frontier(j,3) = (33j + g_j)/2, g even: 30/32/34 with slips at "
                     "48,102; g odd: 29/31/33/35 with slips at 23,75,129"),
             "checked": sorted(fr3),
             "matches": sum(1 for j in fr3 if fr3[j] == law3(j)),
             "total": len(fr3),
             "conj3_old_matches": sum(1 for j in fr3 if fr3[j] == ceil((33*j+29)/2)),
             "conj3_old_first_failure": min(j for j in fr3 if fr3[j] != ceil((33*j+29)/2))}
    nofront = {"slices": [], "scans_nonneg": 0}
    for v, rows in by.items():
        if v >= 4:
            for j, r in sorted(rows.items()):
                if r["frontier"] is None:
                    nofront["slices"].append({"j": j, "v": v, "k_hi": r["k_hi"]})
    mono = sum(len(r["mono_violations"]) for r in scans)
    zform = sum(1 for r in scans if not r["zero_formula_ok"])
    report = {
        "theorem": "FRONTIER-DEEP", "kind": "census_not_universal",
        "kit": "caps-m4row-frontier-deep-20270101",
        "method": ("O(j)-per-cell exact evaluator: d_k(0)|(a,v)*S^(j+1) = k!*[(v+1)^(a-4)*Pval "
                   "+ v^(a-1)*Qval] via near-diagonal Stirling x symmetric functions; "
                   "cross-validated against the direct engine (identity exact) and the "
                   "published FRONTIER-ARITH table (62/62). See K8441 for the theorem."),
        "n_scans": len(scans),
        "frontier_v1": {str(j): fr1[j] for j in sorted(fr1)},
        "frontier_v2": {str(j): fr2[j] for j in sorted(fr2)},
        "frontier_v3": {str(j): fr3[j] for j in sorted(fr3)},
        "frontier_v4plus_none": nofront,
        "conj_front1": conj1, "conj_front2_v2_law": conj2, "conj_front3_slip_law": conj3,
        "monotonicity_violations_total": mono,
        "zero_formula_mismatches": zform,
        "scans": sorted(scans, key=lambda r: (r["v"], r["j"])),
    }
    with open(f"{outdir}/deep_census.json", "w") as f:
        json.dump(report, f, sort_keys=True, indent=1)
    print(f"scans={len(scans)} conj1={conj1['matches']}/{conj1['total']} "
          f"law2={conj2['matches']}/{conj2['total']} "
          f"law3={conj3['matches']}/{conj3['total']} "
          f"mono={mono} zeromismatch={zform} "
          f"nofront_slices={len(nofront['slices'])}")


if __name__ == "__main__":
    main()
