"""Round 98 audit of round 96: does the generator-orientation fix change any published number?

Round 96's ``lattice_data`` built the generators of ``H_k(L)`` as
``matvec(basis, coordinate)``, but ``basis`` holds the kernel vectors as *rows*, so that
call returns ``basis * coordinate`` -- a vector of length ``kernel_rank`` instead of
``width``.  ``delta_vectors`` then fed that short vector to ``matvec(B_k, .)``, which
truncates to ``len(vector)`` entries and stays silent.

Round 96's stored numbers that could move are ``hit``/``r``, ``rank_delta``, ``coker_dim``
and ``predicted``.  This module recomputes them with the corrected construction and compares
against ``orders.json`` (round 96) and against round 93's independent ``actual_two_exponent``.

It does *not* rewrite round 96's artifact: that file is the round's primary record.  What it
does is say, per degree, whether the published value is still right.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXPERIMENTS = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(EXPERIMENTS, "w3q-type-obstruction-20261211"))
sys.path.insert(0, HERE)

import obstruct as O  # noqa: E402
import klass as K  # noqa: E402

ORDERS = os.path.join(EXPERIMENTS, "w3q-small-complex-order-20261211", "output",
                      "orders.json")
REPAIR = os.path.join(EXPERIMENTS, "w3q-cone-repair-20261211", "output", "repair.json")


def two_valuation(value):
    exponent = 0
    while value and value % 2 == 0:
        value //= 2
        exponent += 1
    return exponent


def roster_for(name):
    group = O.M91.C82.board_group(name)
    elements, n = group["elements"], group["n"]
    order = len(elements)
    roster = [("G", O.M91.C82.generators_for(elements, n), order)]
    for prime in O.M91.PRIMES:
        if order % prime:
            continue
        found = O.M91.T.sylow_subgroup(elements, n, prime)
        roster.append(("Sylow%d" % prime,
                       O.M91.T.generators_for(found["elements"], n), found["order"]))
    return roster


def main():
    with open(ORDERS) as handle:
        stored = json.load(handle)
    with open(REPAIR) as handle:
        repair = json.load(handle)
    index = {}
    for row in stored["rows"]:
        index[(row["board"], row["side"], row["subgroup"])] = \
            {item["degree"]: item for item in row["degrees"]}
    exact = {}
    for name, board in repair["boards"].items():
        for side, entry in board["sides"].items():
            for row in entry["rows"]:
                exact[(name, side, row["subgroup"])] = (
                    bool(row.get("integral_known")),
                    {item["degree"]: item for item in row.get("degrees", [])})
    moved = []
    checked = 0
    agree_exact = 0
    disagree_exact = []
    for name in O.M91.BOARDS:
        levels, point_levels = O.M91.M65.board_complexes(name)
        for side, level_list in (("delta", levels), ("M", point_levels)):
            for label, gens, _order in roster_for(name):
                key = (name, side, label)
                if key not in index:
                    continue
                record = O.M91.B.blocks(level_list, gens)
                fresh = K.ORDER.analyse(record)["degrees"]
                print("[%s/%s/%s] recomputed %d degrees"
                      % (name, side, label, len(fresh)), flush=True)
                for item in fresh:
                    degree = item["degree"]
                    old = index[key].get(degree)
                    if old is None:
                        continue
                    checked += 1
                    # orders.json names round 96's ``r`` as ``hit``
                    pairs = (("rank_delta", "rank_delta"), ("r", "hit"),
                             ("coker_dim", "coker_dim"))
                    if any(old.get(stored_name) != item.get(mine)
                           for mine, stored_name in pairs):
                        moved.append({"row": list(key), "degree": degree,
                                      "old": {name: old.get(name)
                                              for _mine, name in pairs},
                                      "new": {name: item.get(mine)
                                              for mine, name in pairs}})
                    known, degrees_93 = exact.get(key, (False, {}))
                    reference = degrees_93.get(degree)
                    if reference is not None and known:
                        # round 93 stores the *order*; the formula predicts v_2 of it.
                        # ``actual_two_exponent`` is the exponent of the 2-part (the largest
                        # v_2 of an invariant factor), which is a different number: for
                        # (Z/2)^4 the order gives 4 and the exponent gives 1.  Comparing the
                        # formula against the exponent was this script's first mistake.
                        if item["predicted"] == two_valuation(reference.get("actual_order")):
                            agree_exact += 1
                        else:
                            disagree_exact.append({"row": list(key), "degree": degree,
                                                   "predicted": item["predicted"],
                                                   "stored": reference.get(
                                                       "actual_two_exponent")})
    payload = {"degrees_checked": checked, "moved": moved,
               "moved_count": len(moved), "exact_agree": agree_exact,
               "exact_checked": agree_exact + len(disagree_exact),
               "exact_disagree": disagree_exact}
    with open(os.path.join(HERE, "output", "regress96.json"), "w") as handle:
        json.dump(payload, handle, indent=1)
    print(json.dumps({key: payload[key] for key in
                      ("degrees_checked", "moved_count", "exact_agree", "exact_checked")}))
    for entry in moved[:12]:
        print("MOVED", entry)
    for entry in disagree_exact[:12]:
        print("EXACT", entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
