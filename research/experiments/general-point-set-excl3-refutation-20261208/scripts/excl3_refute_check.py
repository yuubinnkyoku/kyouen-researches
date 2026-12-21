#!/usr/bin/env python3
"""
excl3_refute_check.py - Conjecture 3 (K1833 yoso-3) refutation checker.

Claim under test (K1833 conjecture 3):
  For any finite P subset Z^2 with m >= 5:
    (some axis-parallel half-open rectangle excludes exactly 1 point of P)
    ==> (some axis-parallel half-open rectangle excludes exactly 3 points of P)

Window semantics: [a,b) x [c,d) with a<=q.x<b and c<=q.y<d for containment.
Equivalence used: a window's excluded set is
    L u R u B u T = {x<a} u {x>=b} u {y<c} u {y>=d},
which in x-class / y-class coordinates is a union of class-prefix/suffix strips.
Equivalently the kept set is the set of points inside a contiguous block of the
class grid (x-class interval x y-class interval). Hence:

  count k realizable  <=>  some contiguous class-grid block contains exactly k ones.

This module enumerates ALL blocks (i<j, k<l) -> the exact count spectrum.
Fail-closed: any internal inconsistency raises.
"""
import itertools
import sys


def class_grid(points):
    xs = sorted({p[0] for p in points})
    ys = sorted({p[1] for p in points})
    xi = {v: i + 1 for i, v in enumerate(xs)}  # 1..r
    yi = {v: i + 1 for i, v in enumerate(ys)}  # 1..s
    r, s = len(xs), len(ys)
    cells = {(xi[p[0]], yi[p[1]]) for p in points}
    if len(cells) != len(points):
        raise AssertionError("duplicate cell (duplicate point)")
    # 2D prefix sums: pre[i][k] = #ones in rows<=i, cols<=k  (i in 0..r, k in 0..s)
    pre = [[0] * (s + 1) for _ in range(r + 1)]
    for i in range(1, r + 1):
        row = pre[i]
        prev = pre[i - 1]
        for k in range(1, s + 1):
            row[k] = prev[k] + row[k - 1] - prev[k - 1] + (1 if (i, k) in cells else 0)
    return r, s, cells, pre


def block_count(pre, i1, i2, k1, k2):
    """#ones in rows i1..i2, cols k1..k2 (inclusive, 1-based)."""
    return (pre[i2][k2] - pre[i1 - 1][k2] - pre[i2][k1 - 1] + pre[i1 - 1][k1 - 1])


def count_spectrum(points):
    """Exact set of realizable window counts (via complete block enumeration)."""
    r, s, cells, pre = class_grid(points)
    m = len(points)
    spec = set()
    for i1 in range(1, r + 1):
        for i2 in range(i1, r + 1):
            for k1 in range(1, s + 1):
                for k2 in range(k1, s + 1):
                    spec.add(block_count(pre, i1, i2, k1, k2))
    spec.add(0)  # empty block (e.g. empty row-range) is realizable with count 0
    return spec


def is_counterexample(points):
    """True iff P realizes count m-1 but NOT count m-3 (with m>=5)."""
    m = len(points)
    if m < 5:
        raise ValueError("m<5 out of conjecture scope")
    spec = count_spectrum(points)
    has_m1 = (m - 1) in spec
    has_m3 = (m - 3) in spec
    return has_m1 and (not has_m3), spec


def unique_extremes(points):
    xs = sorted({p[0] for p in points})
    ys = sorted({p[1] for p in points})
    out = []
    if sum(1 for p in points if p[0] == xs[0]) == 1:
        out.append("minx")
    if sum(1 for p in points if p[0] == xs[-1]) == 1:
        out.append("maxx")
    if sum(1 for p in points if p[1] == ys[0]) == 1:
        out.append("miny")
    if sum(1 for p in points if p[1] == ys[-1]) == 1:
        out.append("maxy")
    return out


