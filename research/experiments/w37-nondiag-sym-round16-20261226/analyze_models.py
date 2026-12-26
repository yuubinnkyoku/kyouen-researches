"""Inspect orbit-incidence matrices for the canonical classes."""
from __future__ import annotations

import json
from collections import Counter

from common import HERE, SL, orbit_sizes


def main():
    probe = json.loads((HERE / "classes_probe.json").read_text())
    geo = SL.Geo()
    for name, rec in probe["reps"].items():
        orbs = rec["orbits"]
        m = len(orbs)
        A = [[0] * 400 for _ in range(m)]
        for oi, o in enumerate(orbs):
            for l in o:
                for pt in geo.lines[l]:
                    A[oi][pt] += 1
        pats = Counter()
        maxcoef = 0
        rowlens = Counter()
        total_inc = 0
        for pt in range(400):
            col = tuple(sorted(A[oi][pt] for oi in range(m) if A[oi][pt]))
            pats[col] += 1
            maxcoef = max(maxcoef, max(col))
            rowlens[len(col)] += 1
            total_inc += sum(col)
        print(f"{name:28s} vars={m:3d} sizes={rec['orbit_sizes']}")
        print(f"   maxcoef={maxcoef} point-equation coeff-pattern counts={dict(pats)}")
        print(f"   per-point nonzero orbit count distribution={dict(sorted(rowlens.items()))} "
              f"sum incidences={total_inc} (8 lines/point*8 pts/line*100 expected selected)")
        # Also line-side dual incidence: for each line orbit, how many points? always 8*size?


if __name__ == "__main__":
    main()

