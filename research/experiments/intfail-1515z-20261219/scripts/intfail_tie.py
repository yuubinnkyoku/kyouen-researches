#!/usr/bin/env python3
"""intfail_tie.py — Theorem T: exact biconditional for same-side pair-structure
ties in the k-ladder.

Structure: S(r', R) = {(0,-H0), (+-x_{r'}, -h_{r'}), (+-x_R, -h_R)} where
h_r = |H_r|, x_r = |x_r|, rung coordinates from rung_coords(k, A, B).
R = rung with larger |x| (tie broken toward larger h), r' = the other rung.

Theorem T (claim): W(S) = D(S) = 2 x_R  <=>  (T1') and (T2') where
  (T1') x_R + h_R >= x_{r'} + h_{r'}
  (T2') 2 x_R + min(h_R, h_{r'}) >= H0
(all exact integer comparisons; W(S) = max(xspan, yspan) of S,
 D(S) = max(uspan, vspan) of S in the 45-degree frame u = x-y, v = x+y).

This mode verifies the biconditional exhaustively over rung pairs for a grid of
(k, t) spots (integer and rational t), counting any mismatch. It also records
ties at values OTHER than 2 x_R (structure-internal ties of a different kind).
"""
import json, sys
from itertools import combinations
from intfail_census import model_points, rung_coords

def spans_S(pts, idx):
    xs = [pts[i][0] for i in idx]; ys = [pts[i][1] for i in idx]
    us = [pts[i][0] - pts[i][1] for i in idx]
    vs = [pts[i][0] + pts[i][1] for i in idx]
    W = max(max(xs) - min(xs), max(ys) - min(ys))
    D = max(max(us) - min(us), max(vs) - min(vs))
    return W, D

def structure_indices(k, rp, R, rc):
    """Point indices of the bottom-side structure: r0- is index 1;
    rung r points are 2+(r-1)*4 + s, s = 0:(+,+), 1:(+,-), 2:(-,+), 3:(-,-)
    where the signs multiply the STORED (x_r, H_r). The bottom pair of rung r
    is the two points with negative y-coordinate: s in (1,3) if H_r > 0,
    s in (0,2) if H_r < 0."""
    idx = [1]
    for r in (rp, R):
        base = 2 + (r - 1) * 4
        if rc[r][0] > 0:
            idx.append(base + 1); idx.append(base + 3)
        else:
            idx.append(base + 0); idx.append(base + 2)
    return idx

def check_spot(k, A, B):
    """All rung pairs of this (k, t=A/B): biconditional check. Returns list of
    per-pair records (only mismatches + tie-value anomalies are interesting)."""
    rc = rung_coords(k, A, B)
    H0 = rc[0][0]
    pts = model_points(k, A, B)
    recs = []
    for (a, b) in combinations(range(1, k + 1), 2):
        xa, ha = abs(rc[a][1]), abs(rc[a][0])
        xb, hb = abs(rc[b][1]), abs(rc[b][0])
        # R = larger |x|; tie -> larger h
        if xb > xa or (xb == xa and hb > ha):
            R, rp, xR, hR, xrp, hrp = b, a, xb, hb, xa, ha
        else:
            R, rp, xR, hR, xrp, hrp = a, b, xa, ha, xb, hb
        idx = structure_indices(k, rp, R, rc)
        W, D = spans_S(pts, idx)
        tie2x = (W == D == 2 * xR)
        t1 = (xR + hR >= xrp + hrp)
        t2 = (2 * xR + min(hR, hrp) >= H0)
        pred = t1 and t2
        rec = {"k": k, "t": "%d/%d" % (A, B) if B > 1 else "%d" % A,
               "rp": rp, "R": R, "W": str(W), "D": str(D), "2xR": str(2 * xR),
               "tie_at_2xR": tie2x, "T1": t1, "T2": t2,
               "mismatch": (tie2x != pred)}
        if W == D and not tie2x:
            rec["tie_other_value"] = True
        recs.append(rec)
    return recs

def main():
    spots = []
    # integer t grid
    for k in range(1, 11):
        for t in range(2, 26):
            spots.append((k, t, 1))
    # rational t grid
    for k in range(1, 8):
        for B in range(2, 8):
            for A in range(B + 1, 4 * B + 2):
                spots.append((k, A, B))
    out = {"n_spots": len(spots), "n_pairs": 0, "mismatches": [],
           "ties_other_value": [], "n_tie2x": 0, "n_pred": 0}
    for (k, A, B) in spots:
        for r in check_spot(k, A, B):
            out["n_pairs"] += 1
            if r["tie_at_2xR"]:
                out["n_tie2x"] += 1
            if r["T1"] and r["T2"]:
                out["n_pred"] += 1
            if r["mismatch"]:
                out["mismatches"].append(r)
            if r.get("tie_other_value"):
                out["ties_other_value"].append(r)
    out["biconditional_holds"] = (len(out["mismatches"]) == 0)
    print(json.dumps(out, indent=1))

if __name__ == "__main__":
    main()
