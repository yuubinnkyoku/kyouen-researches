"""Extra control: rebuild the BLP (Cor. 5.2) 4-partition of W(3,7) from scratch.

Known theory: W(3,q) for odd q splits into (q+1)/2 disjoint 2-ovoids
(Bamberg-Law-Penttila 2009, Cor 5.2); for q=7 that is four disjoint 2-ovoids
covering all 400 points, so every isotropic line meets each of them in exactly
2 points.

This script does not use that theory: it runs the *same* local search as
search.py, restricted (`allowed`) to the points not yet covered, four times in
a row.  If the result is a partition, then
  * the search can solve a genuinely constrained instance at q=7 (a stronger
    control than "some restart reaches 0 somewhere"), and
  * the point/line lists of geometry.py agree with published structure, which
    is the strongest available check on the geometry (a wrong line list would
    almost surely break every 2-ovoid).

Every part is re-verified exactly, disjointness and coverage are checked, and
the per-line pattern (2,2,2,2) is printed.
"""

from __future__ import annotations

import argparse
import json
import os
import time

import numpy as np

from search import Problem, campaign


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="output/partition.json")
    ap.add_argument("--restarts", type=int, default=8)
    ap.add_argument("--iters", type=int, default=120_000)
    args = ap.parse_args()
    t0 = time.time()
    prob = Problem(7, 2)
    remaining = np.ones(prob.n, dtype=bool)
    parts, stages = [], []

    for stage in range(4):
        need = int(remaining.sum())
        if need < prob.size:
            break
        res = campaign(7, 2, restarts=args.restarts, iters=args.iters,
                       stall=max(5000, args.iters // 4), procs=min(args.restarts, 16),
                       allowed=remaining.copy(), seed0=100 * stage)
        zeros = [r for r in res["per_restart"] if r["best_defect"] == 0]
        stage_info = {
            "stage": stage, "available_points": need,
            "best_defect": res["best_defect"], "n_zero": len(zeros),
            "wall_seconds": res["wall_seconds"],
        }
        if not zeros:
            stages.append(stage_info)
            print(f"stage {stage}: FAILED (best defect {res['best_defect']})")
            break
        part = sorted(zeros[0]["best_set"])
        part = [p for p in part if remaining[p]]
        stage_info["part_size"] = len(part)
        stages.append(stage_info)
        parts.append(part)
        remaining[part] = False
        print(f"stage {stage}: found a 2-ovoid inside {need} points "
              f"(defect 0 verified), {int(remaining.sum())} points left")

    report = {
        "task": "rebuild the BLP Cor 5.2 four-partition of W(3,7) by local search",
        "stages": stages,
        "n_parts": len(parts),
        "parts": parts,
        "wall_seconds": round(time.time() - t0, 1),
    }
    if len(parts) == 4:
        checks = [prob.verify(p) for p in parts]
        cov = len(set().union(*[set(p) for p in parts]))
        loads = [prob.loads(prob.mask_of(p)) for p in parts]
        stacked = np.stack(loads)                      # 4 x 400
        report["verified"] = {
            "each_part_is_2ovoid": all(c["is_m_ovoid"] for c in checks),
            "part_sizes": [c["size"] for c in checks],
            "pairwise_disjoint": cov == sum(len(p) for p in parts),
            "covers_all_points": cov == prob.n,
            "every_line_meets_each_part_twice": bool((stacked == 2).all()),
            "column_sums": sorted(set(int(v) for v in stacked.sum(axis=0))),
        }
        print(json.dumps(report["verified"], indent=1))
    report["success"] = len(parts) == 4 and report.get("verified", {}).get(
        "covers_all_points", False)

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(report, fh, indent=1, sort_keys=True)
    print("success:", report["success"], "->", args.out,
          f"({report['wall_seconds']}s)")


if __name__ == "__main__":
    main()
