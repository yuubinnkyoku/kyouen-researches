#!/usr/bin/env python3
"""Machine calibration for the row-pair-sum budget theorem on B(2,b,m).

Theorem (hand proof, universal; this script only CALIBRATES on witnesses):
  For a safe set S in B(2,b,m) with A = S cap {x=0}, B = S cap {x=1} and row
  projections A_y, B_y (y=0..b-1):
    (i)   |A_y|, |B_y| <= 3                        (row cap: 4 collinear)
    (ii)  Sum2(A_y) pairwise disjoint over y      (planar bisector lemma)
    (iii) Sum2(A_y) cap Sum2(B_y') = empty for all y,y'  (classification case C)
    (iv)  all sums in [1, 2m-3]
  Hence sum_y C(a_y,2) + sum_y C(b_y,2) <= 2m-3, and maximizing
  |S| = sum(a_y+b_y) under this budget (slots cost 0,0,1,3 for size 0..3)
  gives   K_circ(2,b,m) <= min( 2b + min(2b,2m-3) + floor(max(0,2m-3-2b)/2), 6b )
        = min(m+3b-2, 6b)   in the linear regime m >= b+2.

This script checks, for each witness JSON (fields: box [2,b,m], witness [ids];
index decoding idx = z*(2b) + y*2 + x, same as verify_witness.py):
  1. the 2b Sum2 sets are pairwise disjoint and inside [1, 2m-3]
  2. row sizes are <= 3
  3. budget usage <= 2m-3
  4. size <= the budget bound (and whether it meets it exactly)

Usage: python3 budget_check.py witness1.json [witness2.json ...]
"""
import json
import sys
from itertools import combinations


def sum2(zs):
    return {a + b for a, b in combinations(sorted(zs), 2)}


def budget_bound(b, m):
    B = 2 * m - 3
    return min(2 * b + min(2 * b, B) + max(0, B - 2 * b) // 2, 6 * b)


def check(path):
    with open(path) as f:
        j = json.load(f)
    a_dim, b, m = j["box"]
    assert a_dim == 2, f"{path}: not a (2,b,m) box"
    pts = [
        (i % 2, (i // 2) % b, i // (2 * b)) for i in j["witness"]
    ]
    A = [p for p in pts if p[0] == 0]
    B = [p for p in pts if p[0] == 1]
    sets, names, rows = [], [], {}
    for sl, P in ((0, A), (1, B)):
        for y in range(b):
            zs = [p[2] for p in P if p[1] == y]
            sets.append(sum2(zs))
            names.append(('A' if sl == 0 else 'B') + str(y))
            rows[('A' if sl == 0 else 'B') + str(y)] = len(zs)
    cap_ok = all(v <= 3 for v in rows.values())
    lo, hi = 1, 2 * m - 3
    range_ok = all(lo <= s <= hi for S in sets for s in S)
    disjoint = True
    collisions = []
    for i in range(len(sets)):
        for k in range(i + 1, len(sets)):
            inter = sets[i] & sets[k]
            if inter:
                disjoint = False
                collisions.append((names[i], names[k], sorted(inter)))
    used = sum(len(S) for S in sets)
    bound = budget_bound(b, m)
    return {
        "path": path,
        "b": b,
        "m": m,
        "size": len(pts),
        "bound": bound,
        "meets_bound": len(pts) == bound,
        "row_cap_ok": cap_ok,
        "sum2_range_ok": range_ok,
        "sum2_pairwise_disjoint": disjoint,
        "collisions": collisions,
        "budget_used": used,
        "budget_max": 2 * m - 3,
        "row_sizes": rows,
    }


def main():
    ok = True
    for path in sys.argv[1:]:
        r = check(path)
        line_ok = (
            r["row_cap_ok"]
            and r["sum2_range_ok"]
            and r["sum2_pairwise_disjoint"]
            and r["budget_used"] <= r["budget_max"]
            and r["size"] <= r["bound"]
        )
        ok = ok and line_ok
        print(
            f"b={r['b']} m={r['m']:2d} size={r['size']:2d} bound={r['bound']:2d} "
            f"cap_ok={r['row_cap_ok']} disjoint={r['sum2_pairwise_disjoint']} "
            f"range_ok={r['sum2_range_ok']} budget={r['budget_used']}/{r['budget_max']} "
            f"rows={list(r['row_sizes'].values())} "
            f"{'PASS' if line_ok else 'FAIL'}"
        )
        if r["collisions"]:
            print("  collisions:", r["collisions"])
    print("ALL PASS" if ok else "SOME FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
