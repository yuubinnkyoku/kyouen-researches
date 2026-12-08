#!/usr/bin/env python3
# verify_capm1_profile_thm.py — independent machine verification of the
# cap-minus-1 profile classification (r28 hand derivation).
#
# THEOREM (cap-1 profile classification): For b >= 1, m >= b+2, at
# T = 3b+m-3 (one below the linear cap), with U = 2m-3, R = 2b, the
# feasible (n3,n2,n1,n0) are exactly (subject to n2 >= 0, n3 >= 0):
#   P1 (m-b-3, 3b-m+3, 0, 0)  sum2 = 2m-6 = U-3   [gen]
#   P2 (m-b-2, 3b-m+1, 1, 0)  sum2 = 2m-5 = U-2
#   P3 (m-b-1, 3b-m-1, 2, 0)  sum2 = 2m-4 = U-1
#   P4 (m-b-1, 3b-m,   0, 1)  sum2 = 2m-4 = U-1
#   P5 (m-b,   3b-m-3, 3, 0)  sum2 = 2m-3 = U     [full-cover]
# with infeasible entries dropped (n3 < 0 or n2 < 0).
import json

def brute(b, m):
    T, U, R = 3*b + m - 3, 2*m - 3, 2*b
    out = set()
    for n3 in range(R + 1):
        for n2 in range(R + 1):
            for n1 in range(R + 1):
                n0 = R - n3 - n2 - n1
                if n0 < 0: continue
                if 3*n3 + 2*n2 + n1 != T: continue
                if 3*n3 + n2 > U: continue
                out.add((n3, n2, n1, n0))
    return out

def theorem(b, m):
    cands = [(m-b-3, 3*b-m+3, 0, 0), (m-b-2, 3*b-m+1, 1, 0),
             (m-b-1, 3*b-m-1, 2, 0), (m-b-1, 3*b-m, 0, 1),
             (m-b, 3*b-m-3, 3, 0)]
    return {c for c in cands if c[0] >= 0 and c[1] >= 0}

cells, fails = [], 0
for b in range(1, 13):
    for m in range(b + 2, 3*b + 5):
        bf, th = brute(b, m), theorem(b, m)
        ok = (bf == th)
        cells.append({"b": b, "m": m, "T": 3*b+m-3, "n_brute": len(bf), "match": ok,
                      "profiles": sorted(list(bf))})
        if not ok:
            fails += 1
            print("MISMATCH", b, m, "brute:", sorted(bf), "theorem:", sorted(th))
print(json.dumps({"tool": "verify_capm1_profile_thm.py",
                  "kind": "independent brute-force verification of the cap-1 profile classification",
                  "grid": "b=1..12, m=b+2..3b+4",
                  "cells_checked": len(cells), "mismatches": fails,
                  "verdict": "PASS" if fails == 0 else "FAIL",
                  "cells": cells}, indent=1))
