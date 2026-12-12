"""Round 98 driver: the extension class in every degree of every row.

One gate, on data this module does not produce:

  splitting gate -- ``kappa_k = 0`` must agree with round 97's exact type being elementary.
                    Round 97 decided that from a Smith form of the modulus complex in a
                    three-degree window; ``kappa`` decides it from ``A_(k+1)`` and mod-2
                    linear algebra in the dead coordinates.  Different objects, different
                    code, and the comparison covers every degree where the hypothesis holds.

and one consistency check on the claim that ``kappa`` is really the obstruction to order 4:

  excess check   -- every degree with ``kappa_k != 0`` must have a 2-part with an invariant
                    factor at least 4 in round 97's stored type.  This cannot fail if the
                    module is right; it is recorded because it is the direction that a
                    wrong cokernel or a transposed index would break.

Degrees where ``ker delta_k`` itself has a generator of order divisible by 4 are reported as
``beyond``: the class defined on 2-torsion cannot decide the type there, and the module says
so instead of guessing.
"""

import hashlib
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
EXPERIMENTS = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(EXPERIMENTS, "w3q-type-obstruction-20261211"))
sys.path.insert(0, HERE)

import obstruct as O  # noqa: E402
import klass as K  # noqa: E402

OUTPUT = os.path.join(HERE, "output", "extension.json")
ROUND97 = os.path.join(EXPERIMENTS, "w3q-torsion-type-20261211", "output", "types.json")


def load_json(path):
    with open(path) as handle:
        return json.load(handle)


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
    started = time.time()
    stored = load_json(ROUND97)
    by_row = {}
    for row in stored["rows"]:
        key = (row["board"], row["side"], row.get("subgroup"))
        by_row[key] = {item["degree"]: item for item in row.get("degrees", [])}
    gates = {"degrees": 0, "decided": 0, "agree": 0, "disagree": [],
             "excess_checked": 0, "excess_ok": 0, "beyond": 0, "trivial": 0,
             "nonzero_degrees": 0, "rows": 0}
    rows = []
    for name in O.M91.BOARDS:
        levels, point_levels = O.M91.M65.board_complexes(name)
        for side, level_list in (("delta", levels), ("M", point_levels)):
            for label, gens, sub_order in roster_for(name):
                key = (name, side, label)
                expected = by_row.get(key)
                if expected is None:
                    continue
                clock = time.time()
                record = O.M91.B.blocks(level_list, gens)
                degrees = len(record["live_counts"])
                print("[%s/%s/%s] built %.1fs degrees %d"
                      % (name, side, label, time.time() - clock, degrees), flush=True)
                collected = []
                for k in range(degrees):
                    data = K.extension_class(record, k)
                    gates["degrees"] += 1
                    if data["status"] == "beyond":
                        gates["beyond"] += 1
                    elif data["status"] == "trivial":
                        gates["trivial"] += 1
                    if data["kappa_rank"]:
                        gates["nonzero_degrees"] += 1
                    reference = expected.get(k)
                    agreement = None
                    if data["status"] in ("ok", "trivial") and reference is not None:
                        gates["decided"] += 1
                        agreement = (data["kappa_rank"] == 0) == bool(reference["elementary"])
                        if agreement:
                            gates["agree"] += 1
                        else:
                            gates["disagree"].append([name, side, label, k,
                                                      data["kappa_rank"],
                                                      reference["two_part"]])
                        gates["excess_checked"] += 1
                        if data["kappa_rank"] == 0 or any(v > 2 for v in
                                                          reference["two_part"]):
                            gates["excess_ok"] += 1
                    data["reference_elementary"] = None if reference is None else \
                        reference["elementary"]
                    data["reference_two_part"] = None if reference is None else \
                        reference["two_part"]
                    data["agrees"] = agreement
                    collected.append(data)
                rows.append({"board": name, "side": side, "subgroup": label,
                             "order": sub_order, "degrees": collected})
                gates["rows"] += 1
    digest = hashlib.sha256(json.dumps(rows, sort_keys=True).encode()).hexdigest()[:8]
    payload = {"round": 98, "elapsed_seconds": round(time.time() - started, 1),
               "digest": digest, "gates": gates, "rows": rows}
    with open(OUTPUT, "w") as handle:
        json.dump(payload, handle, indent=1)
    print("gates %s" % json.dumps(gates), flush=True)
    print("digest %s elapsed %.0fs" % (digest, payload["elapsed_seconds"]), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
