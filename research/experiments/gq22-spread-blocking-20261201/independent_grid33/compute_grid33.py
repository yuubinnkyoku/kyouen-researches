#!/usr/bin/env python3
"""Exact Grundy spectrum of Kyouen on the 3x3 grid geometry.

Board points: 9 cells (r, c), r, c in {0, 1, 2}.
Lines: the 3 rows and the 3 columns, each of size 3 (6 lines total).
For parameter s, a set S is safe iff every line L has |S intersect L| <= s.
A move adds one point while staying safe; normal play.

Exhaustive over all 2^9 = 512 subsets.  Grundy values use the usual
mex definition over safe one-point extensions.

Outputs (next to this script):
  result_s1.json
  result_s2.json
  SUMMARY.md
"""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
N = 3
N_POINTS = N * N
ALL = (1 << N_POINTS) - 1

# ---------------------------------------------------------------- geometry
CELLS = [(r, c) for r in range(N) for c in range(N)]
BIT = {(r, c): 1 << (r * N + c) for (r, c) in CELLS}

LINES: list[tuple[str, int]] = []
for r in range(N):
    LINES.append((f"row{r}", sum(BIT[(r, c)] for c in range(N))))
for c in range(N):
    LINES.append((f"col{c}", sum(BIT[(r, c)] for r in range(N))))

assert len(LINES) == 6
assert all(mask.bit_count() == 3 for _, mask in LINES)


def is_safe(mask: int, s: int) -> bool:
    return all((mask & line_mask).bit_count() <= s for _, line_mask in LINES)


def parity_class(sizes: set[int]) -> str:
    """Classify a non-empty set of maximal-extension sizes."""
    assert sizes
    evens = [x for x in sizes if x % 2 == 0]
    odds = [x for x in sizes if x % 2 == 1]
    if not odds:
        return "all-even"
    if not evens:
        return "all-odd"
    return "mixed"


def grundy_spectrum(s: int) -> dict:
    safe = [is_safe(mask, s) for mask in range(1 << N_POINTS)]

    @lru_cache(maxsize=None)
    def grundy(mask: int) -> int:
        """Memoized exact Grundy value (safe masks only)."""
        reachable: set[int] = set()
        for i in range(N_POINTS):
            bit = 1 << i
            if not (mask & bit):
                nxt = mask | bit
                if safe[nxt]:
                    reachable.add(grundy(nxt))
        g = 0
        while g in reachable:
            g += 1
        return g

    safe_masks = [m for m in range(1 << N_POINTS) if safe[m]]
    n_safe = len(safe_masks)
    max_size = max(m.bit_count() for m in safe_masks)

    # Grundy for every safe mask (memoized recursion).
    grundy_of = {m: grundy(m) for m in safe_masks}

    # Maximal safe sets: no safe one-point extension.
    maximal_masks = []
    for m in safe_masks:
        extendable = False
        for i in range(N_POINTS):
            bit = 1 << i
            if not (m & bit) and safe[m | bit]:
                extendable = True
                break
        if not extendable:
            maximal_masks.append(m)

    # N[k], M[k][g]
    N_by_size = {k: 0 for k in range(max_size + 1)}
    grundy_values = sorted(set(grundy_of.values()))
    max_grundy = max(grundy_values)
    M_by_size_grundy = {
        k: {str(g): 0 for g in range(max_grundy + 1)}
        for k in range(max_size + 1)
    }
    for m in safe_masks:
        k = m.bit_count()
        N_by_size[k] += 1
        M_by_size_grundy[k][str(grundy_of[m])] += 1

    # Maximal safe set size distribution.
    maximal_by_size: dict[str, int] = {}
    for m in maximal_masks:
        key = str(m.bit_count())
        maximal_by_size[key] = maximal_by_size.get(key, 0) + 1

    # Parity classification of maximal extensions.
    parity_class_by_size = {
        k: {"all-even": 0, "all-odd": 0, "mixed": 0}
        for k in range(max_size + 1)
    }
    for m in safe_masks:
        k = m.bit_count()
        sizes = {
            t.bit_count()
            for t in maximal_masks
            if (t & m) == m  # t is a superset of m
        }
        parity_class_by_size[k][parity_class(sizes)] += 1

    # ------------------------------------------------------------ checks
    assert sum(N_by_size.values()) == n_safe
    for k, row in M_by_size_grundy.items():
        assert sum(row.values()) == N_by_size[k], (k, row)
    assert sum(maximal_by_size.values()) == len(maximal_masks)
    for k, row in parity_class_by_size.items():
        assert sum(row.values()) == N_by_size[k], (k, row)
    # Maximal masks have no moves, hence Grundy 0.
    assert all(grundy_of[m] == 0 for m in maximal_masks)
    # Every safe mask has at least one maximal safe superset (itself or larger).
    for m in safe_masks:
        assert any((t & m) == m for t in maximal_masks)

    # Independent cross-check: iterative DP by descending popcount.
    order = sorted(range(1 << N_POINTS), key=int.bit_count, reverse=True)
    g_iter = [-1] * (1 << N_POINTS)
    for m in order:
        if not safe[m]:
            continue
        reach: set[int] = set()
        for i in range(N_POINTS):
            bit = 1 << i
            if not (m & bit) and safe[m | bit]:
                reach.add(g_iter[m | bit])
        g = 0
        while g in reach:
            g += 1
        g_iter[m] = g
    assert all(g_iter[m] == grundy_of[m] for m in safe_masks)

    # Independent cross-check: safe-mask counts by popcount.
    assert all(
        N_by_size[k] == sum(1 for m in safe_masks if m.bit_count() == k)
        for k in N_by_size
    )

    board = {
        "name": "Kyouen 3x3 grid (rows and columns)",
        "n_points": N_POINTS,
        "points": "cells (r,c), r,c in {0,1,2}",
        "geometry": "9 cells; lines are the 3 rows and the 3 columns",
        "line_count": len(LINES),
        "line_size": 3,
        "s": s,
        "safe_condition": f"every line L satisfies |S intersect L| <= {s}",
        "move_rule": "add one point while remaining safe; normal play (last move wins)",
        "line_masks": {name: mask for name, mask in LINES},
    }

    return {
        "board": board,
        "n_safe": n_safe,
        "N_by_size": N_by_size,
        "M_by_size_grundy": M_by_size_grundy,
        "maximal_by_size": maximal_by_size,
        "grundy_values": grundy_values,
        "max_grundy": max_grundy,
        "parity_class_by_size": parity_class_by_size,
        # not part of the required schema; used for SUMMARY.md only
        "_maximal_count": len(maximal_masks),
    }


