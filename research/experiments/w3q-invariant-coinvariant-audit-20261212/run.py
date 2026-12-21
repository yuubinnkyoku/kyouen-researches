"""Round 99: regenerate the invariant/coinvariant comparison table.

Runs two computations on the same cell model and group:

  ``C_H`` -- the coinvariant complex of the sign-twisted module, through round 97's window
             and modulus engine (``pairwise.degree_type``);
  ``L``   -- the live quotient, i.e. the invariant complex ``C^H`` in K2118's notation,
             through ``audit.homology_all``.

K2118 says ``C_H = L (+) D`` with ``D`` elementary 2, so the odd parts must agree.  The
third column set is K2115's stored ``homology`` from ``w3q-transfer-lattice-20261211``, which
should be ``L`` as well.  On ``H(3,4)`` it is not: it stores ``Z/30`` where ``L`` has
``Z/18``, and it stores torsion in degree 0, which no chain complex can have.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import audit as A  # noqa: E402
import obstruct as O  # noqa: E402
import pairwise as P  # noqa: E402

EXPERIMENTS = os.path.dirname(HERE)
TRANSFER = os.path.join(EXPERIMENTS, "w3q-transfer-lattice-20261211", "output",
                        "transfer.json")


def transfer_rows():
    with open(TRANSFER) as handle:
        data = json.load(handle)
    table = {}
    for board, entry in data["boards"].items():
        for side, side_entry in entry["sides"].items():
            for label, row in side_entry["rows"].items():
                triple = [(item[0], item[1], item[2]) for item in row["homology"]]
                table[(board, side, label)] = triple
    return table


def main():
    stored = transfer_rows()
    rows = []
    for board in ("doily", "W(3,3)", "H(3,4)"):
        levels, point_levels = O.M91.M65.board_complexes(board)
        group = O.M91.C82.board_group(board)
        generators = O.M91.C82.generators_for(group["elements"], group["n"])
        for side, level_list in (("delta", levels), ("M", point_levels)):
            record = O.M91.B.blocks(level_list, generators)
            coinvariant = [(k,) + P.degree_type(record, k)
                           for k in range(len(record["live_counts"]))]
            invariant = A.homology_all(record)
            for k, factors, free in coinvariant:
                if not factors and not free:
                    continue
                lift = invariant[k]
                witness = stored.get((board, side, "G"))
                rows.append({
                    "board": board, "side": side, "degree": k,
                    "coinvariant": [factors, free],
                    "invariant_L": [lift[1], lift[2]],
                    "odd_parts_agree": A.odd_part(factors) == A.odd_part(lift[1]),
                    "transfer_G": None if witness is None else witness[k],
                })
                print("%-8s %-5s k=%d  C_H=%-10s L=%-10s odd=%s  K2115=%s"
                      % (board, side, k, "%s|%d" % (factors, free),
                         "%s|%d" % (lift[1], lift[2]),
                         A.odd_part(factors) == A.odd_part(lift[1]),
                         None if witness is None else witness[k]), flush=True)
    disagree = [row for row in rows if not row["odd_parts_agree"]]
    zero = [(key, item) for key, triple in stored.items() for item in triple
            if item[0] == 0 and item[2]]
    payload = {"rows": rows,
               "odd_part_disagreements": len(disagree),
               "transfer_degree_zero_torsion": [{"row": list(key), "item": item}
                                                for key, item in zero],
               "note": "H_0 of a chain complex is free, so the degree-zero torsion in "
                       "K2115's artifact cannot be homology"}
    out = os.path.join(HERE, "output", "audit.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", newline="\n") as handle:
        json.dump(payload, handle, indent=1, sort_keys=True)
    print("odd-part disagreements: %d" % len(disagree))
    print("degree-zero torsion rows in K2115: %d" % len(zero))
    for key, item in zero[:12]:
        print("   ", key, item)


if __name__ == "__main__":
    main()
