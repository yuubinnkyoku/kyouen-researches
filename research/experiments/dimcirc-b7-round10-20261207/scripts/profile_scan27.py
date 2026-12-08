#!/usr/bin/env python3
# profile_scan27.py — rigorous finite enumeration of budget-feasible row profiles
# for B(2,b,m) at T = cap (K1755 linear region: T = m + 3b - 2 when m >= b+2).
#
# A "profile" is (n3, n2, n1, n0): how many of the R = 2b rows (fixed (x,y),
# varying z) hold 3/2/1/0 chosen points. Necessary conditions for ANY safe
# T-set (K1755/K1848, the same conditions that define the any2 search space):
#   (i)  3*n3 + 2*n2 + n1 = T          (total points)
#   (ii) 3*n3 + n2 <= 2m - 3           (Sum2 budget U; every within-row pair
#                                       sum lies in [1,U] and all are distinct)
#   (iii) n3 + n2 + n1 + n0 = R        (row count; n0 = empty rows)
#   (iv) row size <= 3                 (3-axis sum lemma K1759)
# A profile is "gen-reachable" if n1 = n0 = 0 (anneal_2bm_gen.js's {2,3}-row
# space); "full-cover" if 3*n3 + n2 == U exactly (initRandom almost never
# completes these; warm start required).
#
# This scanner does NOT prove anything about witnesses; it proves which
# profiles a cap witness could occupy, so that negative SA coverage per
# profile can be stated exactly.
#
# Usage: python3 profile_scan27.py <b> <m>  (T defaults to the K1755 cap)
import json, sys

def scan(b, m, T):
    R = 2 * b
    U = 2 * m - 3
    profs = []
    for n3 in range(0, R + 1):
        for n2 in range(0, R + 1 - n3):
            # T - 3n3 - 2n2 = n1 >= 0, rows left for n1+n0
            n1 = T - 3 * n3 - 2 * n2
            if n1 < 0:
                break
            if n3 + n2 + n1 > R:
                continue  # rows decrease as n2 grows: keep scanning
            if 3 * n3 + n2 > U:
                break  # increasing n2 only worsens the Sum2 budget
            n0 = R - n3 - n2 - n1
            profs.append((n3, n2, n1, n0))
    return U, profs

def main():
    out = {"tool": "profile_scan27.py", "kind": "finite enumeration of necessary-condition-feasible row profiles (rigorous; says nothing about witness existence)",
           "conditions": ["3n3+2n2+n1=T", "3n3+n2<=2m-3 (Sum2 budget U)", "n3+n2+n1+n0=2b", "row size <= 3 (K1759)"],
           "cells": []}
    for arg in sys.argv[1:]:
        parts = arg.split(",")
        b, m = int(parts[0]), int(parts[1])
        T = int(parts[2]) if len(parts) > 2 else m + 3 * b - 2
        U, profs = scan(b, m, T)
        rows = []
        for (n3, n2, n1, n0) in profs:
            sums = 3 * n3 + n2
            kind = []
            if n1 == 0 and n0 == 0: kind.append("gen-reachable")
            if sums == U: kind.append("full-cover")
            rows.append({"n3": n3, "n2": n2, "n1": n1, "n0": n0,
                         "sum2_used": sums, "sum2_bound": U,
                         "kind": "+".join(kind) if kind else "other"})
        out["cells"].append({"box": [2, b, m], "T": T, "U": U,
                             "n_profiles": len(provs := profs), "profiles": rows})
    print(json.dumps(out, indent=1))

main()
