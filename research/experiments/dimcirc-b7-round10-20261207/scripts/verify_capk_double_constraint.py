#!/usr/bin/env python3
# verify_capk_double_constraint.py — machine verification for the cap−k profile
# counting MASTER IDENTITIES and the double-constraint band closed forms
# (linear side T = 3b+m−2−k, branch side T = 2b+2m−3−k).
#
# Claim set (see the K1884 item for the theorem statements):
#  (L1) Linear master identity: for all b >= 1, m >= 2, k >= 0,
#       N(b,m,k) = A(k,f) − W(k,b,e),   f = b+2+k−m, e = m−3b+3k (signed),
#       A(k,f) = #{(p,q)>=0 : 3p+q <= 2k+1, 2p+q >= f}   (K1877's A; f<=0 -> full),
#       W(k,b,e) = #{(p,q)>=0 : 3p+q <= 2k+1, 2p+q >= 4k+2−2b−e, 3p+2q >= 4k+3−e}
#       (W = the (B)-violations inside the (A)-reduced set; W = 0 for e <= 0).
#       On the A-region (m <= 3b−3k) W = 0 (K1877 A-reduction recovered);
#       on the B-region (m >= b+2+k) the identity reduces to K1877's B(k,e).
#  (L2) Double-constraint band 3b−3k < m < b+2+k (f,e >= 1, f+e = 4k+2−2b):
#       for b >= k the correction collapses to the floor-sum family
#       W = H(e−1),  H(C) = Σ_{p=0}^{⌊C/3⌋}(⌊(C−3p)/2⌋+1),
#       so N = A(k,f) − H(e−1) (difference of two quasi-polynomials).
#       For b < k the collapse fails in general (sharpness recorded).
#  (L3) H(C) = ⌊(C²+6C+12)/12⌋; equivalently the period-6 quasi-polynomial
#       H(6t+r) = 3t² + (r+3)t + d_r, d = [1,1,2,3,4,5].
#  (L4) In the band, N >= 1  <=>  T = 3b+m−2−k >= 0, witnessed by the n3=0
#       profile (0, n2, T−2n2, 2b−T+n2) with n2 = max(0, b+m−2−k).
#  (L5) Linear band non-empty <=> b <= 2k.
#  (B1) Branch master identity: for all b >= 1, m >= 2, k >= 0,
#       M(b,m,k) = Tri(k) − V1 − V2 (partition of the triangle candidates),
#       Tri(k) = #{(n3,s)>=0 : n3+s <= k},  g = 2m−2b−3+k, h = 2m−3,
#       V1 = #{(n3,s)>=0 : n3+s<=k, 3n3+2s <= g−1, 3n3+s <= h}   (¬G ∧ H),
#       V2 = #{(n3,s)>=0 : n3+s<=k, 3n3+s >= h+1}                 (¬H).
#       On the Bp region (g <= 0) V1 = 0 (K1878 Bp recovered); on the Ap
#       region (h >= 3k) V2 = 0 and V1 = #{¬G} (K1878 Ap recovered).
#  (B2) In the branch band (g >= 1, h <= 3k−1): for k <= 2b+1 the h-cap inside
#       V1 is implied (g−1 <= h), so V1 = #{(n3,s)>=0 : n3+s<=k, 3n3+2s <= g−1}.
#  (B3) Branch band non-empty <=> (k even: b <= 2k−1) / (k odd: b <= 2k−2).
#  (B4) In the branch band T' = 2b+2m−3−k >= 0 does NOT imply M >= 1
#       (contrast with L4): e.g. (b,m,k) = (1,6,4) has T' = 7 and M = 0.
#       The exact positivity criterion is the explicit count Tri−V1−V2 >= 1.
#
# All counting functions are INDEPENDENT implementations (direct lattice
# enumeration); the brute-force profile counters use only the necessary
# conditions (i)–(iv) of K1755/K1759/K1848, never the parametrizations.
import json
import os
import sys

def brute(b, m, k, side):
    """Count feasible profiles directly from (i)-(iv)."""
    T = (3 * b + m - 2 - k) if side == "lin" else (2 * b + 2 * m - 3 - k)
    U = 2 * m - 3
    R = 2 * b
    if T < 0:
        return 0
    cnt = 0
    for n3 in range(0, R + 1):
        for n2 in range(0, R + 1 - n3):
            n1 = T - 3 * n3 - 2 * n2
            if n1 < 0:
                continue
            n0 = R - n3 - n2 - n1
            if n0 < 0:
                continue
            if 3 * n3 + n2 > U:
                continue
            cnt += 1
    return cnt

