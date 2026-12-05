#!/usr/bin/env python3
# enum_allfull.py — dedicated set-based ENUMERATOR of all-full (Sigma=24)
# maximal safe configurations for q=7 on 4 x m (m <= 9).  Row-by-row
# enumeration with per-circle cap pruning (row3 counted against remaining
# caps).  Used to (a) dump the m=8 solution list for published-geom
# verification, (b) cross-check the IE/brute counts by full enumeration
# with a different search order than count_allfull.py brute.
# Catalog: build_catalog VERBATIM from the published census_stage2.py
# (from-scratch Fraction circumcenters, >= 7 board points).
import sys, json
from fractions import Fraction
from itertools import combinations

def build_catalog(m):
    pts = [(x, y) for y in range(4) for x in range(m)]
    circles = {}
    for p, q, r in combinations(pts, 3):
        d = (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])
        if d == 0:
            continue
        ax, ay = p; bx, by = q; cx, cy = r
        d2 = 2*(ax*(by-cy) + bx*(cy-ay) + cx*(ay-by))
        ux = ((ax*ax+ay*ay)*(by-cy) + (bx*bx+by*by)*(cy-ay) + (cx*cx+cy*cy)*(ay-by)) / d2
        uy = ((ax*ax+ay*ay)*(cx-bx) + (bx*bx+by*by)*(ax-cx) + (cx*cx+cy*cy)*(bx-ax)) / d2
        r2 = (ax-ux)**2 + (ay-uy)**2
        circles.setdefault((ux, uy, r2), set()).update([p, q, r])
    fam = set()
    for (ux, uy, r2), _ in circles.items():
        full = frozenset((x, y) for (x, y) in pts if (x-ux)**2 + (y-uy)**2 == r2)
        if len(full) >= 7:
            fam.add(full)
    return [frozenset(c) for c in fam]

def main():
    m = int(sys.argv[1])
    dump = sys.argv[2] if len(sys.argv) > 2 else None
    cat = build_catalog(m)
    NC = len(cat)
    # per circle, per row: frozenset of columns
    crow = [[frozenset(x for (x, y) in c if y == r) for r in range(4)] for c in cat]
    rows = [frozenset(r) for r in combinations(range(m), 6)]
    # precompute per-row-subset contribution vectors
    contrib = []  # contrib[r][subset index] = tuple of counts per circle
    for r in range(4):
        contrib.append({})
        for s in rows:
            v = tuple(len(s & crow[t][r]) for t in range(NC))
            contrib[r][s] = v
    sols = []
    for r0 in rows:
        c0 = contrib[0][r0]
        if any(c0[t] > 6 for t in range(NC)):
            continue
        for r1 in rows:
            c1 = contrib[1][r1]
            if any(c0[t] + c1[t] > 6 for t in range(NC)):
                continue
            for r2 in rows:
                c2 = contrib[2][r2]
                if any(c0[t] + c1[t] + c2[t] > 6 for t in range(NC)):
                    continue
                for r3 in rows:
                    c3 = contrib[3][r3]
                    ok = True
                    for t in range(NC):
                        if c0[t] + c1[t] + c2[t] + c3[t] > 6:
                            ok = False; break
                    if ok:
                        sols.append([sorted(r0), sorted(r1), sorted(r2), sorted(r3)])
    print(json.dumps({"m": m, "NC": NC, "count": len(sols)}))
    if dump:
        with open(dump, "w") as f:
            for s in sols:
                f.write(json.dumps({"m": m, "q": 7, "size": 24, "profile": [6, 6, 6, 6],
                                    "perm": 0, "i": 0, "j": 0, "rows": s}) + "\n")

main()
