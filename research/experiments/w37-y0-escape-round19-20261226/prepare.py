#!/usr/bin/env python3
"""Round18 task-84: build and independently audit the fixed-Y0 residual instance.

Inputs (tracked, read-only):
  research/experiments/w37-frame-pgl-orbit-20261225/input/frame_data.txt
  research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json

Output (new scratch files only):
  problem.txt      300 free lines x 8 point ids, then 400 points x 6 free line ids
  free_to_orig.json local free-line id -> original line id, Y0 ids, checks

Residual problem: choose 100 of the 300 lines outside Y0 so that every one of
the 400 points lies on exactly 2 chosen lines (equivalently a 2-cover disjoint
from Y0, or an m=4 cover Y0 union Z containing Y0).
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FRAME = ROOT / "research/experiments/w37-frame-pgl-orbit-20261225/input/frame_data.txt"
DUAL = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"


def main():
    raw = FRAME.read_text().splitlines()
    header = list(map(int, raw[0].split()))
    assert header == [400, 400, 100], header
    pts = [tuple(map(int, raw[1 + i].split())) for i in range(400)]
    lines = [tuple(map(int, raw[401 + i].split())) for i in range(400)]
    y0_frame = list(map(int, raw[801].split()))
    assert len(pts) == 400 and all(len(p) == 4 for p in pts)
    assert all(len(L) == 8 and len(set(L)) == 8 and all(0 <= p < 400 for p in L) for L in lines)
    assert len(set(lines)) == 400, "duplicate lines"
    # every point on exactly 8 lines
    p_inc = [[] for _ in range(400)]
    for li, L in enumerate(lines):
        for p in L:
            p_inc[p].append(li)
    assert all(len(x) == 8 for x in p_inc)
    # any two distinct lines share at most one point
    from collections import Counter
    pair_overlap = Counter()
    for p in range(400):
        inc = p_inc[p]
        for i in range(len(inc)):
            for j in range(i + 1, len(inc)):
                a, b = inc[i], inc[j]
                pair_overlap[(min(a, b), max(a, b))] += 1
    assert max(pair_overlap.values()) == 1

    dual = json.loads(DUAL.read_text())
    y0_dual = dual.get("solution") or dual.get("lines") or dual.get("y0")
    if isinstance(y0_dual, list) and y0_dual and isinstance(y0_dual[0], list):
        y0_dual = [x for row in y0_dual for x in row]
    assert y0_dual is not None
    y0 = sorted(int(x) for x in y0_dual)
    assert y0 == sorted(y0_frame), "frame Y0 list and dual_q7_m2 agree"
    assert len(y0) == 100 and len(set(y0)) == 100
    y0set = set(y0)

    # Y0 is a 2-cover
    load_y0 = [0] * 400
    for li in y0:
        for p in lines[li]:
            load_y0[p] += 1
    assert set(load_y0) == {2}
    # residual: 300 free lines, each point on 6
    free = [li for li in range(400) if li not in y0set]
    assert len(free) == 300
    free_pts = [sorted(lines[li]) for li in free]
    inc_free = [[] for _ in range(400)]
    for fi, ptset in enumerate(free_pts):
        for p in ptset:
            inc_free[p].append(fi)
    assert all(len(x) == 6 for x in inc_free)
    # induced free-line adjacency: 40-regular, 6000 edges
    adj = [set() for _ in range(300)]
    for p in range(400):
        inc = inc_free[p]
        for a in inc:
            for b in inc:
                if a != b:
                    adj[a].add(b)
    assert all(len(x) == 40 for x in adj)
    assert sum(len(x) for x in adj) == 12000
    # translation invariance of pair counts: each pair shares exactly one point
    total_pairs = sum(len(x) * (len(x) - 1) // 2 for x in inc_free)
    assert total_pairs == 6000 == sum(len(x) for x in adj) // 2

    with open(HERE / "problem.txt", "w") as f:
        f.write("300 400\n")
        for ptset in free_pts:
            f.write(" ".join(map(str, ptset)) + "\n")
        for p in range(400):
            f.write(" ".join(map(str, inc_free[p])) + "\n")

    (HERE / "free_to_orig.txt").write_text(" ".join(map(str, free)) + "\n")
    info = {
        "n_points": 400, "n_lines": 400, "n_y0": 100, "n_free": 300,
        "free_to_orig": free, "y0": y0,
        "free_line_size": 8, "free_point_degree": 6,
        "free_line_neighbours": 40,
        "free_induced_edges": 6000,
        "y0_loads": {"2": 400},
        "residual_target": "100 free lines, every point load 2",
        "energy_identity": "E=sum_p(load_p-2)^2=2*I-800, I=sum_p C(load_p,2); E=0 iff valid",
    }
    (HERE / "free_to_orig.json").write_text(json.dumps(info, indent=1) + "\n")
    print("AUDIT OK: frame consistent; Y0=100 lines loads{2:400}; free=300 lines; "
          "each point 6 free lines; free induced intersection graph 40-regular with 6000 edges.")
    print("free first/last:", free[:5], free[-5:])
    return 0


if __name__ == "__main__":
    sys.exit(main())
