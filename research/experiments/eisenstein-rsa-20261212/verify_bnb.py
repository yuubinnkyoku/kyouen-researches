"""Verify the rhombus B&B witnesses (n=7 exact K=14, n=8 incumbent 16)
against both predicates of the sibling geometry module, and (re)write
output/bnb_record.json.  The B&B itself was run with the Go solver from
../eisenstein-hexpatch-20261212/solver/bnb.go on instance_rhombus_n{7,8}.json
in this directory (n=7: 105,946,620 nodes exhausted; n=8: 3,000,000,001
nodes = limit, not exhausted).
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
    spec = importlib.util.spec_from_file_location("eisenstein_geom_bnb", SIBLING)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["eisenstein_geom_bnb"] = mod
    spec.loader.exec_module(mod)
    return mod


G = _load()

CASES = {
    7: {"size": 14, "exhausted": True, "nodes": 105946620, "solver": "v1",
        "witness_idx": [0, 2, 5, 7, 10, 18, 21, 27, 30, 38, 41, 43, 46, 48]},
    8: {"size": 16, "exhausted": True, "nodes": 466956216, "solver": "v2-propagation-bound",
        "witness_idx": [0, 3, 8, 14, 16, 18, 22, 29, 34, 41, 47, 49, 52, 55, 60, 63]},
}


def main():
    record = {"boards": {}}
    for n, case in CASES.items():
        pts = G.board_points(n, "eisenstein")
        w = case["witness_idx"]
        assert len(w) == case["size"]
        bad_p = [q for q in itertools.combinations(w, 4)
                 if G.primary_forbidden([pts[k] for k in q], "eisenstein")]
        bad_i = [q for q in itertools.combinations(w, 4)
                 if G.independent_forbidden([pts[k] for k in q])]
        assert not bad_p and not bad_i, (n, bad_p[:2], bad_i[:2])
        entry = dict(case)
        entry["witness_points"] = [list(pts[k]) for k in w]
        entry["verified"] = True
        record["boards"][f"n{n}"] = entry
        print(f"n={n} size={case['size']} exhausted={case['exhausted']} verified=True", flush=True)
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "bnb_record.json")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(record, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("wrote", path)


if __name__ == "__main__":
    main()
