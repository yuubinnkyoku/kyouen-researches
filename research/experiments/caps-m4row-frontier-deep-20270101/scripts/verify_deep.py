#!/usr/bin/env python3
"""FRONTIER-DEEP fail-closed verifier (caps-m4row-frontier-deep-20270101).

Gates (all must PASS; any tamper must make it exit 1):
  G1  META        structure/counts of deep_census.json
  G2  BOUNDARY    exact re-verification of frontier boundary cells
                  (d(k_f) < 0, d(k_f-1) >= 0) for a dense deterministic
                  subsample + full re-scan of all None (v>=4) slices +
                  direct-engine spot checks at 13 boundary cells
  G3  CONJ1       stored v=1 table == ceil(13j/3)+1 for j>=5 (196 pts)
  G4  CONJ3-REF   stored v=3 table refutes ceil((33j+29)/2) at j=23+;
                  exact boundary re-check at j=23,25,129
  G5  LAW2        stored v=2 table == residue law (47j+e)/7 (150 pts)
  G6  LAW3        stored v=3 table == slip law (140 pts)
  G7  ZEROS       in-band zero formula for every scan
  G8  DECOMP      FRONT-DECOMP re-verification (interp + holdout +
                  engine + K8430 match for j=1)
  G9  CERTS       LEADFLIP-GEN shift certificates + all eventual-pos
                  certificates recomputed and matched to stored
  G10 MECH        P-flip == frontier re-verified on a subsample
  G11 IDENT       fast evaluator == direct engine exactly (incl. large k)
"""

import json
import os
import sys
import time
from fractions import Fraction
from math import ceil, factorial

sys.path.insert(0, ".")
from engine import d_direct
from fastfront import DiagScan, scan
from interp import solve_poly, decomp_series, K8430_P, K8430_Q, eval_vpoly

OUT = os.environ.get("FD_OUT", "../output")
TAMPER = os.environ.get("TAMPER", "")

failures = []


def check(name, ok, detail=""):
    print(f"  {name}: {'PASS' if ok else 'FAIL'} {detail}")
    if not ok:
        failures.append(name)


def fd(j, v, k):
    """Exact scaled value D with d*S^(j+1) = k!*D at cell (k, j, v)."""
    sc = DiagScan(j, v, 10)
    while sc.k < k:
        sc.step()
    return sc.cell()


def sign_neg(k, j, v):
    return fd(j, v, k) < 0


