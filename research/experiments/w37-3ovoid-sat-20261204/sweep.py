"""Calibration sweep: the m-ovoid SAT system across (q, m), with a polar ablation.

Every row is run twice -- once with only the line constraints, once with the
polar-pair constraints (K1579) added as redundant consequences -- so the effect
of the implied geometry is measured rather than asserted.  Small instances only;
the (q,m) = (7,3) attempt is a separate long run.

Positive/negative controls with known answers:
  (3,1) UNSAT   Thas: no ovoid in W(3,q) for q odd
  (3,2) SAT     the hemisystem, m = (q+1)/2
  (3,3) UNSAT   the complement of a 3-ovoid would be a 1-ovoid, which is excluded by (3,1)
  (5,3) SAT     m = (q+1)/2 again
  (7,1) UNSAT   Thas again
  (7,2) SAT     2-ovoids of W(3,7) exist
"""

from __future__ import annotations

import json
import time

import sat_polar
import sat_minicard

ROWS = [
    (3, 1), (3, 2), (3, 3),
    (5, 1), (5, 2), (5, 3),
    (7, 1), (7, 2),
]


def main() -> None:
    out = []
    for q, m in ROWS:
        for polar in (False, True):
            t0 = time.time()
            if polar:
                res = sat_polar.solve(q, m, sym=True, use_polar=True)
            else:
                res = sat_minicard.solve(q, m, sym=True)
            row = {
                "q": q, "m": m, "polar_pairs": polar,
                "status": res["status"],
                "wall_seconds": res["wall_seconds"],
                "conflicts": (res.get("stats") or {}).get("conflicts"),
                "decisions": (res.get("stats") or {}).get("decisions"),
                "solution_size": res.get("solution_size"),
                "is_m_ovoid": res.get("is_m_ovoid"),
                "load_hist": res.get("load_hist"),
            }
            out.append(row)
            print(json.dumps(row, sort_keys=True), flush=True)
    with open("output/sweep.json", "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
