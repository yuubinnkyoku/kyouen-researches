#!/usr/bin/env python3
# count_allfull.py — INDEPENDENT exact count of maximal safe configurations
# at the ALL-FULL level Sigma = 4(q-1) = 24 for q=7 on the 4 x m board.
# Same mathematical method as count_allfull.js (inclusion-exclusion over
# violating catalog circles; see that file's header for the lemma and the
# identity), but written independently: catalog built from scratch with
# Fraction circumcenters (code taken verbatim from the published
# census_stage2.py build_catalog), plain Python dicts, exact ints.
#
#   python3 count_allfull.py ie <m>
#   python3 count_allfull.py brute <m>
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

def split(m, cat):
    out_cols, in_cols = [], []
    for c in cat:
        oc = [[x for (x, y) in c if y == 0], [x for (x, y) in c if y == 3]]
        ic = [[x for (x, y) in c if y == 1], [x for (x, y) in c if y == 2]]
        assert len(c) == 8 and sum(len(s) for s in oc) == 4 and sum(len(s) for s in ic) == 4, \
            f"unexpected circle split: {sorted(c)}"
        out_cols.append(oc); in_cols.append(ic)
    return out_cols, in_cols

def row_overlaps(r, cols, idx):
    s = set(r)
    return tuple(len(s.intersection(cols[t][idx])) for t in range(len(cols)))

def main():
    mode = sys.argv[1]
    m = int(sys.argv[2])
    cat = build_catalog(m)
    NC = len(cat)
    out_cols, in_cols = split(m, cat)
    rows = list(combinations(range(m), 6))
    T = len(rows) ** 4

    if mode == "brute":
        ov  = [row_overlaps(r, out_cols, 0) for r in rows]
        ov3 = [row_overlaps(r, out_cols, 1) for r in rows]
        iv  = [row_overlaps(r, in_cols, 0) for r in rows]
        iv2 = [row_overlaps(r, in_cols, 1) for r in rows]
        n = 0
        for a in range(len(rows)):
            A0 = ov[a]
            for b in range(len(rows)):
                A3 = ov3[b]
                for c in range(len(rows)):
                    s01 = [A0[t] + A3[t] for t in range(NC)]
                    B1 = iv[c]
                    for d in range(len(rows)):
                        B2 = iv2[d]
                        ok = True
                        for t in range(NC):
                            if s01[t] + B1[t] + B2[t] >= 7:
                                ok = False; break
                        if ok:
                            n += 1
        print(json.dumps({"mode": mode, "m": m, "NC": NC, "count": n}))
        return

    # ie
    def build_side(cols, ia, ib):
        ova = [row_overlaps(r, cols, ia) for r in rows]
        ovb = [row_overlaps(r, cols, ib) for r in rows]
        table = {}
        for A in ova:
            for B in ovb:
                W = [(t, A[t] + B[t]) for t in range(NC) if A[t] + B[t] >= 3]
                if not W:
                    continue
                k = len(W)
                for sub in range(1 << k):
                    smask = 0
                    packed = 0
                    for i in range(k):
                        if (sub >> i) & 1:
                            t, s = W[i]
                            smask |= 1 << t
                            if s >= 4:
                                packed |= 1 << t
                    key = (smask, packed)
                    table[key] = table.get(key, 0) + 1
        return table

    A = build_side(out_cols, 0, 1)
    B = build_side(in_cols, 0, 1)
    by_s_A, by_s_B = {}, {}
    for (smask, packed), cnt in A.items():
        by_s_A.setdefault(smask, []).append((packed, cnt))
    for (smask, packed), cnt in B.items():
        by_s_B.setdefault(smask, []).append((packed, cnt))
    N = T
    n_s = 0
    for smask, list_a in by_s_A.items():
        if smask == 0:
            continue
        list_b = by_s_B.get(smask)
        if not list_b:
            continue
        n_s += 1
        sign = -1 if bin(smask).count("1") % 2 else 1
        V = 0
        for pa, ca in list_a:
            for pb, cb in list_b:
                if (pa | pb) != smask:
                    continue
                V += ca * cb
        N += sign * V
    print(json.dumps({"mode": "ie", "m": m, "NC": NC, "rows": len(rows),
                      "total_tuples": T, "tableA": len(A), "tableB": len(B),
                      "subsets_used": n_s, "count": N}))

main()
