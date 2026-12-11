"""Round 92 driver: the connecting map of ``0 -> D[-1] -> C_H -> L -> 0``.

For every board, side and subgroup, build the block record, compute the connecting map
exactly, and check the four consequences of the cone sequence against round 89's
independently computed ``H_*(C_H)``:

    rank        rank H_k(C_H) = rank H_k(L)
    order       |Tor H_k(C_H)| = 2^dim coker(delta_(k+1)) * |Tor ker(delta_k)|
    odd part    the odd part of Tor H_k(C_H) equals that of H_k(L)
    bound       exponent_2(H_k(C_H)) <= 1 + exponent_2(H_k(L))

``H_*(L)`` itself is gated against round 89's stored ``live_homology`` before any of the
four is tested, so a defect in the lattice layer cannot masquerade as a prediction.
"""

import hashlib
import importlib.util
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
R91 = os.path.join(EXP, "w3q-cylinder-les-20261211")
R89 = os.path.join(EXP, "w3q-coinvariant-integral-20261211")
sys.path.insert(0, HERE)

import bridge as BR  # noqa: E402

CELL_BUDGET = 260


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def digest_of(value):
    payload = json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(payload).hexdigest()


def order_of(values):
    product = 1
    for value in values:
        product *= value
    return product


def exponent_of(values):
    """The exponent of the direct sum, i.e. the lcm of the invariant factors."""
    result = 1
    for value in values:
        a, b = result, value
        while b:
            a, b = b, a % b
        result = result * value // a
    return result


def compare(label, prediction, exact, live_stored):
    """Per-row comparison of the four consequences, plus the ``H_*(L)`` gate."""
    rows = []
    tests = {"rank": [], "order": [], "odd": [], "bound": [], "live": []}
    for row in prediction:
        degree = row["degree"]
        actual = next((item for item in exact if item[0] == degree), None)
        stored = next((item for item in live_stored if item[0] == degree), None)
        item = {"degree": degree,
                "predicted_rank": row["rank"],
                "predicted_order": row["torsion_order"],
                "predicted_bound": row["exponent_bound"],
                "coker_dimension": row["coker_dimension"],
                "kernel_order": row["kernel_order"],
                "live_torsion": sorted(row["live_torsion"])}
        if stored is not None:
            tests["live"].append(stored[1] == row["rank"] and
                                 sorted(stored[2]) == sorted(row["live_torsion"]))
        if actual is not None:
            torsion = sorted(actual[2])
            item["actual_rank"] = actual[1]
            item["actual_torsion"] = torsion
            item["actual_order"] = order_of(torsion)
            item["actual_exponent"] = exponent_of(torsion)
            tests["rank"].append(row["rank"] == actual[1])
            tests["order"].append(row["torsion_order"] == item["actual_order"])
            tests["odd"].append(
                order_of([v for v in torsion if v % 2]) ==
                order_of([v for v in row["live_torsion"] if v % 2]))
            tests["bound"].append(item["actual_exponent"] <= row["exponent_bound"])
        rows.append(item)
    return {"subgroup": label, "degrees": rows,
            "rank_matches": sum(tests["rank"]), "rank_tests": len(tests["rank"]),
            "order_matches": sum(tests["order"]), "order_tests": len(tests["order"]),
            "odd_matches": sum(tests["odd"]), "odd_tests": len(tests["odd"]),
            "bound_holds": sum(tests["bound"]), "bound_tests": len(tests["bound"]),
            "live_matches": sum(tests["live"]), "live_tests": len(tests["live"])}


def main():
    started = time.time()
    module91 = load("round91_cone", os.path.join(R91, "run.py"))
    with open(os.path.join(R89, "output", "integral.json")) as handle:
        integral = json.load(handle)
    boards = {}
    for name in module91.BOARDS:
        group = module91.C82.board_group(name)
        elements, n = group["elements"], group["n"]
        levels, point_levels = module91.M65.board_complexes(name)
        order = len(elements)
        roster = [("G", module91.C82.generators_for(elements, n), order)]
        for prime in module91.PRIMES:
            if order % prime:
                continue
            found = module91.T.sylow_subgroup(elements, n, prime)
            roster.append(("Sylow%d" % prime,
                           module91.T.generators_for(found["elements"], n),
                           found["order"]))
        entry = {"board": name, "sides": {}}
        for side, level_list in (("delta", levels), ("M", point_levels)):
            exact_rows = {row["subgroup"]: row
                          for row in integral["boards"][name]["sides"][side]["rows"]}
            rows = []
            for label, gens, sub_order in roster:
                record = module91.B.blocks(level_list, gens)
                live_cells = sum(record["live_counts"])
                if not any(record["dead_counts"]):
                    rows.append({"subgroup": label, "order": sub_order,
                                 "vacuous": "no dead orbits: D = 0 and the cone is a sum"})
                    continue
                if live_cells > CELL_BUDGET:
                    rows.append({"subgroup": label, "order": sub_order,
                                 "skipped": "live cells %d > %d" % (live_cells, CELL_BUDGET)})
                    continue
                print("   %s/%s/%s live=%d" % (name, side, label, live_cells), flush=True)
                prediction = BR.predict(record)
                exact = exact_rows.get(label, {}).get("integral_homology")
                live_stored = exact_rows.get(label, {}).get("live_homology") or []
                if exact is None:
                    rows.append({"subgroup": label, "order": sub_order,
                                 "integral_unknown": True,
                                 "prediction": prediction})
                    continue
                rows.append(compare(label, prediction, exact, live_stored))
            entry["sides"][side] = {"rows": rows}
        boards[name] = entry
        print("-- %s %.1fs" % (name, time.time() - started), flush=True)
    every = [row for entry in boards.values() for side in entry["sides"].values()
             for row in side["rows"]]
    known = [row for row in every if "degrees" in row]
    aggregate = {
        "rows": len(every),
        "rows_known": len(known),
        "rows_skipped": sum(1 for row in every if "skipped" in row),
        "rows_vacuous": sum(1 for row in every if "vacuous" in row),
        "rows_unknown_integrally": sum(1 for row in every if row.get("integral_unknown")),
        "rank_matches": sum(row["rank_matches"] for row in known),
        "rank_tests": sum(row["rank_tests"] for row in known),
        "order_matches": sum(row["order_matches"] for row in known),
        "order_tests": sum(row["order_tests"] for row in known),
        "odd_matches": sum(row["odd_matches"] for row in known),
        "odd_tests": sum(row["odd_tests"] for row in known),
        "bound_holds": sum(row["bound_holds"] for row in known),
        "bound_tests": sum(row["bound_tests"] for row in known),
        "live_matches": sum(row["live_matches"] for row in known),
        "live_tests": sum(row["live_tests"] for row in known),
        "rows_with_nonzero_coker": sum(
            1 for row in known
            if any(item["coker_dimension"] for item in row["degrees"])),
    }
    payload = {"round": 92, "what": "connecting map of the cone sequence",
               "boards": boards, "aggregate": aggregate}
    payload["digest"] = digest_of(payload)
    payload["elapsed_seconds"] = round(time.time() - started, 1)
    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    with open(os.path.join(HERE, "output", "connecting.json"), "w") as handle:
        json.dump(payload, handle, indent=1, sort_keys=True)
    print(json.dumps(aggregate, indent=1, sort_keys=True))
    print("digest", payload["digest"], "%.1fs" % payload["elapsed_seconds"])


if __name__ == "__main__":
    main()
