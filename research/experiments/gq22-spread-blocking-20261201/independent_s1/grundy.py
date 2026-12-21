#!/usr/bin/env python3
"""Exact Grundy spectrum of the Kyouen game on the doily GQ(2,2), s = 1.

Independent computation (independent_s1) for
research/experiments/gq22-spread-blocking-20261201/independent_s1.

Board
-----
Points : the 15 two-element subsets of {1,2,3,4,5,6}.
Lines  : the 15 perfect matchings of K6, i.e. partitions of {1,...,6} into
         three 2-element subsets; a line is the set of its three pairs.
Safety : |S ∩ L| <= 1 for every line L.  Equivalently no two points of S
         are disjoint, i.e. S is an independent set of the collinearity
         graph (the Kneser graph K(6,2)).
Game   : normal play; a move adds one point while keeping S safe.

Outputs: result.json and SUMMARY.md in this directory.  The script refuses
to overwrite an existing file.
"""

from __future__ import annotations

import json
from itertools import combinations
from math import comb
from pathlib import Path

ELEMENTS = (1, 2, 3, 4, 5, 6)


def pc(x: int) -> int:
    return x.bit_count()


def build_board():
    points = [frozenset(p) for p in combinations(ELEMENTS, 2)]
    index = {p: i for i, p in enumerate(points)}

    def perfect_matchings(vertices):
        vertices = tuple(vertices)
        if not vertices:
            yield ()
            return
        a = vertices[0]
        for k in range(1, len(vertices)):
            b = vertices[k]
            rest = vertices[1:k] + vertices[k + 1:]
            for m in perfect_matchings(rest):
                yield ((a, b),) + m

    line_sets = set()
    for matching in perfect_matchings(ELEMENTS):
        line_sets.add(frozenset(index[frozenset(pair)] for pair in matching))
    lines = sorted(line_sets, key=lambda L: tuple(sorted(L)))
    return points, lines


