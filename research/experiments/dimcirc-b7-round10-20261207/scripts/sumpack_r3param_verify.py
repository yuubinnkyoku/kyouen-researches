#!/usr/bin/env python3
"""Independent Python re-verification of the parametric regime-3 base theorem.

Re-derived from the lemma statement (no shared code with the JS engine):
  P2(1) = [[0,1,3],[2,3,4]]                       pair sums [1,7] \\ {2}
  P5(b) = shift3(P2(b-1)) + [0,1,2],[1,3,5]        (b even >= 2)  missing 5
  P2(b) = shift3(P5(b-1)) + [0,1,3],[0,5,6]        (b odd >= 3)   missing 2
Claims checked per b:
  - 2b rows, each a triple, total 6b points, points in [0, 3b+1]
  - all 6b pair sums distinct, inside [1, 6b+1]
  - occupied sums = [1, 6b+1] minus exactly {2 if b odd else 5}
Also re-verifies the L2 embedding corollary on spot cells (base used verbatim
for m >= 3b+2: sums <= 6b+1 <= 2m-3 and points <= 3b+1 <= m-1) by direct check.
"""
import sys

B_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 500


def pair_sums(row):
    return [row[i] + row[j] for i in range(len(row)) for j in range(i + 1, len(row))]


def check_base(b, rows):
    m = 3 * b + 2
    top = 2 * m - 3  # 6b+1
    errs = []
    if len(rows) != 2 * b:
        errs.append(f"rows {len(rows)} != {2*b}")
    pts = 0
    sums = []
    for r in rows:
        if len(r) != 3:
            errs.append(f"row size {len(r)}")
        pts += len(r)
        for z in r:
            if not (0 <= z <= m - 1):
                errs.append(f"point {z} out of range")
        sums.extend(pair_sums(r))
    if pts != 6 * b:
        errs.append(f"points {pts} != {6*b}")
    if len(sums) != 6 * b:
        errs.append(f"sums {len(sums)} != {6*b}")
    if len(set(sums)) != len(sums):
        errs.append("duplicate sums")
    for v in sums:
        if not (1 <= v <= top):
            errs.append(f"sum {v} out of [1,{top}]")
    missing = sorted(set(range(1, top + 1)) - set(sums))
    expect = [2] if b % 2 == 1 else [5]
    if missing != expect:
        errs.append(f"missing {missing} != {expect}")
    return errs


def build(b):
    rows = [[0, 1, 3], [2, 3, 4]]  # P2(1)
    for bi in range(2, b + 1):
        shifted = [[z + 3 for z in r] for r in rows]
        if bi % 2 == 0:
            rows = shifted + [[0, 1, 2], [1, 3, 5]]
        else:
            rows = shifted + [[0, 1, 3], [0, 5, 6]]
    return rows


def check_l2_cell(b, m):
    """L2 embedding: base(b) used verbatim for (b, m), m >= 3b+2."""
    rows = build(b)
    n = 6 * b
    top = 2 * m - 3
    errs = []
    if len(rows) > 2 * b:
        errs.append("too many rows")
    pts = sum(len(r) for r in rows)
    if pts != n:
        errs.append(f"points {pts} != {n}")
    sums = []
    for r in rows:
        for z in r:
            if not (0 <= z <= m - 1):
                errs.append(f"point {z} out of range")
        sums.extend(pair_sums(r))
    if len(set(sums)) != len(sums):
        errs.append("duplicate sums")
    for v in sums:
        if not (1 <= v <= top):
            errs.append(f"sum {v} out of [1,{top}]")
    return errs


bad = 0
rows = [[0, 1, 3], [2, 3, 4]]  # P2(1)
for b in range(1, B_MAX + 1):
    if b >= 2:
        shifted = [[z + 3 for z in r] for r in rows]
        rows = (shifted + [[0, 1, 2], [1, 3, 5]]) if b % 2 == 0 else (shifted + [[0, 1, 3], [0, 5, 6]])
    errs = check_base(b, rows)
    if errs:
        bad += 1
        print(f"b={b} FAIL: {'; '.join(errs)}")
        if bad > 3:
            sys.exit(1)
print(f"bases: ALL PASS b=1..{B_MAX}" if bad == 0 else f"bases: {bad} FAILURES")

# L2 spot cells (huge m)
spots = [(1, 10**6), (2, 10**6), (7, 10**6), (60, 10**6), (100, 10**6), (10, 3 * 10**6)]
bad2 = 0
for (b, m) in spots:
    errs = check_l2_cell(b, m)
    if errs:
        bad2 += 1
        print(f"L2 cell ({b},{m}) FAIL: {'; '.join(errs)}")
print("L2 spots: ALL PASS" if bad2 == 0 else f"L2 spots: {bad2} FAILURES")
sys.exit(0 if bad == 0 and bad2 == 0 else 1)
