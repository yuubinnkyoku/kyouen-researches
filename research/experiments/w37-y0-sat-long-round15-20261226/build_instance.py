"""Rebuild and audit the fixed-Y0 residual exact-2-of-6 instance for W(3,7).

Reads ONLY tracked inputs:
  research/experiments/w37-frame-pgl-orbit-20261225/input/dual_q7_m2.json  (Y0)
  research/experiments/w37-3ovoid-plane-20261205/wplane.py                 (W(3,7))

Outputs (in this scratch dir):
  instance.json : Y0, 300 free line ids, 400 point rows, 400 plane rows
  build_audit.json : checks and counts

The residual problem: choose 100 of the 300 lines outside Y0 so that every
point lies on exactly 2 chosen lines (equivalently Y0 + Z is an m=4 cover).
Every point has 8 isotropic lines, 2 in Y0, 6 free.  A plane p^perp contains
exactly 8 isotropic lines; for any m=4 cover exactly 4 lie in it, Y0 supplies
2, so the 6 free lines inside p^perp must also have exactly 2 chosen.
"""
from __future__ import annotations
import json
import os
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402

Y0_PATH = REPO / "research/experiments/w37-frame-pgl-orbit-20261225/input/dual_q7_m2.json"


def main():
    t0 = time.time()
    geo = wplane.build(7)
    t_geo = time.time() - t0
    n = geo["n"]
    nl = len(geo["iso_lines"])
    thru = geo["lines_through"]
    assert n == 400 and nl == 400
    y0rec = json.loads(Y0_PATH.read_text(encoding="utf-8"))
    y0 = sorted(y0rec["solution"])
    assert y0rec["q"] == 7 and y0rec["m"] == 2 and y0rec["side"] == "line"
    assert len(y0) == 100 and len(set(y0)) == 100 and all(0 <= x < nl for x in y0)

    y0set = set(y0)
    y0_loads = [sum(1 for L in thru[p] if L in y0set) for p in range(n)]
    assert set(y0_loads) == {2}, sorted(set(y0_loads))
    free = [L for L in range(nl) if L not in y0set]
    assert len(free) == 300
    loc = {L: i for i, L in enumerate(free)}  # local variable id 0..299

    # Point rows: free lines through each point, exactly 2 required.
    point_rows = []
    for p in range(n):
        row = sorted(loc[L] for L in thru[p] if L in loc)
        assert len(row) == 6, (p, len(row))
        point_rows.append(row)

    # Plane rows: free isotropic lines contained in the 57-point plane p^perp.
    # An isotropic line L lies in p^perp iff every point of L is orthogonal to p.
    perp_sets = [set(geo["perp"][p]) for p in range(n)]
    line_sets = [frozenset(L) for L in geo["iso_lines"]]
    plane_rows_global = []
    for p in range(n):
        S = perp_sets[p]
        row = [li for li in range(nl) if line_sets[li] <= S]
        assert len(row) == 8, (p, len(row))
        plane_rows_global.append(row)
    plane_rows = []
    plane_y0_counts = []
    for p in range(n):
        rowg = plane_rows_global[p]
        ky = sum(1 for L in rowg if L in y0set)
        plane_y0_counts.append(ky)
        row = sorted(loc[L] for L in rowg if L in loc)
        assert len(row) == 6 and ky == 2, (p, len(row), ky)
        plane_rows.append(row)

    # Cross checks: each free line covers 8 points and lies in 8 planes.
    assert sorted(sum(1 for row in point_rows if i in row) for i in range(300)) == [8] * 300
    assert sorted(sum(1 for row in plane_rows if i in row) for i in range(300)) == [8] * 300
    # No duplicate row supports, no row equals another.
    assert len({tuple(r) for r in point_rows}) == 400
    assert len({tuple(r) for r in plane_rows}) == 400
    # Each row's complement in free is also a valid row (2-of-6 equivalently 2-of-6 complement)?
    # Not a symmetry here in general; just record overlap statistics.
    p_overlaps = {}
    for a in range(400):
        sa = set(point_rows[a])
        for b in range(a + 1, 400):
            k = len(sa & set(point_rows[b]))
            p_overlaps[k] = p_overlaps.get(k, 0) + 1
    plane_overlap_counts_small = {}
    for a in range(400):
        sa = set(plane_rows[a])
        for b in range(400):
            if a == b:
                continue
            k = len(sa & set(plane_rows[b]))
            plane_overlap_counts_small[k] = plane_overlap_counts_small.get(k, 0) + 1
    inst = {
        "q": 7, "n_points": n, "n_lines": nl, "y0": y0, "free_lines": free,
        "var_note": "CNF var v=1..300 corresponds to free_lines[v-1]; local 0-based index = v-1",
        "point_rows": point_rows, "plane_rows": plane_rows,
    }
    (HERE / "instance.json").write_text(json.dumps(inst) + "\n", encoding="utf-8")
    audit = {
        "source_y0": str(Y0_PATH), "geometry_build_s": round(t_geo, 3),
        "n_points": n, "n_iso_lines": nl, "y0_size": len(y0),
        "y0_loads": {str(k): y0_loads.count(k) for k in sorted(set(y0_loads))},
        "free_count": len(free),
        "point_row_sizes": {str(k): sum(1 for r in point_rows if len(r) == k) for k in {6}},
        "plane_row_sizes": {str(k): sum(1 for r in plane_rows if len(r) == k) for k in {6}},
        "plane_y0_counts": {str(k): plane_y0_counts.count(k) for k in sorted(set(plane_y0_counts))},
        "free_line_point_degrees": {str(k): sum(1 for i in range(300) if sum(1 for r in point_rows if i in r) == k) for k in {8}},
        "free_line_plane_degrees": {str(k): sum(1 for i in range(300) if sum(1 for r in plane_rows if i in r) == k) for k in {8}},
        "point_row_pairwise_overlap_hist": {str(k): p_overlaps.get(k, 0) for k in sorted(p_overlaps)},
        "plane_row_ordered_pair_overlap_hist": {str(k): plane_overlap_counts_small.get(k, 0) for k in sorted(plane_overlap_counts_small)},
        "clauses_point_only": 400 * (20 + 6),
        "clauses_point_plus_plane": 400 * (20 + 6) * 2,
        "instance_keys": list(inst.keys()),
    }
    (HERE / "build_audit.json").write_text(json.dumps(audit, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(audit, indent=1))


if __name__ == "__main__":
    main()
