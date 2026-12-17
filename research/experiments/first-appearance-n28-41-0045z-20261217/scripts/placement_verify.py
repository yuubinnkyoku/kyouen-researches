#!/usr/bin/env python3
"""Independent placement-count verification of first-appearance circle counts.

For each (q0, n, [M...]): enumerate all primitive residue classes of each M
mod q0 (>=5 points), and count integer translations t such that the class
circle has >=5 points inside the n x n board. The sum over classes must equal
the enumeration count from enum_target_cd.js exactly.

This is a completely independent count: no triple enumeration, pure
residue-class geometry (RC parametrisation).
"""
import json, sys
sys.path.insert(0, "scripts")
from class_analysis_all import class_rows

CASES = [
    # (q0, n, [M...], expected_count)
    (11, 28, [27625], 48),
    (38, 28, [320450], 52),
    (16, 33, [69745, 99905], 104),
    (9, 34, [32045], 20),
    (13, 34, [61625], 52),
    (46, 36, [791282], 4),
    (19, 38, [160225], 40),
    (17, 39, [105625], 20),
    (12, 41, [71825], 24),
    (62, 41, [2101250], 4),
]


def count_placements(pts, n, k=5):
    """# of integer translations t with >=k of pts inside [0,n)^2."""
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    # t range: need at least one point inside
    cnt = 0
    for tx in range(-max(xs), n - min(xs)):
        for ty in range(-max(ys), n - min(ys)):
            inside = 0
            for (x, y) in pts:
                if 0 <= x + tx < n and 0 <= y + ty < n:
                    inside += 1
                    if inside >= k:
                        break
            if inside >= k:
                cnt += 1
    return cnt


def main():
    all_ok = True
    results = []
    for (q0, n, Ms, expect) in CASES:
        total = 0
        detail = []
        for M in Ms:
            rows, nreps = class_rows(q0, M)
            for r in rows:
                c = count_placements(r["points"], n)
                total += c
                detail.append({"M": M, "rho": r["rho"], "size": r["size"],
                               "ncut5": r["ncut5"], "placements": c})
        ok = total == expect
        all_ok &= ok
        print(f"q0={q0:3d} n={n} M={Ms} placements={total} expected={expect} "
              f"{'OK' if ok else 'MISMATCH'}")
        results.append({"q0": q0, "n": n, "M": Ms, "placements": total,
                        "expected": expect, "ok": ok, "detail": detail})
    print("ALL", "OK" if all_ok else "MISMATCH")
    json.dump({"all_ok": all_ok, "cases": results},
              open(sys.argv[1] if len(sys.argv) > 1 else "placement-counts.json", "w"),
              indent=1)


if __name__ == "__main__":
    main()
