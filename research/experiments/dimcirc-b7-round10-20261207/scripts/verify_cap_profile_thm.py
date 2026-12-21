#!/usr/bin/env python3
# verify_cap_profile_thm.py — independent machine verification of the
# cap-profile classification theorem (r28 hand proof).
#
# THEOREM (cap-profile 2-classification): For b >= 1, m >= b+2, at the
# linear cap T = 3b+m-2 with U = 2m-3, R = 2b, the (n3,n2,n1,n0) satisfying
#   (i) 3n3+2n2+n1 = T, (ii) 3n3+n2 <= U, (iii) n3+n2+n1+n0 = R, (iv) n_i >= 0
# are exactly:
#   m <= 3b    : {(m-b-2, 3b-m+2, 0, 0), (m-b-1, 3b-m, 1, 0)}
#   m = 3b+1   : {(2b-1, 1, 0, 0)}
#   m = 3b+2   : {(2b, 0, 0, 0)}
#   m >= 3b+3  : {} (linear cap unreachable: Sum2 budget forces branch switch)
#
# Verification: independent brute-force enumeration (quadruple loop over all
# (n3,n2,n1,n0) with 0 <= n_i <= R, no early breaks) vs theorem prediction,
# over a grid of (b, m). PASS = set equality everywhere.
import json

def brute(b, m):
    T, U, R = 3*b + m - 2, 2*m - 3, 2*b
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
    if m <= 3*b:
        return {(m-b-2, 3*b-m+2, 0, 0), (m-b-1, 3*b-m, 1, 0)}
    if m == 3*b + 1:
        return {(2*b-1, 1, 0, 0)}
    if m == 3*b + 2:
        return {(2*b, 0, 0, 0)}
    return set()

cells, fails = [], 0
for b in range(1, 13):
    for m in range(b + 2, 3*b + 5):
        bf, th = brute(b, m), theorem(b, m)
        ok = (bf == th)
        # also verify predicted profiles are individually valid & sum2 claims
        details = []
        for (n3, n2, n1, n0) in sorted(bf):
            details.append({"profile": [n3, n2, n1, n0],
                            "sum2_used": 3*n3 + n2, "U": 2*m - 3,
                            "kind": ("gen" if (n1 == 0 and n0 == 0) else
                                     ("full-cover" if 3*n3 + n2 == 2*m - 3 else "other"))})
        cells.append({"b": b, "m": m, "T": 3*b+m-2, "n_brute": len(bf),
                      "match": ok, "profiles": details})
        if not ok:
            fails += 1
            print("MISMATCH", b, m, "brute:", sorted(bf), "theorem:", sorted(th))
print(json.dumps({"tool": "verify_cap_profile_thm.py",
                  "kind": "independent brute-force verification of the cap-profile classification theorem (quadruple loop, no early break)",
                  "grid": "b=1..12, m=b+2..3b+4 (all cells)",
                  "cells_checked": len(cells), "mismatches": fails,
                  "verdict": "PASS" if fails == 0 else "FAIL",
                  "cells": cells}, indent=1))
