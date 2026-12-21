#!/usr/bin/env python3
"""Independent Python cross-check for the m* (safe full-row config) result.

System 2 (independent of the JS searcher's iteration logic):
  - uses the exact integer catalog from build_catalog.py (itself cross-checked
    against the published census counts), but iterates configurations with
    plain itertools.product and checks safety circle-by-circle.
  - m=4,5,6: expect 0 safe configs (NONE).
  - m=7: count all safe configs (cross-check against JS count mode).

System 3 (catalog-free, for m=5):
  - direct 5-subset check: a config is unsafe iff some 5 of its 16 stones are
    concyclic or collinear (exact integer/Fraction determinant test).
  - 5^4 = 625 configs on m=5 -> fully catalog-free NONE confirmation.
"""
import json
import sys
from fractions import Fraction
from itertools import combinations, product


def load_catalog(m):
    d = json.load(open("catalog.json"))
    return d[str(m)]["circles"]


def safe_catalog(m, rows, circles):
    """rows: list of 4 frozensets of columns; circles: per-row column lists."""
    for c in circles:
        n = 0
        for y in range(4):
            n += len(rows[y] & set(c[y]))
            if n >= 5:
                return False
    return True


def five_concyclic_or_collinear(pts):
    """pts: 5 (x,y) integer points. True iff concyclic or collinear (exact)."""
    # collinear?
    (x1, y1), (x2, y2) = pts[0], pts[1]
    dx1, dy1 = x2 - x1, y2 - y1
    coll = all(dx1 * (y3 - y1) == dy1 * (x3 - x1) for (x3, y3) in pts[2:])
    if coll:
        return True
    # concyclic? circle through first 3 points, check other 2
    (x3, y3) = pts[2]
    a = (x1*x1 + y1*y1, x1, y1, 1)
    b = (x2*x2 + y2*y2, x2, y2, 1)
    c = (x3*x3 + y3*y3, x3, y3, 1)
    def det3(r1, r2, r3, cols):
        m = [[r1[i] for i in cols], [r2[i] for i in cols], [r3[i] for i in cols]]
        return (m[0][0]*(m[1][1]*m[2][2] - m[1][2]*m[2][1])
                - m[0][1]*(m[1][0]*m[2][2] - m[1][2]*m[2][0])
                + m[0][2]*(m[1][0]*m[2][1] - m[1][1]*m[2][0]))
    A = det3(a, b, c, (1, 2, 3))
    B = -det3(a, b, c, (0, 2, 3))
    C = det3(a, b, c, (0, 1, 3))
    D = -det3(a, b, c, (0, 1, 2))
    for (x, y) in pts[3:]:
        if A*(x*x + y*y) + B*x + C*y + D == 0:
            return True
    return False


def config_safe_circular_free(m, rows):
    stones = [(c, y) for y in range(4) for c in rows[y]]
    for five in combinations(stones, 5):
        if five_concyclic_or_collinear(five):
            return False
    return True


def main():
    out = {}
    for m in [4, 5, 6, 7]:
        circles = load_catalog(m)
        cols = list(combinations(range(m), 4))
        count = 0
        first = None
        for rows in product(cols, repeat=4):
            fs = [frozenset(r) for r in rows]
            if safe_catalog(m, fs, circles):
                count += 1
                if first is None:
                    first = [list(r) for r in rows]
        out[m] = {"count": count, "first": first}
        print(f"m={m}: catalog-based count={count} first={first}")
    # catalog-free check for m=5 (all 625 configs)
    m = 5
    cols = list(combinations(range(m), 4))
    n_safe = 0
    for rows in product(cols, repeat=4):
        if config_safe_circular_free(m, rows):
            n_safe += 1
    print(f"m=5: catalog-free count={n_safe}")
    out["5_catalog_free"] = n_safe
    json.dump(out, open("crosscheck_py.json", "w"), indent=1)
    print("written crosscheck_py.json")


if __name__ == "__main__":
    main()
