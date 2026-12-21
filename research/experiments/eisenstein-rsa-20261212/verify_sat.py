"""Record + verify rhombus min-maximal witnesses (s7=7, s8=8).

Searches were run with the Go saturated-set solver
(../../parabola-zerosum-20261212/solver/satsearch.go) on
instance_sat_n{7,8}.json in this directory:
  n=7: k=3,4,5,6 exhausted-not-found; k=7 witness found.
  n=8: k=3..7 exhausted-not-found; k=8 witness found.
This script re-verifies both witnesses against both predicates of the
sibling geometry module and writes output/sat_record.json.
"""

import itertools
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
SIBLING = os.path.join(HERE, "..", "eisenstein-lattice-20261212", "geom.py")


def _load():
    spec = importlib.util.spec_from_file_location("eisenstein_geom_sat", SIBLING)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["eisenstein_geom_sat"] = mod
    spec.loader.exec_module(mod)
    return mod


G = _load()

CASES = {
    7: {"s": 7, "witness_idx": [0, 5, 6, 10, 13, 20, 42],
        "nodes_k_eq_s": 2426423,
        "none_nodes": {"3": 17501, "4": 187194, "5": 1473290, "6": 8277032}},
    8: {"s": 8, "witness_idx": [0, 6, 7, 14, 15, 23, 42, 58],
        "nodes_k_eq_s": 83013680,
        "none_nodes": {"3": 40331, "4": 580846, "5": 6202066, "6": 48510487, "7": 269516837}},
}


def main():
    record = {"boards": {}}
    for n, case in CASES.items():
        pts = G.board_points(n, "eisenstein")
        w = case["witness_idx"]
        assert len(w) == case["s"]
        # safety both predicates
        for q in itertools.combinations(w, 4):
            qp = [pts[k] for k in q]
            assert not G.primary_forbidden(qp, "eisenstein"), q
            assert not G.independent_forbidden(qp), q
        # saturation: every outside point completes a forbidden quad with a placed triple
        wset = set(w)
        triples = list(itertools.combinations(w, 3))
        for p in range(n * n):
            if p in wset:
                continue
            assert any(G.primary_forbidden([pts[k] for k in t] + [pts[p]], "eisenstein")
                       for t in triples), p
        entry = dict(case)
        entry["witness_points"] = [list(pts[k]) for k in w]
        entry["verified"] = True
        record["boards"][f"n{n}"] = entry
        print(f"n={n} s={case['s']} witness verified both predicates + saturated", flush=True)
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "sat_record.json")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(record, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("wrote", path)


if __name__ == "__main__":
    main()
