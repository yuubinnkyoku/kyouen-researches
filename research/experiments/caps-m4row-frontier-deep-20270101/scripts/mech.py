#!/usr/bin/env python3
"""P-flip mechanism analysis (finite observation, exact arithmetic).

For selected (j, v) with v in {1,2,3}: scan the diagonal computing
per-cell (D, Pval, Qval) and compare
  - the D-frontier (first k with d < 0), and
  - the P-flip (first k with Pval < 0),
with per-cell exact magnitude certificates
  |v^(a-1) * Qval| < |(v+1)^(a-4) * Pval|   (W negligible)
at the two boundary cells k_f, k_f-1. Also checks whether Pval stays
negative after its flip within the scanned range."""

import json
import sys
import time
sys.path.insert(0, ".")
from fastfront import DiagScan

def mech(j, v, k_hi):
    sc = DiagScan(j, v, 10)
    k_f = None; k_p = None
    p_back = 0
    certs = {}
    while sc.k <= k_hi:
        P, Q = sc.cell(want_decomp=True)
        if P < 0 and k_p is None:
            k_p = sc.k
        if P < 0:
            pass
        else:
            if k_p is not None:
                p_back += 1
        # D sign from P,Q directly
        U = (v + 1) ** (sc.a - 4) * P
        W = v ** (sc.a - 1) * Q
        D = U + W
        if D < 0 and k_f is None:
            k_f = sc.k
            for kk in (sc.k, sc.k - 1):
                pass
        if k_f is not None and sc.k in (k_f, k_f - 1 + 1) and sc.k >= 10:
            certs[sc.k] = {"P": str(P), "Q": str(Q),
                           "absW_lt_absU": abs(W) < abs(U),
                           "signU": "-" if U < 0 else ("0" if U == 0 else "+"),
                           "signD": "-" if D < 0 else ("0" if D == 0 else "+")}
        if sc.k < k_hi:
            sc.step()
        else:
            break
    # need certs at k_f and k_f-1: second pass
    sc = DiagScan(j, v, 10)
    certs = {}
    while sc.k <= k_hi:
        if k_f is not None and sc.k in (k_f - 1, k_f, k_f + 1):
            P, Q = sc.cell(want_decomp=True)
            U = (v + 1) ** (sc.a - 4) * P
            W = v ** (sc.a - 1) * Q
            certs[sc.k] = {"absW_lt_absU": abs(W) < abs(U),
                           "signP": "-" if P < 0 else ("0" if P == 0 else "+"),
                           "signD": "-" if U + W < 0 else ("0" if U + W == 0 else "+")}
        if sc.k < k_hi:
            sc.step()
        else:
            break
    return {"j": j, "v": v, "k_hi": k_hi, "k_frontier": k_f,
            "k_pflip": k_p, "pflip_reverts": p_back, "certs": certs}


def main():
    t0 = time.time()
    tasks = []
    for j in range(5, 61):
        tasks.append((1, j, int(4.5 * j) + 30))
    for j in range(10, 61, 5):
        tasks.append((2, j, int(7.0 * j) + 30))
    for j in range(5, 41, 5):
        tasks.append((3, j, int(17.0 * j) + 30))
    results = []
    for (v, j, khi) in tasks:
        results.append(mech(j, v, khi))
    agree = sum(1 for r in results if r["k_frontier"] == r["k_pflip"])
    has = [r for r in results if r["k_frontier"] is not None]
    agree_has = sum(1 for r in has if r["k_frontier"] == r["k_pflip"])
    cert_ok = all(r["certs"].get(r["k_frontier"], {}).get("absW_lt_absU", False)
                  for r in has if r["k_frontier"] and r["k_frontier"] in r["certs"])
    print(f"P-flip == D-frontier: {agree_has}/{len(has)} (of tasks with frontier)")
    print(f"W-negligible at frontier cells: {cert_ok}")
    bad = [r for r in has if r["k_frontier"] != r["k_pflip"]]
    for r in bad[:10]:
        print("  mismatch:", r["j"], r["v"], r["k_frontier"], r["k_pflip"])
    reverts = [r for r in results if r["pflip_reverts"] > 0]
    print("P-flip reverts:", [(r["j"], r["v"], r["pflip_reverts"]) for r in reverts][:10])
    json.dump(results, open(sys.argv[1] if len(sys.argv) > 1 else "../output/mech_results.json", "w"))
    print(f"{len(results)} tasks in {round(time.time()-t0,1)}s")


if __name__ == "__main__":
    main()
