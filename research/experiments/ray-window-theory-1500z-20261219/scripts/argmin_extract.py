#!/usr/bin/env python3
"""Brute-force extraction of ALL argmin 5-subsets for W and D at given (k,t).
C(4k+2,5) enumeration, exact integers. Reports point labels and structure
classification (rung-0 / horizontal pair / vertical pair / diagonal, etc.).
"""
import sys, json
from itertools import combinations
from intfail_census_ext import model_points, pt_label, WD_core, rung_coords

def argmin_subsets(k, t):
    pts = model_points(k, t, 1)
    n = len(pts)
    X = [p[0] for p in pts]; Y = [p[1] for p in pts]
    U = [X[i] - Y[i] for i in range(n)]
    V = [X[i] + Y[i] for i in range(n)]
    Wbest = None; Dbest = None
    Wsets = []; Dsets = []
    for idx in combinations(range(n), 5):
        xs = max(X[i] for i in idx) - min(X[i] for i in idx)
        ys = max(Y[i] for i in idx) - min(Y[i] for i in idx)
        v = xs if xs > ys else ys
        if Wbest is None or v < Wbest:
            Wbest = v; Wsets = [idx]
        elif v == Wbest:
            Wsets.append(idx)
        us = max(U[i] for i in idx) - min(U[i] for i in idx)
        vs = max(V[i] for i in idx) - min(V[i] for i in idx)
        v = us if us > vs else vs
        if Dbest is None or v < Dbest:
            Dbest = v; Dsets = [idx]
        elif v == Dbest:
            Dsets.append(idx)
    return Wbest, Wsets, Dbest, Dsets, (X, Y, U, V)

def classify(k, idx):
    labs = sorted(pt_label(k, i) for i in idx)
    return labs

if __name__ == "__main__":
    out = {}
    for (k, t) in [(12, 7), (14, 8), (13, 8), (22, 14)]:
        Wbest, Wsets, Dbest, Dsets, _ = argmin_subsets(k, t)
        Wc, Dc, wp, dp = WD_core([p[0] for p in model_points(k, t, 1)],
                                  [p[1] for p in model_points(k, t, 1)])
        assert Wbest == Wc and Dbest == Dc, "core mismatch!"
        rec = {"k": k, "t": t, "W": str(Wbest), "D": str(Dbest),
               "fail": Wbest == Dbest,
               "n_W_argmin": len(Wsets), "n_D_argmin": len(Dsets),
               "W_sets": [classify(k, s) for s in Wsets[:40]],
               "D_sets": [classify(k, s) for s in Dsets[:40]]}
        out["%d/%d" % (k, t)] = rec
        print(json.dumps(rec, indent=1))