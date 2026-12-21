"""Run the control table and write machine-readable results.

Usage: python sweep.py <budget_seconds> [--perp]
Writes output/results.json.
"""

from __future__ import annotations

import json
import os
import sys

from spread_csp import CONTROLS, run


def main(argv) -> int:
    budget = float(argv[1]) if len(argv) > 1 else 60.0
    use_perp = "--perp" in argv
    rows = []
    for q, m, expect, note in CONTROLS:
        res = run(q, m, budget, use_perp=use_perp)
        res.pop("witness", None)
        res["expect"] = expect
        res["note"] = note
        rows.append(res)
        print("(%d,%d) exp=%-9s got=%-8s nodes=%-8d %8.2fs  nvals=%d"
              % (q, m, expect, res["status"], res["nodes"], res["seconds"], res["nvals"]),
              flush=True)
    os.makedirs("output", exist_ok=True)
    name = "results_perp.json" if use_perp else "results.json"
    with open(os.path.join("output", name), "w", encoding="utf-8") as fh:
        json.dump({"budget": budget, "use_perp": use_perp, "rows": rows}, fh, indent=1)
    print("wrote output/%s" % name)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
