"""Run the whole chain and merge the headline numbers into output/summary.json.

    python run_all.py            # about 9 minutes on 16 cores
    python run_all.py --quick    # smoke test, about 1 minute

Steps
  1. search.py    main attack on (q,m) = (7,3), 200 restarts  -> output/best.json
  2. controls.py  the same code where witnesses are known     -> output/controls.json
  3. variants.py  heavy (K1643) objective, kicks, warm start  -> output/variants.json
  4. partition.py auxiliary: BLP 4-partition rebuild attempt  -> output/partition.json

Every step is an ordinary script that can be run on its own; the default
budgets are chosen so that each one stays well under five minutes.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time


def main():
    quick = "--quick" in sys.argv
    here = os.path.dirname(os.path.abspath(__file__))
    os.chdir(here)
    t0 = time.time()

    main_args = ["--restarts", "200", "--iters", "100000", "--stall", "25000"]
    if quick:
        main_args = ["--restarts", "16", "--iters", "8000", "--stall", "2000"]

    steps = [
        ("main", [sys.executable, "search.py", *main_args,
                  "--out", "output/best.json"]),
        ("controls", [sys.executable, "controls.py",
                      "--out", "output/controls.json"] + (["--quick"] if quick else [])),
        ("variants", [sys.executable, "variants.py",
                      "--out", "output/variants.json"] + (["--scale", "0.4"] if quick else [])),
        ("partition", [sys.executable, "partition.py",
                       "--out", "output/partition.json"] + (["--restarts", "4"] if quick else [])),
    ]

    for name, cmd in steps:
        print(f"\n=== {name}: {' '.join(cmd[1:])}", flush=True)
        r = subprocess.run(cmd, cwd=here)
        if r.returncode != 0:
            print(f"step {name} failed with {r.returncode}")

    summary = {"wall_seconds": round(time.time() - t0, 1),
               "quick": quick, "steps": {}}
    for name, path in [("main", "output/best.json"),
                       ("controls", "output/controls.json"),
                       ("variants", "output/variants.json"),
                       ("partition", "output/partition.json")]:
        try:
            with open(path, encoding="utf-8") as fh:
                d = json.load(fh)
        except Exception as exc:                      # noqa: BLE001
            summary["steps"][name] = {"error": repr(exc)}
            continue
        if name == "main":
            summary["steps"][name] = d["statistics"]
            summary["steps"][name]["best_load_histogram"] = d["best"]["load_histogram"]
            summary["steps"][name]["best_is_3ovoid"] = d["best"]["is_m_ovoid"]
        elif name == "controls":
            summary["steps"][name] = {
                "verdict": d["verdict"],
                "cases": {f"q{c['q']}m{c['m']}": {
                    "restarts": c["restarts"], "n_zero": c["n_zero"],
                    "best_defect": c["best_defect"],
                    "min_violated_lines": c["best_viol"],
                    "zero_all_verified": c["zero_all_verified"],
                    "distinct_witnesses": c["n_zero_distinct_witnesses"]}
                    for c in d["cases"]},
                "structural": {k: v for k, v in d["structural"].items()
                               if isinstance(v, (bool, int))},
            }
        elif name == "variants":
            summary["steps"][name] = {
                "k1643_collapse_ok": d.get("k1643_collapse_ok"),
                "summary": d.get("summary"),
                "warm_start_initial_defect": d.get("warm_start_initial_defect"),
            }
        else:
            summary["steps"][name] = {
                "success": d.get("success"), "n_parts": d.get("n_parts"),
                "stages": d.get("stages"), "verified": d.get("verified"),
            }

    with open("output/summary.json", "w", encoding="utf-8") as fh:
        json.dump(summary, fh, indent=1, sort_keys=True)
    print("\n=== summary")
    print(json.dumps(summary["steps"]["main"], indent=1, sort_keys=True)[:1500])
    print(json.dumps(summary["steps"]["controls"], indent=1, sort_keys=True)[:1500])
    print("wrote output/summary.json", f"({summary['wall_seconds']}s total)")


if __name__ == "__main__":
    main()
