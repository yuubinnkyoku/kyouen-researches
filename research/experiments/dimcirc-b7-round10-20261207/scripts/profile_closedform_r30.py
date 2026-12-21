#!/usr/bin/env python3
# profile_closedform_r30.py — closed-form classification of budget-feasible row
# profiles at the K1755 cap T* = min(m+3b-2, 2b+2m-3, 6b), checked against the
# profile_scan27.py-style exhaustive enumeration for b=2..15, m=2..45.
#
# Closed form (proved in the round30 log from K1755/K1759 necessary conditions;
# key identity n0 = (2b+2m-3-T) - n3 - slack):
#   m <= b+1        : exactly {(0, 2m-3, 2b-2m+3, 0)}            (Sum2-perfect, no 3-rows)
#   b+2 <= m <= 3b  : exactly {(m-b-2, 3b-m+2, 0, 0) gen, (m-b-1, 3b-m, 1, 0) full-cover}
#   m == 3b+1       : exactly {(2b-1, 1, 0, 0)}                  (gen only)
#   m >= 3b+2       : exactly {(2b, 0, 0, 0)}                     (all rows size 3)
import json

def enumerate_profiles(b, m, T):
    R, U = 2*b, 2*m-3
    profs = []
    for n3 in range(0, R+1):
        for n2 in range(0, R+1-n3):
            n1 = T - 3*n3 - 2*n2
            if n1 < 0: break
            if n3+n2+n1 > R: continue
            if 3*n3+n2 > U: break
            profs.append((n3, n2, n1, R-n3-n2-n1))
    return profs

def cap(b, m):
    return min(m+3*b-2, 2*b+2*m-3, 6*b)

def closed_form(b, m):
    if m <= b+1:
        return [(0, 2*m-3, 2*b-2*m+3, 0)]
    if m >= 3*b+2:
        return [(2*b, 0, 0, 0)]
    if m == 3*b+1:
        return [(2*b-1, 1, 0, 0)]
    return [(m-b-2, 3*b-m+2, 0, 0), (m-b-1, 3*b-m, 1, 0)]

def main():
    mismatches = []
    checked = 0
    for b in range(2, 16):
        for m in range(2, 46):
            T = cap(b, m)
            enum = sorted(enumerate_profiles(b, m, T))
            cf = sorted(set(closed_form(b, m)))
            checked += 1
            if enum != cf:
                mismatches.append({"box": [2, b, m], "T": T, "enum": enum, "closed_form": cf})
    out = {"tool": "profile_closedform_r30.py",
           "claim": "at T*=min(m+3b-2, 2b+2m-3, 6b) the necessary-condition-feasible row profiles are exactly the closed-form list (4 regions)",
           "range_checked": "b=2..15, m=2..45",
           "cells_checked": checked, "mismatches": mismatches,
           "all_match": len(mismatches) == 0}
    print(json.dumps(out, indent=1))

main()
