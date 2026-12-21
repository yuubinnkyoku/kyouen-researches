#!/usr/bin/env python3
# verify_branch_profile_thm.py — independent machine verification of the
# branch-region cap / cap-1 row-profile classification theorems (round30).
#
# Theorem A (branch cap, K1872): for b >= 1 and 2 <= m, at the branch budget
# value T_b = 2b+2m-3, the necessary-condition-feasible row profiles
# (n3,n2,n1,n0) [K1759 row size <= 3, K1848 Sum2 pairwise-disjoint budget
# 3*n3+n2 <= U = 2m-3, row count R = 2b, total 3n3+2n2+n1 = T_b] are:
#   2 <= m <= b+1 : exactly {(0, 2m-3, 2b-2m+3, 0)}  (Sum2-perfect, no 3-rows,
#                   no empty rows; identical to the K1849 L1 regime-1
#                   construction profile)
#   m >= b+2     : none  (the branch value is unreachable from the Sum2
#                   budget alone -> independent derivation of the K1755
#                   branch boundary m <= b+1, mirroring K1869 consequence 3)
#
# Theorem B (branch cap-1, K1873): at T_b - 1 = 2b+2m-4:
#   3 <= m <= b+1 : exactly 3 profiles
#       Q1 (0, 2m-3, 2b-2m+2, 1)  Sum2 = U   (perfect, one empty row)
#       Q2 (0, 2m-4, 2b-2m+4, 0)  Sum2 = U-1
#       Q3 (1, 2m-6, 2b-2m+5, 0)  Sum2 = U   (perfect, one 3-row)
#   m == 2        : exactly {Q1, Q2} (Q3 needs m >= 3)
#   m == b+2      : exactly {Q2, Q3} = K1869's gen (m-b-2,3b-m+2,0,0) and
#                   full-cover (m-b-1,3b-m,1,0) at the linear cap, because
#                   2b+2m-4 = 3b+m-2 = 4b there (the two classifications glue)
#   m >= b+3      : none
#
# Verification: exhaustive quadruple enumeration (no early cutoff beyond
# monotone breaks) vs the theorem prediction, b = 1..15, m = 2..b+6.
import json

def enumerate_profiles(b, m, T):
    """All (n3,n2,n1,n0) with 0 <= n_i, row count 2b, total T,
    Sum2 budget 3n3+n2 <= 2m-3. Exhaustive over n3, n2; n1, n0 determined."""
    R, U = 2 * b, 2 * m - 3
    profs = []
    for n3 in range(0, R + 1):
        for n2 in range(0, R + 1 - n3):
            if 3 * n3 + n2 > U:
                break
            n1 = T - 3 * n3 - 2 * n2
            if n1 < 0:
                break
            n0 = R - n3 - n2 - n1
            if n0 < 0:
                continue
            profs.append((n3, n2, n1, n0))
    return sorted(profs)

def predict_cap(b, m):
    if 2 <= m <= b + 1:
        return [(0, 2 * m - 3, 2 * b - 2 * m + 3, 0)]
    return []  # m >= b+2

def predict_capm1(b, m):
    Q1 = (0, 2 * m - 3, 2 * b - 2 * m + 2, 1)
    Q2 = (0, 2 * m - 4, 2 * b - 2 * m + 4, 0)
    Q3 = (1, 2 * m - 6, 2 * b - 2 * m + 5, 0)
    if m == 2:
        cand = [Q1, Q2]
    elif m <= b + 1:
        cand = [Q1, Q2, Q3]
    elif m == b + 2:
        cand = [Q2, Q3]
    else:
        cand = []
    # drop candidates with a negative component (theorem says these are the
    # only candidates; feasibility requires all n_i >= 0)
    return sorted(p for p in cand if min(p) >= 0)

def sum2(p):
    return 3 * p[0] + p[1]

def main():
    mismatches = []
    glue_checks = []
    checked = 0
    for b in range(1, 16):
        for m in range(2, b + 7):
            # Theorem A: branch cap value
            Tb = 2 * b + 2 * m - 3
            enum = enumerate_profiles(b, m, Tb)
            pred = predict_cap(b, m)
            checked += 1
            if enum != pred:
                mismatches.append({"box": [2, b, m], "T": Tb, "kind": "cap",
                                   "enum": enum, "pred": pred})
            # structural claims on the unique branch-cap profile
            if 2 <= m <= b + 1:
                p = enum[0]
                assert sum2(p) == 2 * m - 3 and p[0] == 0 and p[3] == 0, (b, m, p)
            # Theorem B: branch cap-1 value
            Tm1 = Tb - 1
            enum1 = enumerate_profiles(b, m, Tm1)
            pred1 = predict_capm1(b, m)
            checked += 1
            if enum1 != pred1:
                mismatches.append({"box": [2, b, m], "T": Tm1, "kind": "capm1",
                                   "enum": enum1, "pred": pred1})
            # gluing at m = b+2: Q2/Q3 must equal K1869's gen/full-cover
            if m == b + 2:
                gen = (m - b - 2, 3 * b - m + 2, 0, 0)
                fc = (m - b - 1, 3 * b - m, 1, 0)
                ok = enum1 == sorted([gen, fc]) and Tm1 == 3 * b + m - 2
                glue_checks.append({"b": b, "m": m, "T": Tm1,
                                    "equals_K1869": ok})
    # consistency with K1849 L1: the regime-1 construction profile
    # (2m-3 pair rows + 2b-2m+3 singletons, slack 0) IS the unique cap profile
    k1849_ok = all(predict_cap(b, m) == [(0, 2 * m - 3, 2 * b - 2 * m + 3, 0)]
                   for b in range(1, 16) for m in range(2, b + 2))
    out = {
        "tool": "verify_branch_profile_thm.py",
        "theorem_A": "branch cap T=2b+2m-3: unique profile (0,2m-3,2b-2m+3,0) for 2<=m<=b+1, none for m>=b+2",
        "theorem_B": "branch cap-1 T=2b+2m-4: 3 profiles Q1/Q2/Q3 for 3<=m<=b+1, {Q1,Q2} at m=2, {Q2,Q3}=K1869 gen+full-cover at m=b+2, none for m>=b+3",
        "range_checked": "b=1..15, m=2..b+6 (both T values per cell)",
        "cells_checked": checked,
        "mismatches": mismatches,
        "all_match": len(mismatches) == 0,
        "gluing_m_equals_b_plus_2": all(g["equals_K1869"] for g in glue_checks),
        "gluing_cells": len(glue_checks),
        "k1849_L1_profile_consistency": k1849_ok,
        "verdict": "PASS" if (len(mismatches) == 0 and all(
            g["equals_K1869"] for g in glue_checks) and k1849_ok) else "FAIL",
    }
    print(json.dumps(out, indent=1))

main()
