#!/usr/bin/env python3
# indep_quad_profile_check.py — independent recomputation of two structural
# facts asserted by the 1415z kit README:
#  X7: forbidden-quad counts (collinear + concyclic) on (8,8) and (8,9) boards
#      must equal the engine-reported nCol/nCirc in cp5_8x8_16.json and
#      cp5_8x9_17.json.
#  X8: the Lemma-S-admissible column profiles for (8,8)@16 (16 points,
#      8 columns, k_i <= 3, sum C(k_i,2) <= 2b-3 = 13) are exactly the 8
#      profiles listed in the README.
# Zero shared code with the engine (uses Fraction circumcircle, same
# predicate family as indep_witness_check.py).
import json
from fractions import Fraction
from itertools import combinations

def circle3(p1, p2, p3):
    (ax, ay), (bx, by), (cx, cy) = p1, p2, p3
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    if d == 0:
        return None
    a2, b2, c2 = ax*ax+ay*ay, bx*bx+by*by, cx*cx+cy*cy
    ux = Fraction(a2*(by-cy) + b2*(cy-ay) + c2*(ay-by), d)
    uy = Fraction(a2*(cx-bx) + b2*(ax-cx) + c2*(bx-ax), d)
    return ux, uy, (ux-ax)**2 + (uy-ay)**2

def cross3(o, a, b):
    return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])

def count_quads(a, b):
    pts = [(x, y) for x in range(a) for y in range(b)]
    nCol = nCirc = 0
    for (i, j, k, l) in combinations(range(len(pts)), 4):
        p, q, r, s = pts[i], pts[j], pts[k], pts[l]
        if cross3(p, q, r) == 0 and cross3(p, q, s) == 0:
            nCol += 1
            continue
        c = circle3(p, q, r)
        if c is not None:
            ux, uy, r2 = c
            if (s[0]-ux)**2 + (s[1]-uy)**2 == r2:
                nCirc += 1
    return nCol, nCirc

def lemmaS_profiles(a, b, T):
    # column profiles: T points over a columns, k_i in 0..3,
    # sum C(k_i,2) <= 2b-3 (Lemma S pair-sum budget)
    budget = 2 * b - 3
    out = []
    def rec(col, remaining, partial, sumpair):
        if col == a:
            if remaining == 0:
                out.append((tuple(partial), sumpair))
            return
        for k in range(0, min(3, remaining) + 1):
            rec(col + 1, remaining - k, partial + [k], sumpair + k * (k - 1) // 2)
    rec(0, T, [], 0)
    return sorted([p for (p, sp) in out if sp <= budget], reverse=True), budget

def main():
    ok = True
    # X7: quad counts
    for (a, b, jf) in [(8, 8, "/home/user/kit1415z/output/cp5_8x8_16.json"),
                       (8, 9, "/home/user/kit1415z/output/cp5_8x9_17.json")]:
        d = json.load(open(jf))
        nCol, nCirc = count_quads(a, b)
        match = (nCol == d["nCol"] and nCirc == d["nCirc"])
        print(f"X7 ({a},{b}): indep nCol={nCol} nCirc={nCirc} | kit nCol={d['nCol']} nCirc={d['nCirc']} -> {'MATCH' if match else 'MISMATCH'}")
        ok &= match
    # X8: Lemma-S profiles for (8,8)@16
    profs, budget = lemmaS_profiles(8, 8, 16)
    readme_profiles = [(3,3,3,3,1,1,1,1), (3,3,3,3,2,1,1,0), (3,3,3,2,2,1,1,1),
                       (3,3,3,2,2,2,1,0), (3,3,2,2,2,2,1,1), (3,3,2,2,2,2,2,0),
                       (3,2,2,2,2,2,2,1), (2,2,2,2,2,2,2,2)]
    indep = sorted(profs, reverse=True)
    ref = sorted(readme_profiles, reverse=True)
    match = indep == ref
    print(f"X8 (8,8)@16 budget<= {budget}: indep count={len(indep)} readme count={len(ref)} -> {'MATCH' if match else 'MISMATCH'}")
    if not match:
        print("  indep-only:", [p for p in indep if p not in ref])
        print("  readme-only:", [p for p in ref if p not in indep])
    ok &= match
    print("QUAD-PROFILE-RESULT:", "ALL-OK" if ok else "BAD-FOUND")
    return 0 if ok else 1

if __name__ == "__main__":
    import sys
    sys.exit(main())
