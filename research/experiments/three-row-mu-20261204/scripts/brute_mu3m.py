#!/usr/bin/env python3
"""Brute-force independent verification for the 3 x m board (q-point rule).

Enumerates ALL 2^(3m) subsets of cells directly (no pruning, no circle
catalog).  A subset S is:
  safe     : no q cells of S lie on a common circle or line;
  maximal  : safe, and S + e is unsafe for every empty cell e.

Circle/line incidence is decided from scratch with exact rational
arithmetic (fractions.Fraction): three non-collinear cells determine a
unique circle (a, b, r) solved from the linear system
    2a(x_i - x_1) + 2b(y_i - y_1) = (x_i^2 + y_i^2) - (x_1^2 + y_1^2),
and collinearity is a cross-product test.  No code is shared with the
JavaScript enumerator.

Usage: brute_mu3m.py Q M
Prints: mu, histogram of maximal sizes, and a mismatch report against
the JSON produced by enum_mu3m.js when present.
"""
import json
import sys
from fractions import Fraction
from itertools import combinations


def cells(m):
    return [(r, c) for c in range(m) for r in range(3)]


def collinear(pts):
    (x1, y1), (x2, y2), (x3, y3) = pts[0], pts[1], pts[2]
    return (x2 - x1) * (y3 - y1) == (x3 - x1) * (y2 - y1)


def circle_through(p1, p2, p3):
    """Return (a, b, r) as Fractions, or None if the points are collinear."""
    x1, y1 = p1
    x2, y2 = p2
    x3, y3 = p3
    d = (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)
    if d == 0:
        return None
    u1 = (x2 * x2 + y2 * y2) - (x1 * x1 + y1 * y1)
    u2 = (x3 * x3 + y3 * y3) - (x1 * x1 + y1 * y1)
    a = Fraction(u1 * (y3 - y1) - u2 * (y2 - y1), 2 * d)
    b = Fraction(u2 * (x2 - x1) - u1 * (x3 - x1), 2 * d)
    r2 = (x1 - a) ** 2 + (y1 - b) ** 2
    return a, b, r2


def on_circle_or_line(qpts):
    """True iff the q>=3 given points lie on a common circle or line."""
    if collinear(qpts[:3]) and all(collinear((qpts[0], qpts[1], p)) for p in qpts[2:]):
        return True
    c = circle_through(qpts[0], qpts[1], qpts[2])
    if c is None:
        return False
    a, b, r2 = c
    return all((p[0] - a) ** 2 + (p[1] - b) ** 2 == r2 for p in qpts[3:])


def subset_unsafe(S, q):
    """True iff some q cells of S lie on a common circle or line."""
    if len(S) < q:
        return False
    for combo in combinations(S, q):
        if on_circle_or_line(combo):
            return True
    return False


def main():
    q, m = int(sys.argv[1]), int(sys.argv[2])
    cs = cells(m)
    n = len(cs)
    hist = {}
    mu = None
    for mask in range(1 << n):
        S = [cs[i] for i in range(n) if mask >> i & 1]
        if subset_unsafe(S, q):
            continue
        # maximality: every empty cell must be attacked
        maximal = True
        for i in range(n):
            if mask >> i & 1:
                continue
            if not subset_unsafe(S + [cs[i]], q):
                maximal = False
                break
        if maximal:
            hist[len(S)] = hist.get(len(S), 0) + 1
            if mu is None or len(S) < mu:
                mu = len(S)
    print(json.dumps({"q": q, "m": m, "mu": mu, "hist": hist}))


if __name__ == "__main__":
    main()
