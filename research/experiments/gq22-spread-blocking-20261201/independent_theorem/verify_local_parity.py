#!/usr/bin/env python3
"""Independent stress test of K1298 (parity-graded Grundy theorem), LOCALISED form, on GQ(2,2).

Board (the doily): 15 points = 2-element subsets of {1..6};
15 lines = partitions of {1..6} into three pairs.  Parameter s = 2, so a
position S is safe iff no line is fully contained in S.

For every safe S let E(S) = { |T| : T a maximal safe superset of S }.
The localised form of K1298 says: if E(S) is contained in a single parity
class, then G(S) = (p - |S|) mod 2 for the common parity p, for every M in E(S).

Checks performed
  L1  E(S) parity-uniform  =>  G(S) == (M - |S|) mod 2 for every M in E(S)
  L2  E(S) parity-uniform  =>  G(T) in {0,1} for every safe T >= S
  L3  E(S) parity-mixed    =>  some safe T >= S has G(T) >= 2
  L4  control: E(S) mixed  =/=> G(S) >= 2   (K1298 "注意" says the converse fails)

No code is shared with ../scripts/, ../independent_s1/, ../independent_s2/.
Writes result.json next to this file and prints a Markdown digest.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

N_POINTS = 6
S_PARAM = 2
HERE = Path(__file__).resolve().parent


# --------------------------------------------------------------------------
# board construction from the definition only
# --------------------------------------------------------------------------
def two_subsets(n: int) -> list[frozenset[int]]:
    return [frozenset(p) for p in itertools.combinations(range(1, n + 1), 2)]


def perfect_matchings(elems: tuple[int, ...]):
    """All partitions of `elems` into unordered pairs (i.e. 1-factors of K_n)."""
    if not elems:
        yield ()
        return
    a, rest = elems[0], elems[1:]
    for i, b in enumerate(rest):
        tail_elems = rest[:i] + rest[i + 1 :]
        for tail in perfect_matchings(tail_elems):
            yield ((a, b),) + tail


def build_board():
    points = two_subsets(N_POINTS)
    point_id = {p: i for i, p in enumerate(points)}
    lines = []
    for matching in perfect_matchings(tuple(range(1, N_POINTS + 1))):
        lines.append(frozenset(frozenset(edge) for edge in matching))
    assert len(set(lines)) == len(lines), "duplicate lines"
    line_masks = []
    for line in lines:
        mask = 0
        for point in line:
            mask |= 1 << point_id[point]
        line_masks.append(mask)
    return points, lines, line_masks


def verify_board(points, lines, line_masks):
    per_line = {bin(m).count("1") for m in line_masks}
    point_degree = [0] * len(points)
    for line in lines:
        for point in line:
            point_degree[points.index(point)] += 1
    # any two distinct points lie on at most one common line
    pair_common = 0
    line_sets = [frozenset(L) for L in lines]
    for x, y in itertools.combinations(range(len(points)), 2):
        cnt = sum(1 for L in line_sets if points[x] in L and points[y] in L)
        pair_common = max(pair_common, cnt)
    return {
        "points": len(points),
        "lines": len(lines),
        "points_per_line": sorted(per_line),
        "lines_per_point": sorted(set(point_degree)),
        "max_common_lines_through_point_pair": pair_common,
        "distinct_blocks": len(set(line_masks)),
        "s": S_PARAM,
    }


# --------------------------------------------------------------------------
# safe flags, exact Grundy, extension-size sets
# --------------------------------------------------------------------------
def safe_flags(line_masks, n_points: int) -> bytearray:
    n_masks = 1 << n_points
    safe = bytearray(b"\x01") * n_masks
    for mask in range(n_masks):
        for lm in line_masks:
            if mask & lm == lm:
                safe[mask] = 0
                break
    return safe


def grundy_table(safe: bytearray, n_points: int) -> list[int]:
    """Exact Grundy by memoised recursion (mex over safe one-point extensions)."""
    n_masks = 1 << n_points
    g = [-1] * n_masks
    g[0] = 0

    def solve(mask: int) -> int:
        cached = g[mask]
        if cached >= 0:
            return cached
        seen = 0  # bitmask of child Grundy values
        for i in range(n_points):
            bit = 1 << i
            if mask & bit:
                continue
            nxt = mask | bit
            if safe[nxt]:
                seen |= 1 << solve(nxt)
        value = 0
        while seen >> value & 1:
            value += 1
        g[mask] = value
        return value

    for mask in range(n_masks):
        if safe[mask]:
            solve(mask)
    return g


def extension_sizes(safe: bytearray, n_points: int) -> list[frozenset[int]]:
    """E(mask) = sizes of maximal safe supersets of mask (exact, by DP)."""
    n_masks = 1 << n_points
    ext: list[frozenset[int] | None] = [None] * n_masks

    def solve(mask: int) -> frozenset[int]:
        cached = ext[mask]
        if cached is not None:
            return cached
        acc: set[int] = set()
        has_child = False
        for i in range(n_points):
            bit = 1 << i
            if mask & bit:
                continue
            nxt = mask | bit
            if safe[nxt]:
                has_child = True
                acc |= solve(nxt)
        if not has_child:
            acc = {bin(mask).count("1")}
        value = frozenset(acc)
        ext[mask] = value
        return value

    for mask in range(n_masks):
        if safe[mask]:
            solve(mask)
    return ext  # type: ignore[return-value]


def losing_table(safe: bytearray, n_points: int) -> list[bool]:
    """win[mask]: position is a first-player win under normal play.

    Independent of the Grundy recursion: used only to check G(S) == 0 <=> losing.
    """
    n_masks = 1 << n_points
    win = [False] * n_masks
    for mask in range(n_masks - 1, -1, -1):  # children have strictly larger masks
        if not safe[mask]:
            continue
        for i in range(n_points):
            bit = 1 << i
            if mask & bit:
                continue
            nxt = mask | bit
            if safe[nxt] and not win[nxt]:
                win[mask] = True
                break
    return win


def max_grundy_above(safe: bytearray, grundy: list[int], n_points: int) -> list[int]:
    """max{ G(T) : T safe, T >= S } by DP over supersets."""
    n_masks = 1 << n_points
    above = [-1] * n_masks

    def solve(mask: int) -> int:
        cached = above[mask]
        if cached >= 0:
            return cached
        best = grundy[mask]
        for i in range(n_points):
            bit = 1 << i
            if mask & bit:
                continue
            nxt = mask | bit
            if safe[nxt]:
                cand = solve(nxt)
                if cand > best:
                    best = cand
        above[mask] = best
        return best

    for mask in range(n_masks):
        if safe[mask]:
            solve(mask)
    return above


# --------------------------------------------------------------------------
# audit
# --------------------------------------------------------------------------
def audit():
    points, lines, line_masks = build_board()
    n_points = len(points)
    board = verify_board(points, lines, line_masks)

    safe = safe_flags(line_masks, n_points)
    grundy = grundy_table(safe, n_points)
    win = losing_table(safe, n_points)
    ext = extension_sizes(safe, n_points)
    above = max_grundy_above(safe, grundy, n_points)

    safe_masks = [m for m in range(1 << n_points) if safe[m]]
    maximal = [m for m in safe_masks if int(ext[m].__len__()) == 1 and bin(m).count("1") in ext[m]]

    # maximal = safe masks with no safe one-point extension
    def has_safe_child(mask: int) -> bool:
        for i in range(n_points):
            bit = 1 << i
            if mask & bit:
                continue
            if safe[mask | bit]:
                return True
        return False

    maximal = [m for m in safe_masks if not has_safe_child(m)]

    per_size: dict[int, dict] = {
        k: {"n_safe": 0, "uniform_even": 0, "uniform_odd": 0, "mixed": 0,
            "fail_L1": 0, "fail_L2": 0, "fail_L3": 0, "L4_mixed_but_G_le_1": 0,
            "max_reading_fail": 0}
        for k in range(n_points + 1)
    }
    fail_L1, fail_L2, fail_L3, L4 = [], [], [], []
    max_reading_examples = []
    ext_profile: dict[str, int] = {}
    differing_size_uniform: dict[str, int] = {}

    for mask in safe_masks:
        k = bin(mask).count("1")
        sizes = ext[mask]
        parities = {m % 2 for m in sizes}
        row = per_size[k]
        row["n_safe"] += 1
        ext_profile[",".join(map(str, sorted(sizes)))] = ext_profile.get(
            ",".join(map(str, sorted(sizes))), 0) + 1
        uniform = len(parities) == 1
        p = next(iter(parities))
        # alternative (wrong) reading: use the maximum size as "p"
        if grundy[mask] != (max(sizes) - k) % 2:
            row["max_reading_fail"] += 1
            if len(max_reading_examples) < 5:
                max_reading_examples.append(
                    {"mask": mask, "k": k, "E(S)": sorted(sizes),
                     "G(S)": grundy[mask], "predicted": (max(sizes) - k) % 2})
        if uniform:
            row["uniform_even" if p == 0 else "uniform_odd"] += 1
            if len(sizes) > 1:
                key = ",".join(map(str, sorted(sizes)))
                differing_size_uniform[key] = differing_size_uniform.get(key, 0) + 1
            bad_M = [M for M in sizes if grundy[mask] != (M - k) % 2]
            if bad_M:
                row["fail_L1"] += 1
                if len(fail_L1) < 8:
                    fail_L1.append({"mask": mask, "k": k, "E(S)": sorted(sizes),
                                    "G(S)": grundy[mask], "expected": (p - k) % 2})
            if above[mask] > 1:
                row["fail_L2"] += 1
                if len(fail_L2) < 8:
                    fail_L2.append({"mask": mask, "k": k, "E(S)": sorted(sizes),
                                    "max_G_above": above[mask]})
        else:
            row["mixed"] += 1
            if above[mask] <= 1:
                row["fail_L3"] += 1
                if len(fail_L3) < 8:
                    fail_L3.append({"mask": mask, "k": k, "E(S)": sorted(sizes),
                                    "max_G_above": above[mask]})
            if grundy[mask] <= 1:
                row["L4_mixed_but_G_le_1"] += 1
                if len(L4) < 8:
                    L4.append({"mask": mask, "k": k, "E(S)": sorted(sizes),
                               "G(S)": grundy[mask]})

    maximal_sizes: dict[int, int] = {}
    for mask in maximal:
        maximal_sizes[bin(mask).count("1")] = maximal_sizes.get(bin(mask).count("1"), 0) + 1

    grundy_values = sorted({grundy[m] for m in safe_masks})
    grundy_by_size: dict[int, dict[int, int]] = {}
    for mask in safe_masks:
        k = bin(mask).count("1")
        grundy_by_size.setdefault(k, {})
        grundy_by_size[k][grundy[mask]] = grundy_by_size[k].get(grundy[mask], 0) + 1

    total_uniform = sum(r["uniform_even"] + r["uniform_odd"] for r in per_size.values())
    total_mixed = sum(r["mixed"] for r in per_size.values())
    total_fail = sum(r["fail_L1"] for r in per_size.values())

    p_mismatch = [m for m in safe_masks if (grundy[m] == 0) == win[m]]
    consistency = {
        "safe_sets": len(safe_masks),
        "grundy_zero": sum(1 for m in safe_masks if grundy[m] == 0),
        "losing_or_win": sum(1 for m in safe_masks if not win[m]),
        "mismatch_G0_vs_losing": len(p_mismatch),
    }

    result = {
        "board": board,
        "totals": {
            "subsets": 1 << n_points,
            "safe_sets": len(safe_masks),
            "maximal_safe_sets": len(maximal),
            "uniform_parity_E": total_uniform,
            "mixed_parity_E": total_mixed,
            "failures_L1": total_fail,
            "failures_L2": sum(r["fail_L2"] for r in per_size.values()),
            "failures_L3": sum(r["fail_L3"] for r in per_size.values()),
            "mixed_with_G_le_1": sum(r["L4_mixed_but_G_le_1"] for r in per_size.values()),
            "max_reading_failures": sum(r["max_reading_fail"] for r in per_size.values()),
        },
        "maximal_sizes": {str(k): v for k, v in sorted(maximal_sizes.items())},
        "maximal_parity_classes": sorted({k % 2 for k in maximal_sizes}),
        "grundy_values": grundy_values,
        "grundy_by_size": {str(k): {str(g): c for g, c in sorted(v.items())}
                           for k, v in sorted(grundy_by_size.items())},
        "per_size": {str(k): v for k, v in sorted(per_size.items())},
        "consistency": consistency,
        "E_profile": dict(sorted(ext_profile.items(), key=lambda kv: (len(kv[0]), kv[0]))),
        "uniform_multiple_sizes": differing_size_uniform,
        "examples": {"fail_L1": fail_L1, "fail_L2": fail_L2,
                     "fail_L3": fail_L3, "mixed_but_G_le_1": L4,
                     "max_reading_failures": max_reading_examples},
    }
    (HERE / "result.json").write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    return result


def markdown(res: dict) -> str:
    t = res["totals"]
    out = []
    out.append("## Board")
    out.append("")
    out.append("```json")
    out.append(json.dumps(res["board"], indent=1))
    out.append("```")
    out.append("")
    out.append(f"Safe sets: **{t['safe_sets']}** of {t['subsets']} subsets. "
               f"Maximal safe sets: **{t['maximal_safe_sets']}** with sizes "
               f"{res['maximal_sizes']}.")
    out.append("")
    out.append("## Per-size localised audit (L1 = the claim of step 4)")
    out.append("")
    out.append("| k | safe S | E(S) all even | E(S) all odd | E(S) mixed | L1 failures | L2 failures | L3 failures | mixed but G(S)<=1 | max-size reading failures |")
    out.append("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for k, row in res["per_size"].items():
        out.append(f"| {k} | {row['n_safe']} | {row['uniform_even']} | {row['uniform_odd']} | "
                   f"{row['mixed']} | {row['fail_L1']} | {row['fail_L2']} | {row['fail_L3']} | "
                   f"{row['L4_mixed_but_G_le_1']} | {row['max_reading_fail']} |")
    out.append("")
    out.append("## Grundy by size")
    out.append("")
    vals = res["grundy_values"]
    out.append("| k | " + " | ".join(f"G={g}" for g in vals) + " |")
    out.append("|---:|" + "---:|" * len(vals))
    for k, row in res["grundy_by_size"].items():
        out.append(f"| {k} | " + " | ".join(str(row.get(str(g), 0)) for g in vals) + " |")
    out.append("")
    out.append("## Uniform-parity S whose maximal extensions have differing sizes")
    out.append("")
    if res["uniform_multiple_sizes"]:
        out.append("| E(S) | count |")
        out.append("|---|---:|")
        for k, v in sorted(res["uniform_multiple_sizes"].items()):
            out.append(f"| {{{k}}} | {v} |")
    else:
        out.append("(none)")
    out.append("")
    out.append("## Totals")
    out.append("")
    out.append(json.dumps(t, indent=1))
    out.append("")
    out.append("## Consistency check G(S) = 0 <=> losing (normal play)")
    out.append("")
    out.append(json.dumps(res["consistency"], indent=1))
    return "\n".join(out)


if __name__ == "__main__":
    res = audit()
    print(markdown(res))
