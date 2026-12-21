#!/usr/bin/env python3
"""Count the s >= L instances inside the published parity-characterization sweep.

`research/experiments/parity-characterization-20261125/report.md` enumerates
all k-uniform block families on n=4,5 points (k=2,3,4) for s=2,3 and records
8,360 boards / 0 violations in aggregate, without separating the trivial
s >= L instances.  This script regenerates exactly those exhaustive families
(the same combinatorial enumeration, no RNG involved) and reports how many
board instances satisfy s >= L = k, then re-checks the closed form
Grundy(S) = (|P| - |S|) mod 2 on each of them with an independent DP.

Read-only w.r.t. the repository; writes only under this directory.
"""

from __future__ import annotations

import itertools
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"
OUT.mkdir(parents=True, exist_ok=True)


def grundy_all(n: int, blocks, s: int):
    """Return (safe_count, grundy values per mask, maximal masks) for small n."""
    size = 1 << n
    bmasks = [sum(1 << p for p in B) for B in blocks]
    safe = bytearray(size)
    for mask in range(size):
        safe[mask] = all((mask & B).bit_count() <= s for B in bmasks)
    g = bytearray(size)
    for mask in range(size - 1, -1, -1):
        if not safe[mask]:
            g[mask] = 255
            continue
        seen = 0
        for p in range(n):
            bit = 1 << p
            if not (mask & bit) and safe[mask | bit]:
                seen |= 1 << g[mask | bit]
        v = 0
        while (seen >> v) & 1:
            v += 1
        g[mask] = v
    maximal = [
        m
        for m in range(size)
        if safe[m]
        and not any(safe[m | (1 << p)] for p in range(n) if not (m & (1 << p)))
    ]
    return sum(safe), g, maximal, size


def main() -> None:
    stats = Counter()
    per_case = {}
    bad = []
    for n in (4, 5):
        for k in (2, 3, 4):
            if k > n:
                continue
            fams = list(itertools.combinations(range(n), k))
            if not fams:
                continue
            case_count = 0
            for bits in range(1 << len(fams)):
                blocks = [fams[i] for i in range(len(fams)) if (bits >> i) & 1]
                if not blocks:
                    continue
                L = k  # uniform family
                for s in (2, 3):
                    if s < L:
                        continue  # claim hypothesis not met
                    case_count += 1
                    stats["boards_s_ge_L"] += 1
                    safe, g, maximal, size = grundy_all(n, blocks, s)
                    if safe != size:
                        bad.append({"n": n, "k": k, "s": s, "reason": "not all safe"})
                    if maximal != [size - 1]:
                        bad.append({"n": n, "k": k, "s": s, "reason": "extra maximal"})
                    for m in range(size):
                        if g[m] != ((n - m.bit_count()) & 1):
                            bad.append({"n": n, "k": k, "s": s, "reason": "formula"})
                            break
            per_case[f"n{n}_k{k}"] = case_count

    result = {
        "source": "research/experiments/parity-characterization-20261125/report.md",
        "counts_by_case": per_case,
        "total_s_ge_L_instances": stats["boards_s_ge_L"],
        "violations": bad,
    }
    (OUT / "sweep_s_ge_L_count.json").write_text(
        json.dumps(result, indent=1), encoding="utf-8"
    )
    print(json.dumps(result, indent=1))


if __name__ == "__main__":
    main()
