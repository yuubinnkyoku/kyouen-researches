#!/usr/bin/env python3
"""Catalog-free geometric verification of full-row maximal safe configurations.

Input: JSON list of witnesses; each witness is a list of w rows, row r being the
sorted list of empty columns E_r. Stones S = all (x, r) with x not in E_r.

Checks (all with exact integer arithmetic, no catalog):
  (R) row sizes: |E_r| = m-(q-1) for every row  (=> every row has exactly q-1 stones,
      so adding any stone to any empty cell gives q stones in a row: maximality).
  (L) no q collinear stones: for every pair of stones, count stones on that line.
  (C) no q concyclic stones: for every triple of non-collinear stones, count stones
      on that circle.  (Any q concyclic stones contain 3 non-collinear ones when q>=3.)
Exit code 1 on any failure; prints a summary.
"""
import json, sys
from fractions import Fraction
from math import gcd

def line_through(p1, p2):
    (x1, y1), (x2, y2) = p1, p2
    # ax + by = c
    a, b, c = y2 - y1, x1 - x2, x1 * y2 - x2 * y1
    g = gcd(gcd(abs(a), abs(b)), abs(c)) or 1
    return (a // g, b // g, c // g)

def circle_through(p1, p2, p3):
    (x1, y1), (x2, y2), (x3, y3) = p1, p2, p3
    d = (x1 - x2) * (y1 - y3) - (x1 - x3) * (y1 - y2)
    if d == 0:
        return None
    r1 = Fraction(-(x1**2 - x2**2) - (y1**2 - y2**2))
    r2 = Fraction(-(x1**2 - x3**2) - (y1**2 - y3**2))
    b = (r1 * (y1 - y3) - r2 * (y1 - y2)) / d
    c = ((x1 - x2) * r2 - (x1 - x3) * r1) / d
    dd = Fraction(-x1**2 - y1**2) - b * x1 - c * y1
    den = b.denominator * c.denominator * dd.denominator
    return (den, int(b * den), int(c * den), int(dd * den))

def verify(w, m, q, E):
    assert len(E) == w, "row count"
    k = m - (q - 1)
    for r in range(w):
        assert len(E[r]) == k, f"row {r} has {len(E[r])} empties, expected {k}"
        assert all(0 <= x < m for x in E[r])
        assert len(set(E[r])) == len(E[r])
    stones = [(x, r) for r in range(w) for x in range(m) if x not in E[r]]
    n = len(stones)
    assert n == w * (q - 1), f"stone count {n}"
    # (L) collinearity
    for i in range(n):
        for j in range(i + 1, n):
            a, b, c = line_through(stones[i], stones[j])
            cnt = sum(1 for (x, y) in stones if a * x + b * y == c)
            if cnt >= q:
                return False, f"line with {cnt} stones"
    # (C) concyclicity
    for i in range(n):
        for j in range(i + 1, n):
            for kk in range(j + 1, n):
                circ = circle_through(stones[i], stones[j], stones[kk])
                if circ is None:
                    continue
                A, B, C, D = circ
                cnt = sum(1 for (x, y) in stones if A * (x * x + y * y) + B * x + C * y + D == 0)
                if cnt >= q:
                    return False, f"circle with {cnt} stones"
    return True, "ok"

def main():
    data = json.load(open(sys.argv[1]))
    w, m, q = data["dim"], data["m"], data["q"]
    fails = 0
    for idx, E in enumerate(data["witnesses"]):
        ok, msg = verify(w, m, q, E)
        if not ok:
            print(f"FAIL witness {idx}: {msg}")
            fails += 1
    print(json.dumps({"dim": w, "m": m, "q": q, "checked": len(data["witnesses"]), "failures": fails}))
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
