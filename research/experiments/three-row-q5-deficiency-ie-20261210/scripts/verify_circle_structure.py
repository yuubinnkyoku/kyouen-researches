#!/usr/bin/env python3
"""Verify: every circle with >=5 grid points on the 3 x m grid is a
translation of a template from an integer solution (U,V,W) of
    2 V^2 = U^2 + W^2 + 8,   U,V,W >= 0,
where the template points are (cx+-U/2, 0), (cx+-V/2, 1), (cx+-W/2, 2)
(zero coordinate = tangency: that row contributes the single point (cx, r)),
and the circle's grid points are exactly the template points landing in
[0, m-1] x {0,1,2} (clipped templates give 5-point circles).
Compare predicted circle SETS against the published catalog for m=4..45.
"""
import json, math, sys
from fractions import Fraction

def templates(m):
    """All (U,V,W) with a circle meeting the grid in >=5 points after some
    translation. Spans bounded by 2(m-1). Enumerate solutions of the
    equation; keep those where some translation yields >=5 in-range points."""
    sols = []
    lim = 2 * (m - 1)
    # 2V^2 = U^2 + W^2 + 8 ; U,W <= lim, V <= lim (spans within grid width)
    for V in range(0, lim + 1):
        t = 2 * V * V - 8
        for W in range(0, lim + 1):
            u2 = t - W * W
            if u2 < 0:
                break
            u = math.isqrt(u2)
            if u * u == u2:
                sols.append((u, V, W))
    return sols

def template_circles(m, sols):
    """Generate all circles (as frozenset of (x,y) grid points with >=5 pts)
    from templates. cx is integer or half-integer; points must be integers:
    U,V,W same parity (automatic from the equation), so cx parity matches."""
    circles = set()
    for (U, V, W) in sols:
        if U == 0 and W == 0:
            continue  # 2V^2=8 impossible anyway
        spans = [U, V, W]
        S = max(spans)
        # cx range: all rows must have their in-range points; we take cx over
        # all values where at least 5 of 6 (or tangent 5) points are in range.
        # cx in steps of 1/2 (both parities; integrality filters points).
        # candidate cx: from -S to m-1+S in halves, keep circles with >=5 pts
        cxv = Fraction(0)
        lo = -S  # generous
        c = Fraction(lo, 2) if (lo % 2 == 1) else Fraction(lo, 2)
        # simpler: iterate cx over half-integers in [S/2 - W, m-1 - S/2 + W] etc.
        # just iterate a generous range of half-integers
        start = Fraction(-max(S, 1), 1) - 1
        end = m + max(S, 1) + 1
        cx = start
        while cx <= end:
            pts = set()
            for r, span in enumerate(spans):
                if span == 0:
                    p = (cx, r)
                    if p[0] == int(p[0]) and 0 <= p[0] <= m - 1:
                        pts.add((int(p[0]), r))
                else:
                    for sgn in (-1, 1):
                        x = cx + Fraction(sgn * span, 2)
                        if x.denominator == 1 and 0 <= x <= m - 1:
                            pts.add((int(x), r))
            if len(pts) >= 5:
                circles.add(frozenset(pts))
            cx += Fraction(1, 2)
    return circles

def catalog_circles(m, cat):
    cs = set()
    for c in cat[str(m)]["circles"]:
        pts = frozenset((x, r) for r in range(3) for x in c[r])
        cs.add(pts)
    return cs

cat = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "catalogs_q5_ext.json"))["three_row_q5"]
allOK = True
out = []
for m in range(4, 46):
    sols = templates(m)
    pred = template_circles(m, sols)
    catc = catalog_circles(m, cat)
    ok = (pred == catc)
    n5 = sum(1 for c in catc if len(c) == 5)
    n6 = sum(1 for c in catc if len(c) == 6)
    p5 = sum(1 for c in pred if len(c) == 5)
    p6 = sum(1 for c in pred if len(c) == 6)
    out.append({"m": m, "catalog_circles": len(catc), "predicted": len(pred),
                "sets_equal": ok, "cat5": n5, "cat6": n6, "pred5": p5, "pred6": p6})
    if not ok:
        allOK = False
        print(f"m={m}: MISMATCH cat={len(catc)} pred={len(pred)} "
              f"onlyCat={len(catc-pred)} onlyPred={len(pred-catc)}")
print("ALL SETS EQUAL m=4..45:", allOK)
json.dump(out, open("circle_structure_verification.json", "w"), indent=1)
