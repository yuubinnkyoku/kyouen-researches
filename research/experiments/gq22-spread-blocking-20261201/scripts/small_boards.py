"""Small-board census: where does a Grundy value >= 2 first appear?

Boards:
  * PG(2,2)   : 7 points, 7 lines of size 3.
  * grid 3x3  : 9 points, 6 lines (3 rows + 3 columns), all of size 3.
  * AG(2,3)   : 9 points, 12 lines of size 3 (four parallel classes).
  * doily     : 15 points, 15 lines of size 3 (GQ(2,2)), supplied by callers.

For each board and parameter s the script reports the exact Grundy spectrum,
the maximal-safe size distribution and the maximum Grundy value.  Everything is
computed by memoised recursion over all subsets, so the output is exact.
"""

from __future__ import annotations

import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(parents=True, exist_ok=True)


def spectrum(n_points: int, line_masks: list[int], s: int) -> dict:
    pop = [bin(m).count("1") for m in range(1 << n_points)]
    safe = bytearray(1 << n_points)
    for m in range(1 << n_points):
        safe[m] = all(pop[m & L] <= s for L in line_masks)
    grundy = [0] * (1 << n_points)
    maximal_by_size: dict[int, int] = {}
    m_by: dict[int, dict[int, int]] = {}
    for m in sorted(range(1 << n_points), key=lambda z: -pop[z]):
        if not safe[m]:
            continue
        seen = set()
        is_max = True
        for x in range(n_points):
            if (m >> x) & 1:
                continue
            mm = m | (1 << x)
            if safe[mm]:
                is_max = False
                seen.add(grundy[mm])
        g = 0
        while g in seen:
            g += 1
        grundy[m] = g
        row = m_by.setdefault(pop[m], {})
        row[g] = row.get(g, 0) + 1
        if is_max:
            maximal_by_size[pop[m]] = maximal_by_size.get(pop[m], 0) + 1
    values = sorted({g for row in m_by.values() for g in row})
    return {
        "n_points": n_points,
        "n_lines": len(line_masks),
        "line_size": sorted({pop[L] for L in line_masks}),
        "s": s,
        "n_safe": sum(sum(r.values()) for r in m_by.values()),
        "M_by_size_grundy": {str(k): dict(sorted(v.items())) for k, v in sorted(m_by.items())},
        "maximal_by_size": {str(k): v for k, v in sorted(maximal_by_size.items())},
        "grundy_values": values,
        "max_grundy": max(values),
    }


def pg22() -> list[int]:
    # points = the 7 nonzero vectors of F_2^3; the line on x, y is {x, y, x^y}
    masks = set()
    for x in range(1, 8):
        for y in range(x + 1, 8):
            masks.add((1 << (x - 1)) | (1 << (y - 1)) | (1 << ((x ^ y) - 1)))
    assert len(masks) == 7, len(masks)
    return sorted(masks)


def grid33() -> list[int]:
    masks = []
    for r in range(3):
        m = 0
        for c in range(3):
            m |= 1 << (3 * r + c)
        masks.append(m)
    for c in range(3):
        m = 0
        for r in range(3):
            m |= 1 << (3 * r + c)
        masks.append(m)
    return sorted(set(masks))


def ag23() -> list[int]:
    masks = []
    for d in range(4):
        for b in range(3):
            m = 0
            for t in range(3):
                if d == 0:
                    x, y = t, b
                elif d == 1:
                    x, y = b, t
                elif d == 2:
                    x, y = t, (t + b) % 3
                else:
                    x, y = t, (2 * t + b) % 3
                m |= 1 << (3 * y + x)
            masks.append(m)
    return sorted(set(masks))


def main() -> None:
    boards = {
        "PG(2,2)": pg22(),
        "grid3x3": grid33(),
        "AG(2,3)": ag23(),
    }
    result = {}
    for name, masks in boards.items():
        n = max(bin(m).count("1") for m in masks) and max(
            max(i for i in range(32) if (m >> i) & 1) for m in masks
        ) + 1
        for s in (1, 2):
            r = spectrum(n, masks, s)
            result[f"{name}|s={s}"] = r
            print(
                f"{name:9s} s={s}  n={r['n_points']:2d} lines={r['n_lines']:2d} "
                f"safe={r['n_safe']:6d} maxG={r['max_grundy']} "
                f"maximal={r['maximal_by_size']} values={r['grundy_values']}"
            )
    (OUT / "small_boards.json").write_text(
        json.dumps(result, indent=1, sort_keys=True) + "\n", encoding="utf-8"
    )
    print("wrote", OUT / "small_boards.json")


if __name__ == "__main__":
    main()
