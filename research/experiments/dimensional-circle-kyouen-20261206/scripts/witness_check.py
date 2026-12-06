#!/usr/bin/env python3
# witness_check.py — catalog-free safety check of circle-4 witnesses.
#
# Independent of the JS toolchain (no catalog input): decodes the point ids
# of a witness JSON ({box:[a,b,c], witness:[ids]}) and checks EVERY 4-subset
# with exact Fraction geometry:
#   forbidden  <=>  4 collinear  OR  4 concyclic
# Collinear: rank(p2-p1, p3-p1, p4-p1) <= 1.
# Concyclic (3D): the 4 points are coplanar (rank 2) and the circumcenter
# system 2c.u_i = s_i (u_i = p_i - p_1, s_i = |p_i|^2 - |p_1|^2) is solvable,
# i.e. every 3x3 minor of the 3x4 matrix [u_2 u_3 u_4 | s] vanishes.
# rank 3 => non-coplanar => safe. This is the same test family as V4/V5/V8
# in verify_independent.py (explicit, Fraction-exact, no catalog).
#
# Usage: python3 witness_check.py <witness.json> [<witness.json> ...]
# Output: one JSON line per file: {file, box, size, quads_checked, safe}

import json
import sys
from fractions import Fraction
from itertools import combinations


def det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def cross_zero(a, b):
    c = [a[1] * b[2] - a[2] * b[1],
         a[2] * b[0] - a[0] * b[2],
         a[0] * b[1] - a[1] * b[0]]
    return all(v == 0 for v in c)


def quad_forbidden(p):
    p1, p2, p3, p4 = p
    u = [[Fraction(b - a) for a, b in zip(p1, q)] for q in (p2, p3, p4)]
    s = [Fraction(sum(x * x for x in q) - sum(x * x for x in p1))
         for q in (p2, p3, p4)]
    # rank of u <= 1  =>  collinear
    nz = [x for x in u if any(v != 0 for v in x)]
    if not nz:
        return True  # all equal (cannot happen with distinct ids)
    if all(cross_zero(nz[0], x) for x in u):
        return True  # collinear
    # rank 3 => safe. rank 2 => concyclic iff all 3x3 minors of [u|s] vanish
    cols = [ [u[0][k], u[1][k], u[2][k]] for k in range(3) ] + [s]
    for drop in range(4):
        m = [[cols[c][r] for c in range(4) if c != drop] for r in range(3)]
        if det3(m) != 0:
            return False  # rank 3 (safe) or inconsistent system (not concyclic)
    return True  # coplanar + consistent => concyclic


def main():
    results = []
    for path in sys.argv[1:]:
        with open(path) as f:
            d = json.load(f)
        a, b, c = d["box"]
        pts = {}
        for i in d["witness"]:
            pts[i] = (i % a, (i // a) % b, (i // (a * b)) % c)
        w = d["witness"]
        bad = 0
        n = 0
        for quad in combinations(w, 4):
            n += 1
            if quad_forbidden([pts[q] for q in quad]):
                bad += 1
        results.append({
            "file": path,
            "box": d["box"],
            "size": len(w),
            "distinct": len(set(w)),
            "quads_checked": n,
            "forbidden_quads": bad,
            "safe": bad == 0 and len(set(w)) == len(w),
        })
    print(json.dumps(results, indent=1))


if __name__ == "__main__":
    main()
