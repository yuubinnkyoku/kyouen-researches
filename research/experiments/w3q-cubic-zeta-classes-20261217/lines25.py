"""The expensive geometric gate: rational lines over F_25.

Run:  python lines25.py      (writes output/lines25.json, ~1-2 minutes)

Why this is separate from run.py
--------------------------------
Counting the lines of PG(3,25) means 407,526 lines per surface, so it is kept out
of the fast gate harness and written to its own artifact.

What it decides
---------------
The class table says which permutation type the Frobenius of the witness pair has,
and the number of F_{5^n}-rational lines equals the number of fixed points of U^n
on the 27 line classes:

    X (Fermat): t = (1,7,1,...) forces U^2 = 1, so all 27 lines are rational over
                F_25 and exactly 3 over F_5;
    Y (cross term): t = (1,1,1,...) with no fixed line over F_5 is the order-6 class
                of cycle type 6 6 6 6 3, whose U^2 is a product of 3-cycles and so has
                no fixed point: 0 lines over F_25 as well.

Both are predictions of the group-theoretic table that a direct count can refute.
"""

import json
import os
import time

import gf

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")

FERMAT = gf.diagonal([1, 1, 1, 1])
WITNESS_Y = dict(FERMAT)
WITNESS_Y[(2, 1, 0, 0)] = 1


def main():
    start = time.time()
    F25 = gf.GF(25)
    results = {
        "field": 25,
        "lines_in_PG3": gf.number_of_lines(25),
        "surfaces": [],
    }
    for name, poly in (("X_fermat", FERMAT), ("Y_cross_term", WITNESS_Y)):
        n = gf.count_lines(F25, poly)
        results["surfaces"].append(
            {"surface": name, "rational_lines_over_F25": n,
             "predicted": 27 if name == "X_fermat" else 0}
        )

    # A control whose answer is known independently (round 124/131: the Fermat
    # surface over F_4 has all 27 lines rational).
    F4 = gf.GF(4)
    results["control_fermat_over_F4"] = {
        "rational_lines": gf.count_lines(F4, FERMAT),
        "predicted": 27,
        "lines_in_PG3": gf.number_of_lines(4),
    }

    results["gates"] = [
        {
            "gate": "LINES25/F25_counts_match_class_predictions",
            "ok": all(
                s["rational_lines_over_F25"] == s["predicted"] for s in results["surfaces"]
            ),
            "detail": results["surfaces"],
        },
        {
            "gate": "LINES25/control_fermat_over_F4_is_27",
            "ok": results["control_fermat_over_F4"]["rational_lines"] == 27,
            "detail": results["control_fermat_over_F4"],
        },
    ]
    results["gates_total"] = len(results["gates"])
    results["gates_failed"] = sum(0 if g["ok"] else 1 for g in results["gates"])

    if not os.path.isdir(OUT):
        os.makedirs(OUT)
    with open(os.path.join(OUT, "lines25.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(results, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print(json.dumps({k: results[k] for k in ("surfaces", "control_fermat_over_F4")}, indent=1))
    print("gates %d failed %d  (%.0fs)"
          % (results["gates_total"], results["gates_failed"], time.time() - start))
    return 0 if results["gates_failed"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
