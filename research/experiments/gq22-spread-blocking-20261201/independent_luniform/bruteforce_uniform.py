#!/usr/bin/env python3
"""Independent brute force for the "uniform block size L, s >= L is degenerate" claim.

Boards:
  * PG(2,3): 13 points / 13 lines / L = 4, built from scratch over F_3.
  * AG(2,3): 9 points / 12 lines / L = 3, built from scratch over F_3^2.
  * repo cross-checks: PG(2,2) s=3, AG(2,2) s=2, PG(2,3) s=3, AG(2,3) s=2,
    read from the published board files.

The script enumerates ALL subsets of each board, computes the Grundy value by
descending-mask DP (children are strict supersets, hence have larger mask index),
and checks:
  * every set is safe when s >= L;
  * the unique maximal safe set is the full point set P;
  * Grundy(S) == (|P| - |S|) mod 2 for every S;
and, at the boundary s = L-1:
  * safe(S) <=> no block is contained in S <=> P\\S meets every block;
  * maximal safe sets are exactly complements of minimal blocking sets.

Read-only w.r.t. the repository; writes only under this directory.
"""

from __future__ import annotations

import itertools
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
OUT = HERE / "output"
OUT.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------------------------------
# board constructions (deliberately independent of the repo board files)
# --------------------------------------------------------------------------

def canon3(v: tuple[int, int, int]) -> tuple[int, int, int]:
    """Canonical representative of a 1-dimensional subspace of F_3^3."""
    for c in v:
        if c % 3:
            inv = pow(c, -1, 3)
            return tuple((x * inv) % 3 for x in v)  # type: ignore[return-value]
    raise ValueError("zero vector")


def build_pg2q3():
    points = sorted(
        {canon3(v) for v in itertools.product(range(3), repeat=3) if any(v)}
    )
    idx = {p: i for i, p in enumerate(points)}
    lines = set()
    for a in points:  # a non-zero functional, same canonical form
        line = frozenset(
            idx[x]
            for x in points
            if sum(ai * xi for ai, xi in zip(a, x)) % 3 == 0
        )
        lines.add(line)
    return points, sorted(lines, key=sorted)


def build_ag2q3():
    pts = [(x, y) for x in range(3) for y in range(3)]
    idx = {p: i for i, p in enumerate(pts)}
    lines = set()
    for d in [(1, 0), (0, 1), (1, 1), (1, 2)]:
        for p in pts:
            line = frozenset(
                idx[((p[0] + t * d[0]) % 3, (p[1] + t * d[1]) % 3)]
                for t in range(3)
            )
            lines.add(line)
    return pts, sorted(lines, key=sorted)


def parse_board(path: Path):
    toks = path.read_text(encoding="utf-8").split()
    n, b = int(toks[0]), int(toks[1])
    blocks = []
    i = 2
    for _ in range(b):
        k = int(toks[i])
        i += 1
        blocks.append(frozenset(int(t) for t in toks[i : i + k]))
        i += k
    return n, blocks


# --------------------------------------------------------------------------
# exhaustive game analysis
# --------------------------------------------------------------------------

def analyze(n: int, blocks, s: int):
    """Enumerate all 2^n masks and return the full Grundy/maximality census."""
    bmasks = [sum(1 << p for p in B) for B in blocks]
    L = max(len(B) for B in blocks)
    size = 1 << n
    safe = bytearray(size)
    for mask in range(size):
        ok = 1
        for B in bmasks:
            if (mask & B).bit_count() > s:
                ok = 0
                break
        safe[mask] = ok

    g = bytearray(size)
    for mask in range(size - 1, -1, -1):
        if not safe[mask]:
            g[mask] = 255
            continue
        seen = 0
        for p in range(n):
            bit = 1 << p
            if not (mask & bit):
                ch = mask | bit
                if safe[ch]:
                    seen |= 1 << g[ch]
        v = 0
        while (seen >> v) & 1:
            v += 1
        g[mask] = v

    full = size - 1
    maximal = [
        mask
        for mask in range(size)
        if safe[mask]
        and not any(safe[mask | (1 << p)] for p in range(n) if not (mask & (1 << p)))
    ]
    dist = Counter(g[m] for m in range(size) if safe[m])
    formula_applicable = s >= L
    formula_bad = (
        sum(
            1
            for m in range(size)
            if safe[m] and g[m] != ((n - m.bit_count()) & 1)
        )
        if formula_applicable
        else None
    )
    maximal_by_size = Counter(m.bit_count() for m in maximal)
    return {
        "n": n,
        "blocks": len(blocks),
        "block_sizes": sorted({len(B) for B in blocks}),
        "s": s,
        "safe": sum(safe),
        "all_subsets": size,
        "grundy_dist": {str(k): v for k, v in sorted(dist.items())},
        "max_grundy": max(dist),
        "root_grundy": g[0],
        "maximal_count": len(maximal),
        "maximal_by_size": {str(k): v for k, v in sorted(maximal_by_size.items())},
        "maximal_is_full_only": maximal == [full],
        "formula_applicable": formula_applicable,
        "formula_bad": formula_bad,
        "full_safe": bool(safe[full]),
    }