def direct_window_scan(points, lo=-2, hi=None):
    """Independent slow check: scan integer-bound windows directly.
    Returns the set of counts seen. Window [a,b)x[c,d), a<b, c<d."""
    if hi is None:
        hi = max(max(p[0] for p in points), max(p[1] for p in points)) + 2
    m = len(points)
    seen = set()
    for a in range(lo, hi + 1):
        for b in range(a + 1, hi + 1):
            for c in range(lo, hi + 1):
                for d in range(c + 1, hi + 1):
                    cnt = sum(
                        1
                        for p in points
                        if a <= p[0] < b and c <= p[1] < d
                    )
                    seen.add(cnt)
    return seen


WITNESS_9A = [
    (0, 0),  # p  (unique min-x, and in Y_1)
    (1, 0), (1, 9), (1, 4),  # X_2 = {a,b,c}, a in Y_1, b in Y_s
    (2, 9), (3, 9),  # n1, n2 (Y_s fillers, own middle x-classes)
    (4, 0), (4, 9),  # X_{r-1} = {a', b'}
    (5, 0),  # v  (unique max-x, and in Y_1)
]
WITNESS_9B = [
    (0, 0),  # p
    (1, 1), (1, 9), (1, 5),  # X_2 = {x2a in Y_2, x2b in Y_s, x2c}
    (2, 9), (3, 9),  # n1, n2
    (4, 1), (4, 9),  # X_{r-1}
    (5, 0),  # v
]
WITNESS_10 = [
    (0, 0),  # p (corner minx+miny)
    (1, 0),  # q (X_2 singleton, in Y_1)
    (2, 0), (2, 9),  # X_3 = {x3a in Y_1, x3b in Y_s}
    (3, 9), (4, 9),  # n1, n2 (Y_s fillers)
    (5, 0), (5, 9), (5, 4), (5, 5),  # X_r = 4 points
]
WITNESS_17 = [(0, 5)] + [(x, y) for x in range(1, 5) for y in range(1, 5)]


def family(k, l):
    """{(0,l+1)} u ([1..k]x[1..l]) solid grid; k,l>=4 -> counterexample (proved)."""
    pts = [(0, l + 1)] + [(x, y) for x in range(1, k + 1) for y in range(1, l + 1)]
    return pts


def main():
    results = {}
    # --- witnesses ---
    for name, pts in [
        ("W9A", WITNESS_9A),
        ("W9B", WITNESS_9B),
        ("W10", WITNESS_10),
        ("W17", WITNESS_17),
    ] + [("FAM_%dx%d" % (k, l), family(k, l)) for k, l in [(4, 4), (4, 5), (5, 4), (6, 7)]]:
        m = len(pts)
        ce, spec = is_counterexample(pts)
        ue = unique_extremes(pts)
        results[name] = {
            "m": m,
            "is_counterexample": ce,
            "unique_extremes": ue,
            "has_m1": (m - 1) in spec,
            "has_m3": (m - 3) in spec,
            "spectrum": sorted(spec),
        }
        print(name, "m=", m, "CE=", ce, "UE=", ue, "m-1:", (m - 1) in spec, "m-3:", (m - 3) in spec)
        print("   spectrum:", sorted(spec))
    # --- controls: must NOT be counterexamples ---
    cross = [(0, 1), (1, 0), (1, 1), (1, 2), (2, 1)]
    for name, pts in [("CROSS", cross)]:
        ce, spec = is_counterexample(pts)
        results[name] = {"m": len(pts), "is_counterexample": ce, "spectrum": sorted(spec)}
        print(name, "m=", len(pts), "CE=", ce, "spectrum:", sorted(spec))
    # --- direct window scan cross-check on small witnesses ---
    for name, pts in [("W9A", WITNESS_9A), ("W9B", WITNESS_9B), ("CROSS", cross)]:
        scan = direct_window_scan(pts)
        blk = count_spectrum(pts)
        agree = (scan == blk)
        results[name + "_scan_agree"] = agree
        print(name, "direct-scan==block-spectrum:", agree)
        if not agree:
            print("  scan:", sorted(scan))
            print("  block:", sorted(blk))
    import json
    with open("excl3_refute_out.json", "w") as f:
        json.dump(results, f, indent=1, sort_keys=True)
    print("wrote excl3_refute_out.json")


if __name__ == "__main__":
    main()