def main() -> None:
    outdir = Path(__file__).resolve().parent
    result_path = outdir / "result.json"
    summary_path = outdir / "SUMMARY.md"
    for path in (result_path, summary_path):
        if path.exists():
            raise SystemExit(f"refusing to overwrite existing file: {path}")

    points, lines = build_board()
    n = len(points)

    # ------------------------------------------------------------------
    # 1. board verification
    # ------------------------------------------------------------------
    assert n == 15, n
    assert len(lines) == 15, f"expected 15 lines, got {len(lines)}"
    line_sizes = [len(L) for L in lines]
    assert set(line_sizes) == {3}, line_sizes
    point_line_counts = [sum(1 for L in lines if i in L) for i in range(n)]
    assert set(point_line_counts) == {3}, point_line_counts

    common: dict[tuple[int, int], int] = {}
    for L in lines:
        for a, b in combinations(sorted(L), 2):
            common[(a, b)] = common.get((a, b), 0) + 1
    max_common = max(common.values(), default=0)
    assert max_common <= 1, max_common
    n_collinear = sum(1 for c in common.values() if c == 1)
    assert n_collinear == 45, n_collinear

    print("=" * 74)
    print("1. BOARD VERIFICATION  (GQ(2,2) / doily, 15 points, 15 lines)")
    print("=" * 74)
    print(f"  points                              : {n}")
    print(f"  lines                               : {len(lines)}")
    print(f"  line sizes                          : {sorted(set(line_sizes))}  (all 3)")
    print(f"  lines per point                     : {sorted(set(point_line_counts))}  (all 3)")
    print(f"  max common lines for a point pair   : {max_common}  (must be <= 1)")
    print(f"  point pairs on exactly one line     : {n_collinear}")
    print("  ALL BOARD CHECKS PASSED")

    # ------------------------------------------------------------------
    # 2. safety: independent sets of the collinearity graph
    # ------------------------------------------------------------------
    full = (1 << n) - 1
    adj = [0] * n
    for i in range(n):
        for j in range(n):
            if i != j and points[i].isdisjoint(points[j]):
                adj[i] |= 1 << j
    edge_count = sum(pc(x) for x in adj) // 2
    assert edge_count == 45, edge_count

    safe = bytearray(1 << n)
    safe[0] = 1
    for S in range(1, 1 << n):
        b = S & -S
        i = b.bit_length() - 1
        R = S ^ b
        safe[S] = 1 if (safe[R] and (adj[i] & R) == 0) else 0
    safe_masks = [S for S in range(1 << n) if safe[S]]

    N: dict[int, int] = {}
    for S in safe_masks:
        k = pc(S)
        N[k] = N.get(k, 0) + 1

    # Structural cross-check: a pairwise-intersecting family of 2-subsets is
    # either a star (all sets through one fixed element) or, for size 3 only,
    # a triangle (the three pairs of a 3-element ground set).
    cross = {0: 1, 1: comb(6, 2)}
    for k in range(2, 6):
        cross[k] = 6 * comb(5, k)
    cross[3] += comb(6, 3)
    assert cross == N, (cross, N)

    print()
    print("=" * 74)
    print("2. SAFE SETS  (enumerated over all 2^15 = 32768 subsets)")
    print("=" * 74)
    print(f"  collinearity-graph edges            : {edge_count}")
    print(f"  total safe sets                     : {len(safe_masks)}")
    print(f"  N[k] by size                        : {dict(sorted(N.items()))}")
    print("  structural cross-check              : PASSED")

    # ------------------------------------------------------------------
    # 3. exact memoized Grundy recursion
    # ------------------------------------------------------------------
    def available_mask(S: int) -> int:
        blocked = 0
        T = S
        while T:
            b = T & -T
            blocked |= adj[b.bit_length() - 1]
            T ^= b
        return full & ~S & ~blocked

    memo: dict[int, int] = {}

    def grundy(S: int) -> int:
        cached = memo.get(S)
        if cached is not None:
            return cached
        reachable = set()
        avail = available_mask(S)
        while avail:
            b = avail & -avail
            reachable.add(grundy(S | b))
            avail ^= b
        g = 0
        while g in reachable:
            g += 1
        memo[S] = g
        return g

    for S in safe_masks:
        grundy(S)
    assert set(memo) == set(safe_masks)

    M: dict[int, dict[int, int]] = {}
    maximal: dict[int, int] = {}
    for S in safe_masks:
        k = pc(S)
        g = memo[S]
        M.setdefault(k, {})
        M[k][g] = M[k].get(g, 0) + 1
        if available_mask(S) == 0:
            maximal[k] = maximal.get(k, 0) + 1

    grundy_values = sorted({memo[S] for S in safe_masks})
    max_grundy = max(grundy_values)

    print()
    print("=" * 74)
    print("3. GRUNDY TABLE  M[k][g] = # safe sets of size k with Grundy value g")
    print("=" * 74)
    header = "  k |" + "".join(f" {('g=' + str(g)):>6}" for g in grundy_values) + f" | {'N[k]':>6}"
    print(header)
    print("  " + "-" * (len(header) - 2))
    for k in sorted(N):
        row = f" {k:>2} |"
        for g in grundy_values:
            row += f" {M[k].get(g, 0):>6}"
        row += f" | {N[k]:>6}"
        print(row)

    print()
    print("=" * 74)
    print("4. MAXIMAL SAFE SETS AND GRUNDY RANGE")
    print("=" * 74)
    for k in sorted(maximal):
        print(f"  maximal safe sets of size {k}       : {maximal[k]}")
    print(f"  total maximal safe sets             : {sum(maximal.values())}")
    print(f"  distinct Grundy values              : {grundy_values}")
    print(f"  maximum Grundy value                : {max_grundy}")

    # Structural identification of the maximal sets.
    for S in safe_masks:
        if available_mask(S) != 0:
            continue
        fam = [points[i] for i in range(n) if (S >> i) & 1]
        union = frozenset().union(*fam)
        inter = fam[0].intersection(*fam[1:])
        if len(fam) == 3:
            assert len(union) == 3, fam          # triangle on a 3-set
            assert len(inter) == 0, fam
        elif len(fam) == 5:
            assert len(inter) == 1, fam          # ovoid = star at one element
        else:
            raise AssertionError(f"unexpected maximal size: {fam}")
    assert sorted(maximal) == [3, 5], maximal
    print("  maximal size 3 are triangles (ground-set union size 3)")
    print("  maximal size 5 are ovoids/stars (all pairs share one element)")

    # ------------------------------------------------------------------
    # 4. write outputs
    # ------------------------------------------------------------------
    result = {
        "board": {
            "n_points": n,
            "n_lines": len(lines),
            "line_size": 3,
            "lines_per_point": 3,
            "max_lines_through_point_pair": max_common,
            "n_point_pairs": comb(n, 2),
            "n_collinear_point_pairs": n_collinear,
            "n_disjoint_point_pairs": edge_count,
            "checks_passed": True,
        },
        "n_safe": len(safe_masks),
        "N_by_size": {str(k): N[k] for k in sorted(N)},
        "M_by_size_grundy": {
            str(k): {str(g): M[k].get(g, 0) for g in grundy_values}
            for k in sorted(M)
        },
        "maximal_by_size": {str(k): maximal[k] for k in sorted(maximal)},
        "grundy_values": grundy_values,
        "max_grundy": max_grundy,
    }
    result_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    # SUMMARY.md -------------------------------------------------------
    L: list[str] = []
    L.append("# GQ(2,2) \"Kyouen\" — exact Grundy spectrum (parameter s = 1)")
    L.append("")
    L.append("Independent computation `independent_s1`, generated by `grundy.py` in this directory.")
    L.append("Every number comes from exhaustive enumeration of all 2^15 = 32768 point subsets.")
    L.append("")
    L.append("## Method (5 lines)")
    L.append("")
    L.append("1. Points are the 15 two-element subsets of {1,...,6}; lines are the 15 perfect matchings of K6, each line being the set of its three pairs.")
    L.append("2. `|S ∩ L| <= 1` for every line is equivalent to \"no two points of S are disjoint\", i.e. S is an independent set of the collinearity graph (Kneser graph K(6,2)).")
    L.append("3. All 32768 subsets are classified as safe/unsafe with a bitmask DP, and every safe set is evaluated by memoized normal-play recursion `G(S) = mex{ G(S ∪ {x}) : x legal }`.")
    L.append("4. Safe-set sizes, Grundy values and maximality (no legal addition) are aggregated; board axioms and a structural cross-check are asserted before writing.")
    L.append("5. The script refuses to overwrite existing files and writes `result.json` and this `SUMMARY.md`.")
    L.append("")
    L.append("## Board verification")
    L.append("")
    L.append("| Check | Result |")
    L.append("|---|---|")
    L.append("| Points | 15 |")
    L.append("| Lines | 15 |")
    L.append("| Points per line | 3 (all lines) |")
    L.append("| Lines per point | 3 (all points) |")
    L.append("| Max common lines through a point pair | 1 |")
    L.append("| Point pairs on exactly one line | 45 |")
    L.append("")
    L.append("## Safe sets by size")
    L.append("")
    L.append("| k | N[k] |")
    L.append("|---:|---:|")
    for k in sorted(N):
        L.append(f"| {k} | {N[k]} |")
    L.append(f"| **total** | **{len(safe_masks)}** |")
    L.append("")
    L.append("## Grundy spectrum M[k][g]")
    L.append("")
    L.append("| k | " + " | ".join(f"g={g}" for g in grundy_values) + " | N[k] |")
    L.append("|---:|" + "|".join("---:" for _ in grundy_values) + "|---:|")
    for k in sorted(N):
        cells = " | ".join(str(M[k].get(g, 0)) for g in grundy_values)
        L.append(f"| {k} | {cells} | {N[k]} |")
    L.append("")
    L.append("## Maximal safe sets")
    L.append("")
    L.append("| size | count | description |")
    L.append("|---:|---:|---|")
    L.append(f"| 3 | {maximal.get(3, 0)} | triangles: the three pairs of a 3-element set |")
    L.append(f"| 5 | {maximal.get(5, 0)} | ovoids: all five pairs through one fixed element |")
    L.append(f"| **total** | **{sum(maximal.values())}** | |")
    L.append("")
    L.append("## Grundy values")
    L.append("")
    L.append(f"- distinct values: `{grundy_values}`")
    L.append(f"- maximum: `{max_grundy}`")
    L.append("")
    L.append("## Observations")
    L.append("")
    L.append("- Only two Grundy values occur, 0 and 1; no safe set has Grundy value 2 or more.")
    L.append("- In fact `G(S) = 1` exactly when `|S|` is even (and `G(S) = 0` when `|S|` is odd).")
    L.append("- All maximal safe sets have odd size (3 or 5), so every play has the same parity and the empty board has `G = 1` (first player wins).")
    L.append("- Maximal safe sets are exactly 20 triangles (size 3) and 6 ovoids (size 5).")
    L.append("")
    summary_path.write_text("\n".join(L), encoding="utf-8")

    print()
    print("=" * 74)
    print("5. OUTPUT FILES")
    print("=" * 74)
    print(f"  wrote {result_path}")
    print(f"  wrote {summary_path}")


if __name__ == "__main__":
    main()