def param_linear(b, m, k):
    """#{(p,q)>=0 : 3p+q <= 2k+1, 2p+q >= b+2+k−m, 3p+2q <= 3b−m+2+k}."""
    f = b + 2 + k - m
    Bc = 3 * b - m + 2 + k
    cnt = 0
    for p in range(0, (2 * k + 1) // 3 + 1):
        for q in range(0, 2 * k + 1 - 3 * p + 1):
            if 2 * p + q < f:
                continue
            if 3 * p + 2 * q > Bc:
                continue
            cnt += 1
    return cnt

def param_branch(b, m, k):
    """#{(n3,s)>=0 : n3+s<=k, 3n3+2s >= 2m−2b−3+k, 3n3+s <= 2m−3}."""
    g = 2 * m - 2 * b - 3 + k
    h = 2 * m - 3
    cnt = 0
    for n3 in range(0, k + 1):
        for s in range(0, k - n3 + 1):
            if 3 * n3 + 2 * s < g:
                continue
            if 3 * n3 + s > h:
                continue
            cnt += 1
    return cnt

def ceil2(a):
    return -((-a) // 2)

def A_count(k, f):
    cnt = 0
    for p in range(0, (2 * k + 1) // 3 + 1):
        hi = 2 * k + 1 - 3 * p
        lo = max(0, f - 2 * p)
        if hi >= lo:
            cnt += hi - lo + 1
    return cnt

def W_count(k, b, e):
    if e <= 0:
        return 0
    f = 4 * k + 2 - 2 * b - e
    cnt = 0
    for p in range(0, (2 * k + 1) // 3 + 1):
        hi = 2 * k + 1 - 3 * p
        lo = max(0, f - 2 * p, ceil2(4 * k + 3 - e - 3 * p))
        if hi >= lo:
            cnt += hi - lo + 1
    return cnt

def H_sum(C):
    if C < 0:
        return 0
    return sum((C - 3 * p) // 2 + 1 for p in range(0, C // 3 + 1))

def H_floor(C):
    if C < 0:
        return 0
    return (C * C + 6 * C + 12) // 12

def H_quasi(C):
    if C < 0:
        return 0
    t, r = divmod(C, 6)
    d = [1, 1, 2, 3, 4, 5][r]
    return 3 * t * t + (r + 3) * t + d

def Tri_count(k):
    return (k + 1) * (k + 2) // 2

def V1_count(k, g, h):
    cnt = 0
    for n3 in range(0, k + 1):
        hi = min(k - n3, (g - 1 - 3 * n3) // 2, h - 3 * n3)
        if hi >= 0:
            cnt += hi + 1
    return cnt

def V1_noh(k, g):
    cnt = 0
    for n3 in range(0, k + 1):
        hi = min(k - n3, (g - 1 - 3 * n3) // 2)
        if hi >= 0:
            cnt += hi + 1
    return cnt

def V2_count(k, h):
    cnt = 0
    for n3 in range(0, k + 1):
        hi = min(k - n3, 2 * n3 + k - h - 1)
        if hi >= 0:
            cnt += hi + 1
    return cnt

def Bp_count(k, m):
    h = 2 * m - 3
    cnt = 0
    for n3 in range(0, k + 1):
        hi = min(k - n3, h - 3 * n3)
        if hi >= 0:
            cnt += hi + 1
    return cnt

def Ap_count(k, mb):
    g = 2 * mb - 3 + k
    cnt = 0
    for n3 in range(0, k + 1):
        lo = max(0, ceil2(g - 3 * n3))
        hi = k - n3
        if hi >= lo:
            cnt += hi - lo + 1
    return cnt

def B_count(k, e):
    cnt = 0
    for p in range(0, (2 * k + 1) // 3 + 1):
        hi = min(2 * k + 1 - 3 * p, (4 * k + 2 - e - 3 * p) // 2)
        if hi >= 0:
            cnt += hi + 1
    return cnt

def lin_band(b, k):
    return max(2, 3 * b - 3 * k + 1), b + 1 + k

def br_band(b, k):
    return max(2, ceil2(2 * b + 4 - k)), (3 * k + 2) // 2

def main():
    B_MAX, K_MAX, M_SLACK = 14, 10, 8
    rep = {"sections": {}, "verdict": "PASS"}

    def fail(sec, msg):
        s = rep["sections"].setdefault(sec, {"status": "FAIL", "errors": []})
        s["errors"].append(msg)
        rep["verdict"] = "FAIL"

    # ---- Section A: linear master identity vs independent brute force ----
    cells = mism = band_cells = band_mism = 0
    w_zero_bad = 0; col_ok = 0; col_bad = []
    for b in range(1, B_MAX + 1):
        for k in range(0, K_MAX + 1):
            for m in range(2, 3 * b + M_SLACK + 1):
                nb = brute(b, m, k, "lin")
                f = b + 2 + k - m
                e = m - 3 * b + 3 * k
                pred = A_count(k, f) - W_count(k, b, e)
                cells += 1
                if pred != nb:
                    mism += 1
                    if mism <= 5:
                        fail("A", f"linear master mismatch b={b} m={m} k={k}: brute={nb} pred={pred}")
                if param_linear(b, m, k) != nb:
                    mism += 1
                    if mism <= 5:
                        fail("A", f"param mismatch b={b} m={m} k={k}")
                if 3 * b - 3 * k < m < b + 2 + k:
                    band_cells += 1
                    if b >= k:
                        if W_count(k, b, e) == H_sum(e - 1):
                            col_ok += 1
                        else:
                            col_bad.append((b, m, k))
                    if pred != nb:
                        band_mism += 1
                elif m <= 3 * b - 3 * k and W_count(k, b, e) != 0:
                    w_zero_bad += 1
                    fail("A", f"W!=0 on A-region b={b} m={m} k={k}")
    rep["sections"]["A"] = {
        "status": "PASS" if mism == 0 and w_zero_bad == 0 and not col_bad else "FAIL",
        "grid": f"b=1..{B_MAX} k=0..{K_MAX} m=2..3b+{M_SLACK}",
        "cells": cells, "mismatches": mism,
        "band_cells": band_cells, "band_mismatches": band_mism,
        "W_zero_on_A_region_violations": w_zero_bad,
        "collapse_W_eq_H_band_cells_b_ge_k": col_ok,
        "collapse_W_eq_H_violations": col_bad[:10],
    }

    # ---- Section B: linear band structure (L4, L5) + collapse sharpness ----
    ne_ok = True
    for b in range(1, 20):
        for k in range(0, 20):
            lo, hi = lin_band(b, k)
            if (lo <= hi) != (b <= 2 * k):
                ne_ok = False
                fail("B", f"band non-emptiness b={b} k={k}")
    pos_ok = True; pos_bad = []
    for b in range(1, B_MAX + 1):
        for k in range(0, K_MAX + 1):
            lo, hi = lin_band(b, k)
            for m in range(lo, hi + 1):
                T = 3 * b + m - 2 - k
                n = brute(b, m, k, "lin")
                if (n >= 1) != (T >= 0):
                    pos_ok = False
                    pos_bad.append((b, m, k, T, n))
                if T >= 0:
                    n2 = max(0, b + m - 2 - k)
                    n1 = T - 2 * n2
                    n0 = 2 * b - T + n2
                    if not (n1 >= 0 and n0 >= 0 and n2 <= 2 * m - 3):
                        pos_ok = False
                        pos_bad.append((b, m, k, "witness-invalid"))
    sharp = []
    for b in range(1, 13):
        for k in range(0, 13):
            lo, hi = lin_band(b, k)
            for m in range(lo, hi + 1):
                if b < k:
                    e = m - 3 * b + 3 * k
                    if W_count(k, b, e) != H_sum(e - 1):
                        sharp.append((b, m, k))
    rep["sections"]["B"] = {
        "status": "PASS" if ne_ok and pos_ok else "FAIL",
        "band_nonempty_iff_b_le_2k": ne_ok,
        "N_ge1_iff_T_ge0_in_band_with_witness": pos_ok,
        "violations": pos_bad[:10],
        "collapse_sharpness_b_lt_k_W_ne_H_examples": sharp[:8],
        "collapse_sharpness_count_b1_12_k0_12": len(sharp),
    }

    # ---- Section C: H closed forms (L3) ----
    h_ok = True
    for C in range(0, 501):
        if H_sum(C) != H_floor(C) or H_sum(C) != H_quasi(C):
            h_ok = False
            fail("C", f"H mismatch C={C}: sum={H_sum(C)} floor={H_floor(C)} quasi={H_quasi(C)}")
    rep["sections"]["C"] = {
        "status": "PASS" if h_ok else "FAIL",
        "checked_C": "0..500",
        "H_values_C0_24": [H_sum(C) for C in range(25)],
        "floor_form": "H(C) = floor((C^2+6C+12)/12)",
        "quasi_form": "H(6t+r) = 3t^2+(r+3)t+d_r, d=[1,1,2,3,4,5]",
    }

    # ---- Section D: branch master identity + band structure (B1-B4) ----
    bcells = bmism = 0
    v1col_ok = True; v1col_bad = []
    for b in range(1, B_MAX + 1):
        for k in range(0, K_MAX + 1):
            for m in range(2, 3 * b + M_SLACK + 1):
                mb = brute(b, m, k, "br")
                g = 2 * m - 2 * b - 3 + k
                h = 2 * m - 3
                pred = Tri_count(k) - V1_count(k, g, h) - V2_count(k, h)
                bcells += 1
                if pred != mb or param_branch(b, m, k) != mb:
                    bmism += 1
                    if bmism <= 5:
                        fail("D", f"branch master mismatch b={b} m={m} k={k}: brute={mb} pred={pred}")
                if g >= 1 and h <= 3 * k - 1 and k <= 2 * b + 1:
                    if V1_count(k, g, h) != V1_noh(k, g):
                        v1col_ok = False
                        v1col_bad.append((b, m, k))
    bne_ok = True
    for b in range(1, 20):
        for k in range(0, 20):
            lo, hi = br_band(b, k)
            pred_ne = (b <= 2 * k - 1) if k % 2 == 0 else (b <= 2 * k - 2)
            if (lo <= hi) != pred_ne:
                bne_ok = False
                fail("D", f"branch band non-emptiness b={b} k={k}")
    # B4: T' >= 0 not sufficient in branch band (collect counterexamples)
    tprime_bad = []
    for b in range(1, B_MAX + 1):
        for k in range(0, K_MAX + 1):
            lo, hi = br_band(b, k)
            for m in range(lo, hi + 1):
                Tp = 2 * b + 2 * m - 3 - k
                if Tp >= 0 and brute(b, m, k, "br") == 0:
                    tprime_bad.append((b, m, k, Tp))
    rep["sections"]["D"] = {
        "status": "PASS" if bmism == 0 and v1col_ok and bne_ok else "FAIL",
        "grid": f"b=1..{B_MAX} k=0..{K_MAX} m=2..3b+{M_SLACK}",
        "cells": bcells, "mismatches": bmism,
        "V1_hcap_implied_for_k_le_2b_plus_1": v1col_ok,
        "V1_collapse_violations": v1col_bad[:5],
        "branch_band_nonempty_predicate": "(k even: b<=2k-1) / (k odd: b<=2k-2)",
        "branch_band_nonempty_ok": bne_ok,
        "Tprime_ge0_but_M0_in_band_count": len(tprime_bad),
        "Tprime_ge0_but_M0_examples": tprime_bad[:8],
    }

    # ---- Section E: agreement with K1877/K1878 reductions ----
    e_ok = True
    for b in range(1, B_MAX + 1):
        for k in range(0, K_MAX + 1):
            for m in range(2, 3 * b + M_SLACK + 1):
                f = b + 2 + k - m
                e = m - 3 * b + 3 * k
                n = brute(b, m, k, "lin")
                if m <= 3 * b - 3 * k and n != A_count(k, f):
                    e_ok = False
                    fail("E", f"K1877 A mismatch b={b} m={m} k={k}")
                if m >= b + 2 + k and n != B_count(k, e):
                    e_ok = False
                    fail("E", f"K1877 B mismatch b={b} m={m} k={k}")
                g = 2 * m - 2 * b - 3 + k
                h = 2 * m - 3
                mb = brute(b, m, k, "br")
                if m <= (2 * b + 3 - k) // 2 and mb != Bp_count(k, m):
                    e_ok = False
                    fail("E", f"K1878 Bp mismatch b={b} m={m} k={k}")
                if m >= ceil2(3 * k + 3) and mb != Ap_count(k, m - b):
                    e_ok = False
                    fail("E", f"K1878 Ap mismatch b={b} m={m} k={k}")
    rep["sections"]["E"] = {"status": "PASS" if e_ok else "FAIL",
                            "grid": f"b=1..{B_MAX} k=0..{K_MAX} m=2..3b+{M_SLACK}"}

    # ---- Section F: census cross-check (published round31 data) ----
    here = os.path.dirname(os.path.abspath(__file__))
    cands = [os.path.join(here, "..", "output", "worklist", "capk_boundary_census.json"),
             os.path.join(here, "capk_boundary_census.json"),
             "/home/user/kwork/capk_boundary_census.json"]
    cen = None
    for p in cands:
        if os.path.exists(p):
            cen = json.load(open(p))
            census_path = p
            break
    if cen is None:
        rep["sections"]["F"] = {"status": "SKIP", "note": "census not found"}
    else:
        f_ok = True; f_checked = 0; f_band = 0
        for row in cen["table"]:
            b, k = row["b"], row["k"]
            for ms, n in row["m_counts"].items():
                m = int(ms)
                if m < 2:
                    continue
                f = b + 2 + k - m
                e = m - 3 * b + 3 * k
                pred = A_count(k, f) - W_count(k, b, e)
                f_checked += 1
                if pred != n:
                    f_ok = False
                    fail("F", f"census mismatch b={b} m={m} k={k}: census={n} pred={pred}")
                if 3 * b - 3 * k < m < b + 2 + k:
                    f_band += 1
        rep["sections"]["F"] = {"status": "PASS" if f_ok else "FAIL",
                                "census_path": census_path,
                                "cells_checked": f_checked, "band_cells": f_band}

    print(json.dumps(rep, indent=1))
    return 0 if rep["verdict"] == "PASS" else 1

if __name__ == "__main__":
    sys.exit(main())
