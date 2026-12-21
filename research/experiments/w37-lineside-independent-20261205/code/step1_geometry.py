"""Deliverable 1: geometry sanity table for q = 3, 5, 7.

Builds W(3,q) from scratch and asserts every structural property.
Writes outputs/geometry_sanity.json.
"""
from __future__ import annotations

import json
import platform
import sys
import time
from pathlib import Path

import numpy as np

from w37lib import W3, klein_check

OUT = Path(__file__).resolve().parent.parent / "outputs"
OUT.mkdir(parents=True, exist_ok=True)


def main() -> dict:
    rows = []
    for q in (3, 5, 7):
        t0 = time.perf_counter()
        G = W3(q)
        t_build = time.perf_counter() - t0

        t0 = time.perf_counter()
        s = G.sanity()
        t_sanity = time.perf_counter() - t0

        t0 = time.perf_counter()
        k = klein_check(G)
        t_klein = time.perf_counter() - t0

        np.save(OUT / f"A_q{q}.npy", G.A)
        with open(OUT / f"lines_q{q}.json", "w", encoding="utf-8") as fh:
            json.dump(G.line_points, fh)

        rows.append({
            "q": q,
            "n_points": s["n_points"],
            "n_lines": s["n_lines"],
            "expected_(q+1)(q^2+1)": (q + 1) * (q * q + 1),
            "points_per_line": s["points_per_line"],
            "lines_per_point": s["lines_per_point"],
            "total_incidences": s["total_incidences"],
            "assert_all_points_equals_lines": s["n_points"] == s["n_lines"],
            "assert_every_line_has_q_plus_1_points": s["points_per_line"] == [q + 1],
            "assert_every_point_on_q_plus_1_lines": s["lines_per_point"] == [q + 1],
            "assert_lines_meet_in_at_most_one_point": s["lines_meet_in_at_most_one_point"],
            "collinear_point_pairs_by_form": s["collinear_point_pairs_2B0"],
            "pencils_reconstructed": s["pencils_reconstructed"],
            "build_seconds": round(t_build, 3),
            "sanity_seconds": round(t_sanity, 3),
            "klein": k,
            "klein_seconds": round(t_klein, 3),
        })
        print(f"q={q}: pts={s['n_points']} lines={s['n_lines']} "
              f"({t_build:.2f}s build, {t_sanity:.2f}s checks)")

    doc = {
        "experiment": "w37-lineside-independent-20261205",
        "step": "1-geometry-sanity",
        "created": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "python": sys.version.split()[0],
        "numpy": np.__version__,
        "platform": platform.platform(),
        "form": "B(x,y)=x0*y1-x1*y0+x2*y3-x3*y2 mod q",
        "rows": rows,
    }
    with open(OUT / "geometry_sanity.json", "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=2)
    print("wrote", OUT / "geometry_sanity.json")
    return doc


if __name__ == "__main__":
    main()
