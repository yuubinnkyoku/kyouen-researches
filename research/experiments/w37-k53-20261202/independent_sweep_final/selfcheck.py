"""Positive/negative controls for the verifier used in report.py.

Uses the known K1483 55-point double-pencil witness (blocking, max line hit 6) as the
positive control and random 53-sets as the negative control, so that "no SAT witness"
in the final report cannot be an artefact of a verifier that always says "blocking".

usage: python selfcheck.py
"""
import json
import os
import random

from report import load_geom, verify_set

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "selfcheck.json")

FIFTY_FIVE = [0, 2, 3, 4, 5, 6, 7, 15, 36, 50, 60, 61, 62, 64, 67, 68, 69, 71, 74, 75,
              76, 78, 81, 82, 83, 85, 88, 89, 90, 92, 95, 96, 97, 99, 102, 103, 104,
              113, 134, 148, 162, 169, 190, 225, 232, 239, 267, 274, 281, 316, 337,
              344, 358, 372, 393]


def excess(geom, C):
    """The 3 (or m) 'extra' points of C w.r.t. the fixed spread: everything beyond the
    first point of C in each spread class."""
    by = {}
    for p in sorted(C):
        by.setdefault(geom["class_of"][p], []).append(p)
    return sorted(p for pts in by.values() for p in pts[1:])


def main():
    g = load_geom()
    res = {}

    pos = verify_set(g, FIFTY_FIVE)
    res["positive_control_55set"] = {
        "size": pos["size"], "blocking": pos["blocking"],
        "n_uncovered": pos["n_uncovered_lines"], "max_line_hit": pos["max_line_hit"],
        "line_hit_histogram": pos["lines_hit_histogram"],
        "spread_classes_covered": pos["spread_classes_covered"],
        "class_counts_max": pos["class_counts_max"],
        "excess": excess(g, FIFTY_FIVE),
        "excess_expected": [71, 78, 85, 92, 99],
        "excess_matches_readme": excess(g, FIFTY_FIVE) == [71, 78, 85, 92, 99],
        "sum_class_excess": pos["size"] - 50,
    }

    neg = []
    rng = random.Random(20261202)
    for seed in range(5):
        # a random *transversal*: one point per spread class, i.e. a 50-set
        # plus 3 random extra points -> size 53, the shape a 53-set would have
        C = []
        for c, li in enumerate(g["spread"]):
            C.append(rng.choice(g["lines"][li]))
        while len(C) < 53:
            p = rng.randrange(400)
            if p not in C:
                C.append(p)
        v = verify_set(g, C)
        neg.append({"seed": seed, "size": v["size"], "blocking": v["blocking"],
                    "n_uncovered": v["n_uncovered_lines"], "max_line_hit": v["max_line_hit"]})
    res["negative_controls_random_53sets"] = neg
    res["negative_controls_any_blocking"] = any(n["blocking"] for n in neg)
    res["verifier_is_not_vacuous"] = (pos["blocking"] and
                                      not any(n["blocking"] for n in neg))
    json.dump(res, open(OUT, "w"), indent=1)
    print(json.dumps(res, indent=1))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
