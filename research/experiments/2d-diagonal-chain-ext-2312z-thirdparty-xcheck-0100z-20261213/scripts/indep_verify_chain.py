#!/usr/bin/env python3
# Independent third-party verifier for diagonal-chain witnesses (2312z kit).
# Zero code sharing with the published kit (ablib.js / verify_witness.py /
# extdiag_fast.js). Geometry: from-scratch exact-integer Bareiss 4x4
# determinant on rows [x^2+y^2, x, y, 1]; det == 0 <=> the 4 points are
# concyclic or collinear (a(x^2+y^2)+bx+cy+d=0: a!=0 circle, a==0 line).
# Board index convention: idx = x*b + y (column-major, b = second board axis),
# cross-confirmed against the published method records (add 3234=(41,36) on
# the 78-board, add 3317=(41,78) on the 79-board, add 3512=(43,72) on the
# 80-board).
#
# Usage: indep_verify_chain.py <witness.json> <a> <b> <T> [<seed.json> <seed_b>]
import json, sys
from itertools import combinations

def det4(rows):
    M = [list(r) for r in rows]
    sign, prev = 1, 1
    for k in range(3):
        if M[k][k] == 0:
            swap = next((i for i in range(k + 1, 4) if M[i][k] != 0), -1)
            if swap < 0:
                return 0
            M[k], M[swap] = M[swap], M[k]
            sign = -sign
        for i in range(k + 1, 4):
            for j in range(k + 1, 4):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
            M[i][k] = 0
        prev = M[k][k]
    return sign * M[3][3]

def coords(witness, b):
    pts = []
    for p in witness:
        assert 0 <= p < len(witness) * 0 + 10**9, "bad"
        x, y = p // b, p % b
        pts.append((x, y))
    return pts

def main():
    wf, a, b, T = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    seedf, seedb = (sys.argv[5], int(sys.argv[6])) if len(sys.argv) > 6 else (None, 0)
    W = json.load(open(wf))["witness"]
    assert len(W) == T and len(set(W)) == T, "size/duplicate violation"
    pts = []
    for p in W:
        assert 0 <= p < a * b, f"point {p} outside {a}x{b} board"
        pts.append((p // b, p % b))
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    box = [max(xs) - min(xs) + 1, max(ys) - min(ys) + 1]
    bad, quads = 0, 0
    for comb in combinations(range(T), 4):
        rows = [[pts[i][0] ** 2 + pts[i][1] ** 2, pts[i][0], pts[i][1], 1] for i in comb]
        quads += 1
        if det4(rows) == 0:
            bad += 1
            if bad <= 5:
                print("FORBIDDEN:", [pts[i] for i in comb], file=sys.stderr)
    res = {"a": a, "b": b, "T": T, "points": T, "quads_checked": quads,
           "forbidden": bad, "safe": bad == 0, "tight_box": box,
           "x_range": [min(xs), max(xs)], "y_range": [min(ys), max(ys)]}
    if seedf:
        S = json.load(open(seedf))["witness"]
        cs = set((p // seedb, p % seedb) for p in S)
        cw = set(pts)
        res["nesting_seed_subset_coords"] = cs.issubset(cw)
        res["added_coords"] = sorted(cw - cs)
    print(json.dumps(res))
    sys.exit(0 if bad == 0 and (seedf is None or res["nesting_seed_subset_coords"]) else 1)

main()