def md_table(headers: list[str], rows: list[list[object]]) -> str:
    out = ["| " + " | ".join(headers) + " |"]
    out.append("|" + "|".join("---:" for _ in headers) + "|")
    for row in rows:
        out.append("| " + " | ".join(str(x) for x in row) + " |")
    return "\n".join(out)


def build_summary(r1: dict, r2: dict) -> str:
    def spectrum_section(r: dict) -> list[str]:
        s = r["board"]["s"]
        max_k = max(r["N_by_size"])
        gvals = r["grundy_values"]
        lines = []
        lines.append(f"### s = {s}")
        lines.append("")
        lines.append(
            f"- Safe sets: **{r['n_safe']}** of 512 subsets."
        )
        lines.append(
            "- Maximal safe set sizes: "
            + ", ".join(
                f"{k} -> {v}"
                for k, v in sorted(
                    r["maximal_by_size"].items(), key=lambda kv: int(kv[0])
                )
            )
            + f" (total maximal sets: {r['_maximal_count']})."
        )
        lines.append(
            f"- Distinct Grundy values: {gvals}; maximum Grundy value: **{r['max_grundy']}**."
        )
        lines.append("")
        lines.append("**N[k] and M[k][g]**")
        lines.append("")
        headers = ["k", "N[k]"] + [f"g={g}" for g in range(r["max_grundy"] + 1)]
        rows = []
        for k in range(max_k + 1):
            rows.append(
                [k, r["N_by_size"][k]]
                + [r["M_by_size_grundy"][k][str(g)] for g in range(r["max_grundy"] + 1)]
            )
        lines.append(md_table(headers, rows))
        lines.append("")
        lines.append("**Maximal safe set size distribution**")
        lines.append("")
        rows = [
            [k, v]
            for k, v in sorted(
                r["maximal_by_size"].items(), key=lambda kv: int(kv[0])
            )
        ]
        lines.append(md_table(["maximal size", "count"], rows))
        lines.append("")
        lines.append("**Parity classification of E(S) (sizes of maximal safe supersets)**")
        lines.append("")
        rows = []
        for k in range(max_k + 1):
            row = r["parity_class_by_size"][k]
            rows.append(
                [k, row["all-even"], row["all-odd"], row["mixed"], sum(row.values())]
            )
        lines.append(
            md_table(
                ["k", "all-even", "all-odd", "mixed", "total"],
                rows,
            )
        )
        lines.append("")
        return lines

    lines = [
        "# Kyouen on the 3x3 grid: exact Grundy spectrum (s = 1 and s = 2)",
        "",
        "Independent contrast-board computation for the "
        "`gq22-spread-blocking-20261201` experiment.",
        "",
        "## Board and rules",
        "",
        "- Points: the 9 cells `(r,c)`, `r,c in {0,1,2}`.",
        "- Lines: the 3 rows and the 3 columns, each of size 3 (6 lines total).",
        "- `s = 2`: `S` is safe iff every line `L` has `|S cap L| <= 2` "
        "(no full row and no full column).",
        "- `s = 1`: `S` is safe iff every line `L` has `|S cap L| <= 1` "
        "(no two points share a row or column; partial permutation matrices).",
        "- A move adds one point while keeping the set safe; normal play.",
        "",
        "## Method",
        "",
        "Exact memoized recursion over all `2^9 = 512` subsets. "
        "Grundy values are the mex of the Grundy values of all safe "
        "one-point extensions. Maximal safe sets are those with no safe "
        "one-point extension. For each safe `S`, `E(S)` is the set of sizes "
        "of maximal safe supersets of `S`; `S` is classified as `all-even`, "
        "`all-odd`, or `mixed` according to the parities in `E(S)`. "
        "An independent iterative DP cross-check reproduces every Grundy value.",
        "",
        "## Results",
        "",
    ]
    lines += spectrum_section(r1)
    lines += spectrum_section(r2)

    pure2 = r2["max_grundy"] <= 1 and all(
        row["mixed"] == 0 for row in r2["parity_class_by_size"].values()
    )
    mixed2 = sum(row["mixed"] for row in r2["parity_class_by_size"].values())
    lines += [
        "## Pure-parity check",
        "",
        "For `s = 1` pure parity holds exactly: every safe set has maximal "
        "extensions only of size 3, and the Grundy value is `1` for even `|S|` "
        "and `0` for odd `|S|` (the parity of the remaining move count).",
        "",
        (
            "The `s = 2` case **does not violate** pure parity: all Grundy values "
            "are in {0,1} and every `E(S)` is parity-homogeneous."
            if pure2
            else "The `s = 2` case **violates** pure parity: "
            + (
                f"Grundy values `{r2['grundy_values']}` occur"
                if r2["max_grundy"] > 1
                else "Grundy values other than 0/1 do not occur"
            )
            + (
                f", and {mixed2} safe sets have mixed-parity maximal extensions."
                if mixed2
                else "."
            )
        ),
        "",
        "## Files",
        "",
        "- `compute_grid33.py` - exhaustive computation (standard library only).",
        "- `result_s1.json` - machine-readable spectrum for `s = 1`.",
        "- `result_s2.json` - machine-readable spectrum for `s = 2`.",
        "- `SUMMARY.md` - this file.",
        "",
        "Reproduce with:",
        "",
        "```sh",
        "python compute_grid33.py",
        "```",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    r1 = grundy_spectrum(1)
    r2 = grundy_spectrum(2)

    for s, r in ((1, r1), (2, r2)):
        assert r["board"]["s"] == s
        payload = {k: v for k, v in r.items() if not k.startswith("_")}
        (HERE / f"result_s{s}.json").write_text(
            json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )

    (HERE / "SUMMARY.md").write_text(build_summary(r1, r2), encoding="utf-8")

    for s, r in ((1, r1), (2, r2)):
        print(
            f"s={s}: n_safe={r['n_safe']}, max_size={max(r['N_by_size'])}, "
            f"grundy_values={r['grundy_values']}, max_grundy={r['max_grundy']}, "
            f"maximal_by_size={r['maximal_by_size']}"
        )
        print(f"  N_by_size = {r['N_by_size']}")
        print(f"  M_by_size_grundy = {r['M_by_size_grundy']}")
        print(f"  parity_class_by_size = {r['parity_class_by_size']}")


if __name__ == "__main__":
    main()
