#!/usr/bin/env python3
"""Exact Grundy spectrum of Kyouen on the GQ(2,2) doily, parameter s=2.

Board: points are the 2-element subsets of {1,...,6}; lines are the
partitions of {1,...,6} into three 2-element subsets (perfect matchings
of K6).  A set S is safe iff no line is fully contained in S.  A move
adds one point while staying safe; normal play; no legal move loses.

Everything is computed by exact integer enumeration over the 2^15
subsets.  Safe-set counts are cross-checked by inclusion-exclusion over
the 15 lines, and Grundy values are cross-checked by a second,
recursive memoized implementation.
"""

import json
import os
import sys
import time
from itertools import combinations
from functools import lru_cache

HERE = os.path.dirname(os.path.abspath(__file__))
NPTS = 15


def perfect_matchings(rem):
    """All perfect matchings of a sorted tuple of players."""
    if not rem:
        yield ()
        return
    a = rem[0]
    for j in range(1, len(rem)):
        rest = rem[1:j] + rem[j + 1:]
        for tail in perfect_matchings(rest):
            yield ((a, rem[j]),) + tail


def build_board():
    points = list(combinations(range(1, 7), 2))          # 15 points
    pid = {p: i for i, p in enumerate(points)}
    lines = []
    seen = set()
    for matching in perfect_matchings(tuple(range(1, 7))):
        key = tuple(sorted(tuple(sorted(e)) for e in matching))
        if key not in seen:
            seen.add(key)
            lines.append(key)
    labels = ["".join(str(x) for x in p) for p in points]
    return points, pid, lines, labels


def verify_board(points, pid, lines, labels):
    n = len(points)
    assert n == 15
    assert len(lines) == 15
    assert len({tuple(sorted(L)) for L in lines}) == 15

    line_masks = []
    for L in lines:
        assert len(L) == 3 and len(set(L)) == 3
        mask = 0
        for p in L:
            mask |= 1 << pid[p]
        assert mask.bit_count() == 3
        line_masks.append(mask)
    assert len(set(line_masks)) == 15

    degree = [0] * n
    for L in lines:
        for p in L:
            degree[pid[p]] += 1
    assert degree == [3] * n, degree

    pair_common = {}
    for L in lines:
        for a, b in combinations(L, 2):
            key = tuple(sorted((pid[a], pid[b])))
            pair_common[key] = pair_common.get(key, 0) + 1
    assert max(pair_common.values()) == 1

    # Extra GQ(2,2) axiom: a point off a line sees exactly one point of it.
    gq_ok = True
    labelset = [set(L) for L in lines]
    for i, L in enumerate(lines):
        Lset = labelset[i]
        for p in points:
            if p in Lset:
                continue
            cnt = 0
            for M in lines:
                if p in M and (set(M) & Lset):
                    cnt += 1
            if cnt != 1:
                gq_ok = False
    assert gq_ok

    check = {
        "each_line_has_3_points": True,
        "each_point_on_3_lines": True,
        "any_two_points_on_at_most_one_line": True,
        "line_masks_distinct": True,
        "gq_axiom_unique_closest_point": True,
    }
    return line_masks, check


def compute_safe(line_masks):
    size = 1 << NPTS
    safe = bytearray(size)
    for m in range(size):
        ok = True
        for L in line_masks:
            if (m & L) == L:
                ok = False
                break
        if ok:
            safe[m] = 1
    return safe


def inclusion_exclusion_counts(line_masks, n):
    """Independent count of safe sets by size.

    Sum over sets A of lines of (-1)^|A| * #(S : union(A) subset S, |S|=k).
    """
    from math import comb
    counts = [0] * (n + 1)
    nlines = len(line_masks)
    for sub in range(1 << nlines):
        union = 0
        parity = 0
        x = sub
        while x:
            lb = x & -x
            union |= line_masks[lb.bit_length() - 1]
            parity ^= 1
            x -= lb
        u = union.bit_count()
        sign = -1 if parity else 1
        for k in range(u, n + 1):
            counts[k] += sign * comb(n - u, k - u)
    return counts


def compute_grundy_and_extensions(safe):
    """Grundy values and E(S) size-bitmasks, descending numeric order.

    Any successor m|b is numerically larger than m, so one descending
    pass suffices for both DP arrays.
    """
    size = 1 << NPTS
    bits = [1 << i for i in range(NPTS)]
    g = [-1] * size
    ext = [0] * size
    pc = [0] * size
    for m in range(1, size):
        pc[m] = pc[m >> 1] + (m & 1)

    for m in range(size - 1, -1, -1):
        if not safe[m]:
            continue
        succ_g = set()
        e = 0
        has_succ = False
        for b in bits:
            if m & b:
                continue
            s = m | b
            if safe[s]:
                has_succ = True
                succ_g.add(g[s])
                e |= ext[s]
        if not has_succ:
            e = 1 << pc[m]
        mex = 0
        while mex in succ_g:
            mex += 1
        g[m] = mex
        ext[m] = e
    return g, ext, pc