def boundary_census(n: int, blocks, s: int):
    """Check the s = L-1 equivalences on all subsets and census maximal sets."""
    L = len(next(iter(blocks)))
    assert all(len(B) == L for B in blocks)
    assert s == L - 1
    bmasks = [sum(1 << p for p in B) for B in blocks]
    size = 1 << n
    safe = bytearray(size)
    no_block_inside = bytearray(size)
    is_blocking = bytearray(size)
    complement_blocking = bytearray(size)
    full = size - 1
    for mask in range(size):
        safe[mask] = all((mask & B).bit_count() <= s for B in bmasks)
        no_block_inside[mask] = all((mask & B) != B for B in bmasks)
        is_blocking[mask] = all((mask & B) != 0 for B in bmasks)
    for mask in range(size):
        complement_blocking[mask] = is_blocking[full ^ mask]

    # maximal safe sets and their complements
    maximal = [
        mask
        for mask in range(size)
        if safe[mask]
        and not any(safe[mask | (1 << p)] for p in range(n) if not (mask & (1 << p)))
    ]
    comps = [full ^ m for m in maximal]
    minimal_blocking = [
        c
        for c in range(size)
        if is_blocking[c]
        and all(
            not is_blocking[c & ~(1 << p)]
            for p in range(n)
            if c & (1 << p)
        )
    ]
    return {
        "n": n,
        "L": L,
        "s": s,
        "safe": sum(safe),
        "mismatch_safe_vs_no_block_inside": sum(
            1 for m in range(size) if safe[m] != no_block_inside[m]
        ),
        "mismatch_safe_vs_complement_blocking": sum(
            1 for m in range(size) if safe[m] != complement_blocking[m]
        ),
        "full_safe": bool(safe[full]),
        "maximal_count": len(maximal),
        "maximal_by_size": dict(sorted(Counter(m.bit_count() for m in maximal).items())),
        "complements_are_blocking": all(complement_blocking[m] for m in maximal),
        "complements_equal_minimal_blocking": sorted(comps) == sorted(minimal_blocking),
        "minimal_blocking_count": len(minimal_blocking),
        "minimal_blocking_sizes": dict(
            sorted(Counter(c.bit_count() for c in minimal_blocking).items())
        ),
    }


def main() -> None:
    results = {}

    # ---- independent board constructions ---------------------------------
    pg_pts, pg_lines = build_pg2q3()
    ag_pts, ag_lines = build_ag2q3()
    assert len(pg_pts) == 13 and len(pg_lines) == 13
    assert all(len(L) == 4 for L in pg_lines)
    assert len(ag_pts) == 9 and len(ag_lines) == 12
    assert all(len(L) == 3 for L in ag_lines)

    repo_pg = REPO / "research/experiments/projective-blocking-kyouen-20261125/output/board_pg2q3.txt"
    repo_ag = REPO / "research/experiments/s-parameter-kyouen-20261125/output/board_ag2q3.txt"
    n_pg, blk_pg = parse_board(repo_pg)
    n_ag, blk_ag = parse_board(repo_ag)
    results["board_match"] = {
        "pg2q3_matches_repo": (n_pg == 13 and set(blk_pg) == set(pg_lines)),
        "ag2q3_matches_repo": (n_ag == 9 and set(blk_ag) == set(ag_lines)),
        "pg2q3_repo_blocks": len(blk_pg),
        "ag2q3_repo_blocks": len(blk_ag),
    }

    # ---- s >= L on the two requested boards ------------------------------
    results["pg2q3_s4"] = analyze(13, pg_lines, 4)  # L = 4, s = L
    results["ag2q3_s3"] = analyze(9, ag_lines, 3)   # L = 3, s = L
    # extra: strict s > L
    results["pg2q3_s5"] = analyze(13, pg_lines, 5)
    results["ag2q3_s4"] = analyze(9, ag_lines, 4)

    # ---- boundary s = L-1 ------------------------------------------------
    results["pg2q3_boundary_s3"] = boundary_census(13, pg_lines, 3)
    results["ag2q3_boundary_s2"] = boundary_census(9, ag_lines, 2)

    # ---- repo s = L rows, independently reconstructed --------------------
    n, b = parse_board(
        REPO / "research/experiments/projective-blocking-kyouen-20261125/output/board_pg2q2.txt"
    )
    results["repo_pg2q2_s3"] = analyze(n, b, 3)  # L = 3, s = L

    n, b = parse_board(
        REPO / "research/experiments/s-parameter-kyouen-20261125/output/board_ag2q2.txt"
    )
    results["repo_ag2q2_s2"] = analyze(n, b, 2)  # L = 2, s = L

    # ---- repo boundary rows, independently reconstructed ----------------
    n, b = parse_board(
        REPO / "research/experiments/projective-blocking-kyouen-20261125/output/board_pg2q3.txt"
    )
    results["repo_pg2q3_s3"] = analyze(n, b, 3)
    n, b = parse_board(
        REPO / "research/experiments/s-parameter-kyouen-20261125/output/board_ag2q3.txt"
    )
    results["repo_ag2q3_s2"] = analyze(n, b, 2)

    (OUT / "bruteforce_results.json").write_text(
        json.dumps(results, indent=1), encoding="utf-8"
    )

    for key in [
        "board_match",
        "pg2q3_s4",
        "ag2q3_s3",
        "pg2q3_s5",
        "ag2q3_s4",
        "pg2q3_boundary_s3",
        "ag2q3_boundary_s2",
        "repo_pg2q2_s3",
        "repo_ag2q2_s2",
        "repo_pg2q3_s3",
        "repo_ag2q3_s2",
    ]:
        print(key, json.dumps(results[key], sort_keys=True))


if __name__ == "__main__":
    main()
