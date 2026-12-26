"""Relation between the two isotropic common transversals of a good triple.

Exhaustive over all 6,722,800 pairwise-skew triples.  For every triple with
2 isotropic common transversals m,m', record whether m,m' intersect or are
skew.  Also verifies the 8 common transversals of every skew pair form a
partial spread of pairwise skew lines.
"""
from __future__ import annotations

import json
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import geom  # noqa: E402


def main():
    t0 = time.time()
    _, lines, through, nm = geom.geometry()
    rel = Counter()
    pair_skew = Counter()
    intersection_points = Counter()
    for i in range(400):
        Ni = nm[i]
        for j in range(i + 1, 400):
            if (Ni >> j) & 1:
                continue
            C = Ni & nm[j]
            # verify T_ij is an 8-line partial spread on 64 points
            T = []
            x = C
            while x:
                low = x & -x
                T.append(low.bit_length() - 1)
                x ^= low
            assert len(T) == 8
            bad = 0
            for a in range(8):
                bad += (nm[T[a]] >> T[a]).bit_count()
                for b in range(a + 1, 8):
                    if (nm[T[a]] >> T[b]) & 1:
                        bad += 1
            pair_skew[bad] += 1
            for k in range(j + 1, 400):
                if ((Ni >> k) & 1) or ((nm[j] >> k) & 1):
                    continue
                D = C & nm[k]
                if D:
                    low = D & -D
                    m = low.bit_length() - 1
                    rest = D ^ low
                    low2 = rest & -rest
                    m2 = low2.bit_length() - 1
                    assert rest == low2
                    if (nm[m] >> m2) & 1:
                        rel["meet"] += 1
                        inter = set(lines[m]) & set(lines[m2])
                        # where is intersection: on k / i / j / outside
                        on = []
                        for name, L in (("i", i), ("j", j), ("k", k)):
                            if inter & set(lines[L]):
                                on.append(name)
                        intersection_points[tuple(on)] += 1
                    else:
                        rel["skew"] += 1
    out = {
        "good_triples": sum(rel.values()),
        "transversal_pair_relation": dict(rel),
        "intersection_on_triple_lines": {"+".join(k) if k else "outside": v for k, v in intersection_points.items()},
        "T_ij_partial_spread_checks_0bad": pair_skew.get(0, 0),
        "wall_s": round(time.time() - t0, 2),
    }
    print(json.dumps(out, indent=2))
    (HERE / "good_transversals.json").write_text(json.dumps(out, indent=2) + "\n")


if __name__ == "__main__":
    main()