def recursive_crosscheck(safe, g, size):
    bits = [1 << i for i in range(NPTS)]

    @lru_cache(maxsize=None)
    def rg(m):
        vals = sorted({rg(m | b) for b in bits if not (m & b) and safe[m | b]})
        mex = 0
        for v in vals:
            if v == mex:
                mex += 1
            else:
                break
        return mex

    for m in range(size):
        if safe[m]:
            assert rg(m) == g[m], (m, rg(m), g[m])


def parity_kind(e):
    sizes = [i for i in range(NPTS + 1) if (e >> i) & 1]
    assert sizes
    ev = all(x % 2 == 0 for x in sizes)
    od = all(x % 2 == 1 for x in sizes)
    if ev:
        return "even_only"
    if od:
        return "odd_only"
    return "mixed"


def fmt_row(row):
    return "| " + " | ".join(str(x) for x in row) + " |"


def main():
    t0 = time.time()
    points, pid, lines, labels = build_board()
    line_masks, checks = verify_board(points, pid, lines, labels)

    safe = compute_safe(line_masks)
    n_safe = sum(safe)
    assert n_safe == sum(1 for m in range(1 << NPTS) if safe[m])

    n_by_size = [0] * (NPTS + 1)
    for m in range(1 << NPTS):
        if safe[m]:
            n_by_size[m.bit_count()] += 1

    ie_counts = inclusion_exclusion_counts(line_masks, NPTS)
    assert ie_counts == n_by_size, (ie_counts, n_by_size)

    g, ext, pc = compute_grundy_and_extensions(safe)
    recursive_crosscheck(safe, g, 1 << NPTS)

    m_by_size_grundy = [dict() for _ in range(NPTS + 1)]
    maximal_by_size = [0] * (NPTS + 1)
    maximal_masks = []
    parity = [{"even_only": 0, "odd_only": 0, "mixed": 0}
              for _ in range(NPTS + 1)]
    grundy_values = set()

    for m in range(1 << NPTS):
        if not safe[m]:
            continue
        k = pc[m]
        gv = g[m]
        grundy_values.add(gv)
        m_by_size_grundy[k][gv] = m_by_size_grundy[k].get(gv, 0) + 1
        maximal = True
        for b in [1 << i for i in range(NPTS)]:
            if not (m & b) and safe[m | b]:
                maximal = False
                break
        if maximal:
            maximal_by_size[k] += 1
            maximal_masks.append(m)
        parity[k][parity_kind(ext[m])] += 1

    for k in range(NPTS + 1):
        assert sum(m_by_size_grundy[k].values()) == n_by_size[k]
        assert sum(parity[k].values()) == n_by_size[k]

    # Independent E check: every maximal safe T contributes its size to all
    # of its subsets.  Subsets of a safe set are safe, so this covers exactly
    # the safe sets below maximal ones.
    ext_direct = [0] * (1 << NPTS)
    for T in maximal_masks:
        bit = 1 << pc[T]
        sub = T
        while True:
            ext_direct[sub] |= bit
            if sub == 0:
                break
            sub = (sub - 1) & T
    for m in range(1 << NPTS):
        if safe[m]:
            assert ext[m] == ext_direct[m], (m, ext[m], ext_direct[m])

    max_g = max(grundy_values)

    board = {
        "points": labels,
        "lines": [[labels[pid[p]] for p in L] for L in lines],
        "num_points": 15,
        "num_lines": 15,
        "line_size": 3,
        "point_degree": 3,
        "max_lines_through_point_pair": 1,
        "checks": checks,
    }

    result = {
        "board": board,
        "n_safe": n_safe,
        "N_by_size": {str(k): n_by_size[k] for k in range(NPTS + 1)},
        "M_by_size_grundy": {
            str(k): {str(gv): m_by_size_grundy[k][gv]
                     for gv in sorted(m_by_size_grundy[k])}
            for k in range(NPTS + 1)
        },
        "maximal_by_size": {str(k): maximal_by_size[k]
                            for k in range(NPTS + 1)},
        "grundy_values": sorted(grundy_values),
        "max_grundy": max_g,
        "parity_class_by_size": {
            str(k): dict(parity[k]) for k in range(NPTS + 1)
        },
    }

    with open(os.path.join(HERE, "result.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
        f.write("\n")

    # ---------------- SUMMARY.md ----------------
    all_g = list(range(max_g + 1))
    lines_md = []
    lines_md.append("# GQ(2,2) Kyouen, s=2: exact Grundy spectrum")
    lines_md.append("")
    lines_md.append("Independent computation over all 2^15 subsets; "
                    "board verified, safe counts cross-checked by "
                    "inclusion-exclusion, Grundy values cross-checked by a "
                    "second recursive memoized implementation.")
    lines_md.append("")
    lines_md.append("## Method (5 lines)")
    lines_md.append("")
    lines_md.append("1. Enumerate the 15 points (2-subsets of {1..6}) and 15 lines (perfect matchings of K6); verify 3 points/line, 3 lines/point, at most one line per point pair.")
    lines_md.append("2. Mark all 2^15 subsets safe iff no line mask is contained in the subset.")
    lines_md.append("3. Process safe masks in descending numeric order (every move goes to a larger mask) and set Grundy g(S) = mex of g(S + point) over safe extensions.")
    lines_md.append("4. In the same pass compute E(S), the set of sizes of maximal safe extensions, as E(S) = {|S|} if S is maximal, else the union of E(S + point).")
    lines_md.append("5. Aggregate N[k], M[k][g], maximal-set sizes, and the all-even / all-odd / mixed parity classes of E(S); write result.json and this file.")
    lines_md.append("")
    lines_md.append("## Board")
    lines_md.append("")
    lines_md.append("- 15 points = 2-element subsets of {1,2,3,4,5,6}.")
    lines_md.append("- 15 lines = partitions of {1,2,3,4,5,6} into three pairs; each line has 3 points.")
    lines_md.append("- Each point lies on 3 lines; any two points lie on at most one common line; the GQ(2,2) closest-point axiom also holds.")
    lines_md.append("")
    lines_md.append("## Safe sets by size")
    lines_md.append("")
    lines_md.append("| k | N[k] |")
    lines_md.append("|---:|---:|")
    for k in range(NPTS + 1):
        lines_md.append(fmt_row([k, n_by_size[k]]))
    lines_md.append("")
    lines_md.append(f"Total safe sets: **{n_safe}** (of 32768 subsets).")
    lines_md.append("")
    lines_md.append("## M[k][g]: safe sets of size k with Grundy value g")
    lines_md.append("")
    lines_md.append("| k \\ g | " + " | ".join(str(x) for x in all_g) + " |")
    lines_md.append("|---:|" + "|".join("---:" for _ in all_g) + "|")
    for k in range(NPTS + 1):
        row = [k] + [m_by_size_grundy[k].get(gv, 0) for gv in all_g]
        lines_md.append(fmt_row(row))
    lines_md.append("")
    lines_md.append("## Maximal safe sets by size")
    lines_md.append("")
    lines_md.append("| k | maximal safe sets |")
    lines_md.append("|---:|---:|")
    for k in range(NPTS + 1):
        if maximal_by_size[k]:
            lines_md.append(fmt_row([k, maximal_by_size[k]]))
    lines_md.append("")
    lines_md.append("## Parity classes of E(S)")
    lines_md.append("")
    lines_md.append("E(S) = set of sizes of maximal safe sets T with T ⊇ S. "
                    "Classes: all sizes even, all sizes odd, or both.")
    lines_md.append("")
    lines_md.append("| k | even only | odd only | mixed | total |")
    lines_md.append("|---:|---:|---:|---:|---:|")
    for k in range(NPTS + 1):
        p = parity[k]
        tot = p["even_only"] + p["odd_only"] + p["mixed"]
        if tot:
            lines_md.append(fmt_row([k, p["even_only"], p["odd_only"],
                                     p["mixed"], tot]))
    lines_md.append("")
    lines_md.append("## Grundy spectrum")
    lines_md.append("")
    lines_md.append(f"- Distinct Grundy values: {sorted(grundy_values)}")
    lines_md.append(f"- Maximum Grundy value: {max_g}")
    lines_md.append("")

    with open(os.path.join(HERE, "SUMMARY.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines_md))

    dt = time.time() - t0
    print("n_safe =", n_safe)
    print("N_by_size =", n_by_size)
    print("max safe size =", max(k for k in range(NPTS + 1) if n_by_size[k]))
    print("maximal_by_size =", maximal_by_size)
    print("grundy_values =", sorted(grundy_values), "max =", max_g)
    print("M_by_size_grundy =")
    for k in range(NPTS + 1):
        if m_by_size_grundy[k]:
            print(" ", k, dict(sorted(m_by_size_grundy[k].items())))
    print("parity_class_by_size =")
    for k in range(NPTS + 1):
        if n_by_size[k]:
            print(" ", k, parity[k])
    print("elapsed_sec =", round(dt, 3))


if __name__ == "__main__":
    main()
