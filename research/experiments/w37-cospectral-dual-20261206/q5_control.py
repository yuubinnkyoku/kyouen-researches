"""Positive control at the target value m = 3, at the smaller order q = 5.

W(3,5) does have a 3-ovoid: 3 = (q+1)/2 is the hemisystem value and BLT 2009
Section 9 records the construction explicitly.  So the identical tabu kernel,
identical objective and identical target m has a known solution at q = 5 and
only a conjectured absence at q = 7.  Whatever the kernel does at q = 5 says
directly whether its q = 7 floor carries information.
"""

import json

import dualsearch
from geom import build


def main():
    report = {"task": "m=3 local-search control at q=5 (where a 3-ovoid exists)",
              "m": 3}
    for q in (5,):
        g = build(q)
        n = g["n"]
        for which in ("w", "dual"):
            prob, runs = dualsearch.run(which, m=3, restarts=6, iters=120000,
                                        stall=30000, q=q)
            rep = {
                "n_points": n,
                "size": 3 * (q * q + 1),
                "runs": runs,
                "best_defect": min(r["best_defect"] for r in runs),
            }
            if rep["best_defect"] == 0:
                hit = [r for r in runs if r["best_defect"] == 0][0]
                print(f"  q={q} {which}: DEFECT 0 found (seed {hit['seed']})")
            else:
                print(f"  q={q} {which}: best defect {rep['best_defect']}")
            report[f"q{q}_{which}"] = rep
    with open("output/q5_control.json", "w", encoding="utf-8") as f:
        json.dump(report, f, indent=1, sort_keys=True)
    print("wrote output/q5_control.json")


if __name__ == "__main__":
    main()
