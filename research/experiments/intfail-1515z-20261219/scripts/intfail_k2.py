#!/usr/bin/env python3
"""intfail_k2.py — complete structural account of the k=2 family.

For k=2 the point set is {r0+/-} + 4 points per rung of rungs 1, 2.
Two candidate structures dominate:
  - PAIR  P = {r0-, (+-x_1,-h_1), (+-x_2,-h_2)} (same-side pair structure,
    Theorem T): ties at 2 x_2 iff (T1') x_2+h_2 >= x_1+h_1 and
    (T2') 2 x_2 + min(h_1,h_2) >= H0. Tie region: t >= 2+sqrt(3)
    (T1' fails iff 6*arctan(1/t) > pi/2 iff t < cot(pi/12) = 2+sqrt(3)).
  - STAIR St = {r0-, (+-x_1,-h_1), (-x_2,+h_2), (-x_2,-h_2)} (one horizontal
    pair at rung 1 + one vertical pair at rung 2): W(St) = H0 + h_2 in the
    relevant region (H0 + h_2 >= x_1 + x_2 there).

Exact algebra (homogenized t = A/B, m = H0 = (A^2+B^2)^2):
  H0 + h_2 - 2 x_2 = 2(A^2-B^2)^2 - 8|AB(A^2-B^2)|  (when H_2 > 0 branch)
  crossing H0 + h_2 = 2 x_2  <=>  A^2 - 4AB - B^2 = 0  <=>  t = 2+sqrt(5).

This mode verifies on a dense rational grid:
  W == min(2 x_2, H0 + h_2)  and  D == pair-structure D-value
  (2 x_2 in the tie region, (x_1+h_1)+max(x_1-h_1, x_2-h_2) below it),
  and failure <=> t >= 2+sqrt(5) (crossing included).
"""
import json
from intfail_census import model_points, rung_coords
from intfail_structure import WD_core_subset

def pairD(rc):
    """D-value of the same-side pair structure S(1,2) (Theorem T machinery):
    uspan = M_u + max(x1-h1, x2-h2), M_u = max(H0, x1+h1, x2+h2)."""
    H0 = rc[0][0]
    x1, h1 = abs(rc[1][1]), abs(rc[1][0])
    x2, h2 = abs(rc[2][1]), abs(rc[2][0])
    Mu = max(H0, x1 + h1, x2 + h2)
    return Mu + max(x1 - h1, x2 - h2)

def main():
    out = {"grid": [], "mismatches": [], "n": 0, "n_fail_pred": 0,
           "n_fail_seen": 0}
    # dense rational grid t in [3.4, 4.6]: B <= 24, plus wider sparse grid
    spots = set()
    for B in range(2, 25):
        for A in range(2 * B, 5 * B + 1):
            spots.add((A, B))
    for (A, B) in sorted(spots):
        t = A / B
        if not (3.4 <= t <= 4.6):
            continue
        rc = rung_coords(2, A, B)
        H0 = rc[0][0]
        x1, h1 = abs(rc[1][1]), abs(rc[1][0])
        x2, h2 = abs(rc[2][1]), abs(rc[2][0])
        pts = model_points(2, A, B)
        X = [p[0] for p in pts]; Y = [p[1] for p in pts]
        W, D, wsub, dsub = WD_core_subset(X, Y)
        pair_val = 2 * x2
        stair_val = max(H0 + h2, x1 + x2)
        pD = pairD(rc)
        pred_W = min(pair_val, stair_val)
        pred_fail = (t >= 2 + 5 ** 0.5) and (t >= 2 + 3 ** 0.5)
        rec = {"t": "%d/%d" % (A, B), "W": str(W), "D": str(D),
               "pair_2x2": str(pair_val), "stair_H0ph2": str(stair_val),
               "pairD": str(pD), "fail": W == D,
               "W_is_min_pair_stair": W == pred_W,
               "D_is_pairD": D == pD,
               "fail_matches_theoremF": (W == D) == pred_fail}
        out["n"] += 1
        if W == D: out["n_fail_seen"] += 1
        if pred_fail: out["n_fail_pred"] += 1
        if not (rec["W_is_min_pair_stair"] and rec["D_is_pairD"]
                and rec["fail_matches_theoremF"]):
            out["mismatches"].append(rec)
        if len(out["grid"]) < 400:
            out["grid"].append(rec)
    out["all_ok"] = (len(out["mismatches"]) == 0)
    out["crossing_algebra"] = {
        "claim": "H0 + h2 = 2 x2  <=>  A^2 - 4AB - B^2 = 0  <=>  t = 2+sqrt(5)",
        "derivation": "H2 + i x2 = (A-iB)^4 => H2 = A^4-6A^2B^2+B^4, "
                      "x2 = -4AB(A^2-B^2); H0 = (A^2+B^2)^2; "
                      "H0+h2-2x2 = 2(A^2-B^2)^2 - 8AB(A^2-B^2) (branch H2>0), "
                      "zero iff A^2-B^2 = 4AB."}
    print(json.dumps(out, indent=1))

if __name__ == "__main__":
    main()
