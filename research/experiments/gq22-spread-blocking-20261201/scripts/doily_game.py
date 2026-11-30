"""Exact Grundy spectrum of the Kyouen game on the doily GQ(2,2).

Board: points = 15 pairs from {1..6}; lines = 15 partitions of {1..6} into
three pairs (each line = its three pairs).  Every line has 3 points.

Parameters s = 1 (partial-spread game) and s = 2 (blocking-set game).
Full memoised DP over 2^15 subsets; no approximations.
"""

from __future__ import annotations

import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(parents=True, exist_ok=True)

PAIRS = [(i, j) for i in range(1, 7) for j in range(i + 1, 7)]
IDX = {p: k for k, p in enumerate(PAIRS)}
N = len(PAIRS)


def partitions(items):
    if not items:
        yield []
        return
    a = items[0]
    for k in range(1, len(items)):
        b = items[k]
        rest = items[1:k] + items[k + 1 :]
        for tail in partitions(rest):
            yield [(a, b)] + tail


lines = []
for part in partitions(list(range(1, 7))):
    mask = 0
    for a, b in part:
        mask |= 1 << IDX[(min(a, b), max(a, b))]
    lines.append(mask)
lines = sorted(set(lines))

POP = [bin(m).count("1") for m in range(1 << N)]


def board_checks() -> dict:
    per_point = [0] * N
    pair_hits: dict[int, int] = {}
    for L in lines:
        pts = [x for x in range(N) if (L >> x) & 1]
        assert len(pts) == 3, L
        for x in pts:
            per_point[x] += 1
        for a in range(3):
            for b in range(a + 1, 3):
                key = pts[a] * N + pts[b]
                pair_hits[key] = pair_hits.get(key, 0) + 1
    return {
        "points": N,
        "lines": len(lines),
        "points_per_line": sorted({POP[L] for L in lines}),
        "lines_per_point": sorted(set(per_point)),
        "max_lines_through_point_pair": max(pair_hits.values()),
        "distinct_collinear_pairs": len(pair_hits),
        "non_collinear_pairs": N * (N - 1) // 2 - len(pair_hits),
    }


def spectrum(s: int) -> dict:
    safe = bytearray(1 << N)
    for m in range(1 << N):
        ok = 1
        for L in lines:
            if POP[m & L] > s:
                ok = 0
                break
        safe[m] = ok

    grundy = [0] * (1 << N)
    maximal = bytearray(1 << N)
    # E(S) = set of sizes of maximal safe supersets of S
    esize = [None] * (1 << N)

    order = sorted(range(1 << N), key=lambda m: -POP[m])
    for m in order:
        if not safe[m]:
            continue
        seen = set()
        ext = set()
        is_max = True
        for x in range(N):
            if (m >> x) & 1:
                continue
            mm = m | (1 << x)
            if safe[mm]:
                is_max = False
                seen.add(grundy[mm])
                ext |= esize[mm]
        g = 0
        while g in seen:
            g += 1
        grundy[m] = g
        if is_max:
            maximal[m] = 1
            esize[m] = {POP[m]}
        else:
            esize[m] = ext

    n_by_size: dict[str, int] = {}
    m_by: dict[str, dict[str, int]] = {}
    maximal_by_size: dict[str, int] = {}
    parity_class: dict[str, list[int]] = {}
    for m in range(1 << N):
        if not safe[m]:
            continue
        k = str(POP[m])
        n_by_size[k] = n_by_size.get(k, 0) + 1
        row = m_by.setdefault(k, {})
        gk = str(grundy[m])
        row[gk] = row.get(gk, 0) + 1
        if maximal[m]:
            maximal_by_size[k] = maximal_by_size.get(k, 0) + 1
        parities = {v % 2 for v in esize[m]}
        tag = "even" if parities == {0} else "odd" if parities == {1} else "mixed"
        cell = parity_class.setdefault(k, [0, 0, 0])
        cell[0 if tag == "even" else 1 if tag == "odd" else 2] += 1

    return {
        "s": s,
        "n_safe": sum(n_by_size.values()),
        "N_by_size": dict(sorted(n_by_size.items(), key=lambda t: int(t[0]))),
        "M_by_size_grundy": {
            k: dict(sorted(v.items(), key=lambda t: int(t[0])))
            for k, v in sorted(m_by.items(), key=lambda t: int(t[0]))
        },
        "maximal_by_size": dict(
            sorted(maximal_by_size.items(), key=lambda t: int(t[0]))
        ),
        "grundy_values": sorted({int(g) for row in m_by.values() for g in row}),
        "max_grundy": max(int(g) for row in m_by.values() for g in row),
        "parity_class_by_size": {
            k: {"even": v[0], "odd": v[1], "mixed": v[2]}
            for k, v in sorted(parity_class.items(), key=lambda t: int(t[0]))
        },
    }


def partial_spread_counts() -> dict[str, int]:
    """Sets of pairwise non-collinear points, by size (safety for s=1)."""
    out: dict[str, int] = {}
    for m in range(1 << N):
        ok = 1
        for L in lines:
            if POP[m & L] > 1:
                ok = 0
                break
        if ok:
            k = str(POP[m])
            out[k] = out.get(k, 0) + 1
    return dict(sorted(out.items(), key=lambda t: int(t[0])))


def main() -> None:
    checks = board_checks()
    print("board checks:", json.dumps(checks, sort_keys=True))
    assert checks["lines"] == 15 and checks["max_lines_through_point_pair"] == 1

    result = {"board": checks, "partial_spreads_by_size": partial_spread_counts()}
    for s in (1, 2):
        result[f"s{s}"] = spectrum(s)
        print(f"--- s={s} ---")
        print("n_safe =", result[f"s{s}"]["n_safe"])
        print("N_by_size =", result[f"s{s}"]["N_by_size"])
        print("maximal =", result[f"s{s}"]["maximal_by_size"])
        print("max_grundy =", result[f"s{s}"]["max_grundy"])
        print("grundy values =", result[f"s{s}"]["grundy_values"])

    (OUT / "doily_spectrum.json").write_text(
        json.dumps(result, indent=1, sort_keys=True) + "\n", encoding="utf-8"
    )
    print("wrote", OUT / "doily_spectrum.json")


if __name__ == "__main__":
    main()
