"""temporary probe: structure of the defect-14 incumbents of W(3,7) (m=3)."""
import json
import itertools
from collections import Counter

import numpy as np

from search import Problem


def main():
    d = json.load(open("output/best.json", encoding="utf-8"))
    prob = Problem(7, 3)
    best = d["best"]["point_indices"]
    loads = prob.loads(prob.mask_of(best))
    bad = np.flatnonzero(loads != 3)
    print("defect", prob.defect(loads), "violated", bad.size,
          "histogram", prob.histogram(loads))
    under = [L for L in bad if loads[L] < 3]
    over = [L for L in bad if loads[L] > 3]
    print("underfull", len(under), "overfull", len(over))
    # are the 7 underfull lines concurrent? disjoint? spread?
    pts = [set(prob.line_points[L].tolist()) for L in under]
    inter = Counter()
    for a, b in itertools.combinations(range(len(pts)), 2):
        inter[len(pts[a] & pts[b])] += 1
    print("underfull pairwise intersections:", dict(inter))
    common = set.intersection(*pts)
    print("common point of the underfull lines:", sorted(common))
    over_common = set.intersection(*[set(prob.line_points[L].tolist()) for L in over])
    print("common point of the overfull lines:", sorted(over_common))
    # does the union of the 7 overfull (or underfull) lines lie in a plane?
    # a plane of PG(3,7) has 57 points; test the polar hyperplane of a point
    if over_common:
        x = next(iter(over_common))
        plane = set(np.flatnonzero(prob.W.form_mat[x] == 0).tolist())
        print("overfull lines inside x^perp:", all(set(prob.line_points[L].tolist()) <= plane for L in over))
    if common:
        y = next(iter(common))
        plane = set(np.flatnonzero(prob.W.form_mat[y] == 0).tolist())
        print("underfull lines inside y^perp:", all(set(prob.line_points[L].tolist()) <= plane for L in under))
    # how many of the 200 incumbents share the same violated-line set?
    sets = [tuple(sorted(r["best_set"])) for r in d["campaign"]["per_restart"]]
    print("incumbents", len(sets), "distinct", len(set(sets)))


if __name__ == "__main__":
    main()
