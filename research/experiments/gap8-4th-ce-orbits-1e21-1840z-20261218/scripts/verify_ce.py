#!/usr/bin/env python3
"""Independent brute-force verification of counterexample / gap-0 classes.

For each target class this script re-derives the coset B, then verifies the
claimed (W, D) by transparent window enumeration:
  W == Wc  <=>  (a) some 5-subset has span <= Wc   (witness found, printed)
                (b) no 5-subset has span <= Wc - 2 (exhaustive window check)
  D == Dc  <=>  (a') some 5-subset has span_rot <= Dc
                (b') no 5-subset has span_rot <= Dc - 2
Span of a point set = max(range_x, range_y). Window check for threshold s:
every 5-subset with span <= s lies in some axis window [x_i, x_i+s] with
y-range <= s; we enumerate all anchors i, all 5-subsets of the window
(only when window has <= 40 points; else abort - would need more care).
No binary search, no shared feasibility routine.
"""
import sys, os, json
from math import isqrt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from famA_extend import factor, coset_B_big, COLUMNS

def subsets_in_window(pts, s, k=5):
    """Yield all k-subsets of pts with axis span <= s (pts sorted by x)."""
    n = len(pts)
    for i in range(n):
        win = []
        j = i
        while j < n and pts[j][0] <= pts[i][0] + s:
            win.append(pts[j])
            j += 1
        if len(win) < k:
            continue
        if len(win) > 40:
            raise RuntimeError("window too large: %d" % len(win))
        win_y = sorted(range(len(win)), key=lambda t: win[t][1])
        # all k-subsets of win whose y-range <= s
        from itertools import combinations
        for c in combinations(win_y, k):
            ys = [win[t][1] for t in c]
            if ys[-1] - ys[0] <= s if ys == sorted(ys) else False:
                pass
        # simpler: combinations over win directly
        for c in combinations(range(len(win)), k):
            ry = max(win[t][1] for t in c) - min(win[t][1] for t in c)
            if ry <= s:
                yield [win[t] for t in c]

def exists_subset(pts, s, k=5):
    for sub in subsets_in_window(pts, s, k):
        return sub
    return None

def verify(m, k, w, Wc, Dc):
    s_col, a = [(s, a) for (kk, s, a) in COLUMNS if kk == k][0]
    e = m // (a * s_col)
    f = factor(m)
    B = coset_B_big(m, f)
    rot = [(x - y, x + y) for (x, y) in B]
    print(f"m={m} k={k} |B|={len(B)}")
    # pointwise sanity: on circle, coset
    for (x, y) in B:
        assert x * x + y * y == m * m
        assert x % 4 == 0
    # Family A rung points present
    c = 2 + 2 * k * w
    H = w - 4 * k
    b = w + 4 * k
    sx = 2 * k * w - 2
    assert (c, H) in B and (c, -H) in B and (sx, b) in B and (sx, -b) in B
    # (a) witness for W
    Bs = sorted(B)
    subW = exists_subset(Bs, Wc)
    assert subW is not None, "no witness for W"
    sp = max(max(p[0] for p in subW) - min(p[0] for p in subW),
             max(p[1] for p in subW) - min(p[1] for p in subW))
    # (b) no smaller
    assert exists_subset(Bs, Wc - 2) is None, "W smaller than claimed"
    # (a') witness for D
    rs = sorted(rot)
    subD = exists_subset(rs, Dc)
    assert subD is not None, "no witness for D"
    spD = max(max(p[0] for p in subD) - min(p[0] for p in subD),
              max(p[1] for p in subD) - min(p[1] for p in subD))
    # (b') no smaller
    assert exists_subset(rs, Dc - 2) is None, "D smaller than claimed"
    print(f"  VERIFIED W={Wc} D={Dc} gap={Dc-Wc}")
    print(f"  W-witness span={sp}: {subW}")
    print(f"  D-witness span_rot={spD}: {subD}")
    return subW, subD

if __name__ == "__main__":
    targets = [
        # (m, k, w, W, D) -- the four counterexamples
        (7125677, 35, 101785, 203570, 203574),
        (114432865, 19, 3010349, 6020698, 6020702),
        (14074311985, 19, 370248451, 740496902, 740496906),
        (26185229299460965, 19, 688846502588399, 1377693005176798, 1377693005176802),
        # the gap-0 w0 class (k=1 column, m = 5*F(79))
        (72361670123381105, 1, 32361122672259149, 10324212807412336, 10324212807412336),
    ]
    for (m, k, w, W, D) in targets:
        subW, subD = verify(m, k, w, W, D)
        # Family V structure check on the W witness: same x for y-extremes?
        ymax = max(subW, key=lambda p: p[1])
        ymin = min(subW, key=lambda p: p[1])
        print(f"  y-extremes: {ymax} {ymin} same_x={ymax[0]==ymin[0]}")
        print()
