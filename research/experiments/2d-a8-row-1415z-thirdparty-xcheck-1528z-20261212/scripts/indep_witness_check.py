#!/usr/bin/env python3
# indep_witness_check.py — third independent witness verifier for the 1415z kit.
# Zero shared code with colprof5.js (Ptolemy + rational circumcenter) and
# verify_witness.py (4x4 integer determinant). This implementation uses
# Fraction-based circumcenter via the perpendicular-bisector formula and a
# separate cross-product collinearity check.
# Predicate: 4 distinct points are "forbidden" (on a common circle or line)
# iff (all 4 collinear) or (p1p2p3 non-collinear and p4 lies on their circle).
# Soundness: a circle meets a line in at most 2 points, so 3 collinear points
# can never share a circle with any 4th point; completeness follows from the
# unique circumcircle of a non-collinear triple.
import sys
from fractions import Fraction
from itertools import combinations

def circle3(p1, p2, p3):
    (ax, ay), (bx, by), (cx, cy) = p1, p2, p3
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    if d == 0:
        return None  # collinear triple
    a2 = ax * ax + ay * ay
    b2 = bx * bx + by * by
    c2 = cx * cx + cy * cy
    ux = Fraction(a2 * (by - cy) + b2 * (cy - ay) + c2 * (ay - by), d)
    uy = Fraction(a2 * (cx - bx) + b2 * (ax - cx) + c2 * (bx - ax), d)
    r2 = (ux - ax) ** 2 + (uy - ay) ** 2
    return ux, uy, r2

def cross3(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

def collinear4(p1, p2, p3, p4):
    return cross3(p1, p2, p3) == 0 and cross3(p1, p2, p4) == 0

def forbidden(p1, p2, p3, p4):
    if collinear4(p1, p2, p3, p4):
        return True
    c = circle3(p1, p2, p3)
    if c is None:
        return False
    ux, uy, r2 = c
    return (p4[0] - ux) ** 2 + (p4[1] - uy) ** 2 == r2

def check_witness(name, a, b, idxs, expect_T=None):
    pts = [(i // b, i % b) for i in idxs]
    n = a * b
    ok = True
    msgs = []
    if len(set(idxs)) != len(idxs):
        ok = False; msgs.append("DUPLICATE-INDEX")
    if any(i < 0 or i >= n for i in idxs):
        ok = False; msgs.append("OUT-OF-BOARD")
    if expect_T is not None and len(idxs) != expect_T:
        ok = False; msgs.append(f"COUNT {len(idxs)} != {expect_T}")
    quads = list(combinations(range(len(pts)), 4))
    bad = 0
    for (i, j, k, l) in quads:
        if forbidden(pts[i], pts[j], pts[k], pts[l]):
            bad += 1
    if bad:
        ok = False; msgs.append(f"FORBIDDEN-QUADS {bad}")
    # column profile (informational)
    prof = {}
    for (x, y) in pts:
        prof[x] = prof.get(x, 0) + 1
    verdict = "WITNESS-OK" if ok else "WITNESS-BAD"
    print(f"{name}: {verdict} points={len(idxs)} quads_checked={len(quads)} "
          f"forbidden={bad} profile={sorted(prof.values(), reverse=True)} {' '.join(msgs)}")
    return ok

def main():
    all_ok = True
    # (7,7)@14 calibration witness (published, kit cal_77_14.json)
    all_ok &= check_witness("cal_(7,7)@14", 7, 7,
        [0, 1, 5, 8, 9, 19, 20, 24, 26, 28, 38, 39, 41, 42], expect_T=14)
    # (8,8)@15 witness 1: ext88 (K2160 / 2d-strips-sumbound-a6 kit)
    all_ok &= check_witness("ext88_(8,8)@15", 8, 8,
        [0, 1, 5, 9, 10, 21, 22, 23, 27, 29, 32, 43, 44, 48, 60], expect_T=15)
    # (8,8)@15 witness 2: k2_8x8_15 (2d-cap2-diagonal kit)
    all_ok &= check_witness("k2_8x8_15_(8,8)@15", 8, 8,
        [0, 1, 9, 13, 17, 23, 29, 38, 39, 40, 42, 52, 55, 56, 59], expect_T=15)
    # (8,9)@17 witness (kit cp5_8x9_17.json)
    all_ok &= check_witness("cp5_(8,9)@17", 8, 9,
        [0, 2, 3, 15, 17, 20, 26, 33, 37, 43, 45, 46, 58, 61, 62, 64, 68], expect_T=17)
    # predicate sanity: unit square (concyclic), 2x3 rectangle corners (concyclic)
    sq = [(0, 0), (0, 1), (1, 0), (1, 1)]
    assert forbidden(*sq), "unit square must be forbidden"
    rect = [(0, 0), (0, 1), (2, 0), (2, 1)]
    assert forbidden(*rect), "2x3 rectangle must be forbidden"
    # vertical line
    assert forbidden((0, 0), (0, 1), (0, 2), (0, 3)), "vertical line must be forbidden"
    # generic 4 points (not concyclic/collinear)
    gen = [(0, 0), (0, 1), (1, 0), (2, 3)]
    assert not forbidden(*gen), "generic 4 points must NOT be forbidden"
    # non-rectangular parallelogram (not concyclic)
    par = [(0, 0), (1, 0), (2, 1), (1, 1)]
    assert not forbidden(*par), "non-rect parallelogram must NOT be forbidden"
    print("PREDICATE-SANITY: 5/5 OK (unit-square/2x3-rect/vertical-line detected; generic/parallelogram not)")
    print("INDEP-WITNESS-RESULT:", "ALL-OK" if all_ok else "BAD-FOUND")
    return 0 if all_ok else 1

if __name__ == "__main__":
    sys.exit(main())