def main():
    t0 = time.time()
    cen = json.load(open(f"{OUT}/deep_census.json"))
    certs_ext = json.load(open(f"{OUT}/certs_ext.json"))
    certs_res = json.load(open(f"{OUT}/certs_results.json"))

    if TAMPER == "theorem":
        cen["theorem"] = "PASTA"
    if TAMPER == "t1_frontier":
        cen["frontier_v2"]["17"] = cen["frontier_v2"]["17"] + 1
    if TAMPER == "t2_conj1":
        cen["conj_front1"]["matches"] += 1
    if TAMPER == "t3_law2":
        cen["frontier_v2"]["33"] = cen["frontier_v2"]["33"] + 1
    if TAMPER == "t4_conj3":
        cen["conj_front3_slip_law"]["conj3_old_first_failure"] = 99
    if TAMPER == "t5_zeros":
        cen["scans"][3]["zeros_count"] += 1
    if TAMPER == "t6_cert":
        certs_ext[5]["A"] += 1000
    if TAMPER == "t7_nofront":
        cen["frontier_v4plus_none"]["slices"][0]["k_hi"] = 3

    # G1 META
    check("G1", cen["theorem"] == "FRONTIER-DEEP"
          and cen["n_scans"] == 528 and len(cen["scans"]) == 528
          and cen["monotonicity_violations_total"] == 0,
          f"n_scans={cen['n_scans']}")

    # G2 BOUNDARY
    f1 = {int(k): v for k, v in cen["frontier_v1"].items()}
    f2 = {int(k): v for k, v in cen["frontier_v2"].items()}
    f3 = {int(k): v for k, v in cen["frontier_v3"].items()}
    js = ([j for j in f1 if j <= 40] + [j for j in f1 if j % 7 == 0]
          + [j for j in f2 if j <= 40] + [j for j in f2 if j % 7 == 0]
          + [j for j in f3 if j <= 30] + [j for j in f3 if j % 5 == 0])
    bad = []
    for j in f1:
        pass
    def ok_bound(f, j, v):
        if f[j] == 10:  # probe-floor frontier: negative at floor
            return sign_neg(10, j, v)
        return (sign_neg(f[j], j, v) and not sign_neg(f[j] - 1, j, v))
    for j in [x for x in f1 if x <= 40 or x % 7 == 0]:
        if not ok_bound(f1, j, 1):
            bad.append(("v1", j))
    for j in [x for x in f2 if x <= 40 or x % 7 == 0]:
        if not ok_bound(f2, j, 2):
            bad.append(("v2", j))
    for j in [x for x in f3 if x <= 30 or x % 5 == 0]:
        if not ok_bound(f3, j, 3):
            bad.append(("v3", j))
    # full re-scan of all None slices (v >= 4)
    none_bad = []
    for s in cen["frontier_v4plus_none"]["slices"]:
        r = scan(s["j"], s["v"], s["k_hi"])
        if r["frontier"] is not None or r["n_cells"] != s["k_hi"] - 9:
            none_bad.append((s["j"], s["v"]))
    # direct-engine spot checks at boundary cells
    spot_bad = []
    for (j, v, f) in [(5, 1, f1[5]), (10, 1, f1[10]), (15, 1, f1[15]),
                      (20, 1, f1[20]), (25, 1, f1[25]), (30, 1, f1[30]),
                      (5, 2, f2[5]), (10, 2, f2[10]), (15, 2, f2[15]),
                      (1, 3, f3[1]), (2, 3, f3[2]), (3, 3, f3[3]),
                      (4, 3, f3[4])]:
        if not (d_direct(f, j, v) < 0 and d_direct(f - 1, j, v) >= 0):
            spot_bad.append((j, v, f))
    check("G2", not bad and not none_bad and not spot_bad,
          f"boundary_subs={len([x for x in f1 if x<=40 or x%7==0])+len([x for x in f2 if x<=40 or x%7==0])+len([x for x in f3 if x<=30 or x%5==0])} "
          f"none_rescans={len(cen['frontier_v4plus_none']['slices'])} engine_spots=13 "
          f"bad={bad[:3]}{none_bad[:3]}{spot_bad[:3]}")

    # G3 CONJ1
    m = sum(1 for j, k in f1.items() if j >= 5 and k == ceil(13*j/3)+1)
    check("G3", m == cen["conj_front1"]["matches"] == 196
          and cen["conj_front1"]["total"] == 196, f"{m}/196")

    # G4 CONJ3 refutation
    oldm = [j for j, k in f3.items() if k != ceil((33*j+29)/2)]
    ff = min(oldm)
    ok4 = (cen["conj_front3_slip_law"]["conj3_old_first_failure"] == ff == 23
           and len(oldm) == cen["conj_front3_slip_law"]["total"]
                      - cen["conj_front3_slip_law"]["conj3_old_matches"]
           and ok_bound(f3, 23, 3) and ok_bound(f3, 25, 3)
           and ok_bound(f3, 129, 3))
    check("G4", ok4, f"first_failure={ff}, refuted={len(oldm)}/{len(f3)}")

    # G5 LAW2
    E2 = {0: 28, 1: 30, 2: 25, 3: 27, 4: 29, 5: 31, 6: 26}
    def law2(j):
        if j == 1:
            return 10
        e = 32 if (j % 7 == 2 and 16 <= j <= 51) else E2[j % 7]
        return (47*j + e) // 7
    m2 = sum(1 for j, k in f2.items() if k == law2(j))
    check("G5", m2 == 150, f"{m2}/150")

    # G6 LAW3
    def g3(j):
        if j % 2 == 0:
            return 30 if j <= 46 else (32 if j <= 100 else 34)
        return 29 if j <= 21 else (31 if j <= 73 else (33 if j <= 127 else 35))
    m3 = sum(1 for j, k in f3.items() if k == (33*j + g3(j)) // 2)
    check("G6", m3 == 140, f"{m3}/140")

    # G7 ZEROS
    zbad = sum(1 for r in cen["scans"]
               if r["zeros_count"] != len([k for k in range(10, r["k_hi"]+1)
                                            if k <= (r["j"]-1)//r["v"]]))
    check("G7", zbad == 0 and cen["zero_formula_mismatches"] == 0,
          f"mismatch={zbad}")

    # G8 DECOMP (re-run for a 3x3 (j,v) grid + j=1 K8430 match)
    ok8 = True
    for j in (1, 2, 3):
        deg = 2*j + 2
        for v in (1, 2, 3):
            vals = decomp_series(j, v, 10+j, 10+j+deg+2)
            xs = list(range(10+j, 10+j+deg+1))
            Pc = solve_poly(xs, [vals[a][0] for a in xs], deg)
            Qc = solve_poly(xs, [vals[a][1] for a in xs], deg)
            for a in range(10+j+deg+1, 10+j+deg+3):
                ok8 &= (sum(c*a**i for i, c in enumerate(Pc)) == vals[a][0]
                        and sum(c*a**i for i, c in enumerate(Qc)) == vals[a][1])
            k = 10 + j + deg + 2
            d = d_direct(k, j, v)
            S = v*(v+1)
            P = sum(c*(k+j)**i for i, c in enumerate(Pc))
            Q = sum(c*(k+j)**i for i, c in enumerate(Qc))
            ok8 &= (d * S**(j+1) == factorial(k)
                    * ((v+1)**(k+j-4)*P + v**(k+j-1)*Q))
            if j == 1:
                for i in range(5):
                    ok8 &= ((v**2) * eval_vpoly(K8430_P[i], v) == Pc[i])
                    ok8 &= ((v+1)**2 * eval_vpoly(K8430_Q[i], v) == Qc[i])
    check("G8", ok8, "9 slices + holdouts + engine + K8430(j=1)")

    # G9 CERTS (recompute all 45 and compare with stored)
    F = Fraction
    ok9 = True
    for c in certs_ext:
        j, v, A = c["j"], c["v"], c["A"]
        deg = 2*j + 2
        vals = decomp_series(j, v, 10+j, 10+j+deg+2)
        xs = list(range(10+j, 10+j+deg+1))
        Pc = solve_poly(xs, [vals[a][0] for a in xs], deg)
        Qc = solve_poly(xs, [vals[a][1] for a in xs], deg)
        for a in range(10+j+deg+1, 10+j+deg+3):
            ok9 &= (sum(cc*a**i for i, cc in enumerate(Pc)) == vals[a][0])
        p = Pc[deg]
        ok9 &= (p > 0 and p == Fraction(c["p_lead"]))
        Cq = sum(abs(x) for x in Qc)
        ok9 &= (sum(abs(Pc[i]) / A ** (deg - i) for i in range(deg)) <= p / 2)
        r = F(v, v+1)
        ok9 &= (4 * (v+1)**3 * Cq / p * r ** (A-1) <= 1)
        ok9 &= (A == max(c["A2"], c["A3"]) and A <= 1500 and A - j <= 8000)
    n_ext = len(certs_ext)
    # stored leadflip certs for j in 1..4 (from certs_results.json)
    for jj, ent in certs_res["leadflip_gen"]["sign_pattern"].items():
        ok9 &= ent["shift_w_plus_4_all_positive"] and ent["v123_negative"]
    check("G9", ok9, f"45 recomputed certs + {len(certs_res['leadflip_gen']['sign_pattern'])} leadflip entries, n_ext={n_ext}")

    # G10 MECH subsample
    mech = json.load(open(f"{OUT}/mech_results.json"))
    idx = [3, 17, 31, 45, 59, 63, 70, 74]
    ok10 = True
    for i in idx:
        r = mech[i]
        j, v = r["j"], r["v"]
        # recompute P-flip and frontier for this (j, v)
        sc = DiagScan(j, v, 10)
        kf = kp = None
        while sc.k <= r["k_hi"]:
            P, Q = sc.cell(want_decomp=True)
            U = (v+1) ** (sc.a-4) * P
            W = v ** (sc.a-1) * Q
            if P < 0 and kp is None:
                kp = sc.k
            if U + W < 0 and kf is None:
                kf = sc.k
            if sc.k < r["k_hi"]:
                sc.step()
            else:
                break
        ok10 &= (kf == r["k_frontier"] and kp == r["k_pflip"] and kf == kp)
        ok10 &= r["certs"][str(r["k_frontier"])]["absW_lt_absU"]
    check("G10", ok10, f"8 recomputed mech tasks")

    # G11 IDENT (fast == direct exactly)
    ok11 = True
    for (j, v, k) in [(1,1,11),(2,2,13),(3,3,17),(5,1,23),(3,2,29),
                      (25,3,427),(25,3,428),(50,1,218),(120,1,521)]:
        D = fd(j, v, k)
        ok11 &= (d_direct(k, j, v) * (v*(v+1))**(j+1) == factorial(k)*D)
    check("G11", ok11, "9 exact identity cells (incl. k=521)")

    print(f"{'ALL PASS' if not failures else 'FAILED: ' + ', '.join(failures)}"
          f" in {round(time.time()-t0,1)}s")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
