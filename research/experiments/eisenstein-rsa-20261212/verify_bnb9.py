"""Record + verify rhombus n=9 capacity witness (K9=19 exact).

B&B run: solver3/bnb3.go (128-bit masks) on instance_rhombus_n9.json,
11,348,962,984 nodes, exhausted=true in the solver output — this script
re-verifies the witness against both predicates and writes
output/bnb9_record.json.  (231 discarded digits in earlier draft note: the
solver JSON line is the source of the node count.)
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
    spec = importlib.util.spec_from_file_location("geom_bnb9", SIBLING)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["geom_bnb9"] = mod
    spec.loader.exec_module(mod)
    return mod


G = _load()

CASE = {
    "n": 9,
    "size": 19,
    "exhausted": True,
    "nodes": 11348962984,
    "solver": "bnb3 (128-bit propagation-bound)",
    "witness_idx": [5, 6, 9, 10, 12, 18, 19, 28, 30, 43, 47, 53, 59, 61, 62, 65, 71, 72, 76],
}


def main():
    n = CASE["n"]
    pts = G.board_points(n, "eisenstein")
    w = CASE["witness_idx"]
    assert len(w) == CASE["size"] == 19
    for q in itertools.combinations(w, 4):
        qp = [pts[k] for k in q]
        assert not G.primary_forbidden(qp, "eisenstein"), q
        assert not G.independent_forbidden(qp), q
    entry = dict(CASE)
    entry["witness_points"] = [list(pts[k]) for k in w]
    entry["verified"] = True
    record = {"boards": {f"n{n}": entry}}
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "bnb9_record.json")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(record, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("wrote", path, "verified both predicates")


if __name__ == "__main__":
    main()
