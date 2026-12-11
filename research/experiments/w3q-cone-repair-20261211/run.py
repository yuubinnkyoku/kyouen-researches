"""Round 93 driver: the cone sequence, repaired, over every row that has dead orbits.

Round 92 could only reach rows with at most 260 live cells in total, which excluded both
``H(3,4)`` Sylow-2 rows -- the two rows round 89 had to skip for size, and therefore the
only rows where a new integral answer was still owed.  This driver budgets the *largest
single degree* instead, because that is what sets the Smith form's cost, and reaches all
sixteen rows with dead orbits.

Gates, in the order they run:

    L      the computed invariants of H_*(L) against round 89's stored ``live_homology``
    D      dim H_*(D; F_2) against round 91's stored ``dead_homology``
    f2     the long exact sequence's dim H_*(C_H; F_2) against round 91's stored value,
           which round 91 obtained from round 88's independent bit-based engine
    chain  rank d_k + rank d_(k+1) <= dim C_k on every degree

and only then the four consequences of the cone sequence, plus the splitting criterion.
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

import certify as C  # noqa: E402
import cone2 as K  # noqa: E402

CELL_BUDGET = 520
CHECK_LIMIT = 60
# a debugging convenience only: the published artifact is the full run
BOARD_FILTER = [name for name in os.environ.get("ROUND93_BOARDS", "").split(",") if name]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def digest_of(value):
    payload = json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(payload).hexdigest()


def chain_rank_gate(record):
    """``rank d_k + rank d_(k+1) <= dim C_k`` over ``F_2``, degree by degree.

    The cheap exact invariant of any claimed complex.  Round 92's audit recommended it, but
    nothing implemented it until now: a gate that is only described is not a gate.
    """
    live, dead = record["live_counts"], record["dead_counts"]
    degrees = len(live)
    ranks = [0] * degrees
    for degree in range(1, degrees):
        columns = []
        for column in record["A"][degree]:
            columns.append(sum(1 << row for row, value in column.items() if value % 2))
        for column in (record["C"].get(degree) or []):
            columns.append(sum(1 << row for row, value in column.items() if value % 2))
        ranks[degree] = C.span_rank(columns)
    bad = 0
    for degree in range(degrees):
        above = ranks[degree + 1] if degree + 1 < degrees else 0
        if ranks[degree] + above > live[degree] + dead[degree]:
            bad += 1
    return bad


def torsion_order(values):
    product = 1
    for value in values:
        product *= value
    return product


def odd_part(values):
    out = []
    for value in values:
        while value % 2 == 0:
            value //= 2
        if value > 1:
            out.append(value)
    return sorted(out)


def compare(label, prediction, exact, live_stored, dead_stored, f2_stored):
    """Per-row comparison: the gates first, then the four consequences and the criterion."""
    tests = {"live": [], "dead": [], "f2": [], "rank": [], "order": [], "odd": [],
             "bound": [], "no_four": []}
    degrees = []
    for row in prediction:
        degree = row["degree"]
        actual = next((item for item in exact if item[0] == degree), None)
        stored = next((item for item in live_stored if item[0] == degree), None)
        item = {"degree": degree,
                "predicted_rank": row["rank"],
                "predicted_order": row["torsion_order"],
                "predicted_exponent_bound": row["exponent_bound"],
                "coker_dimension": row["coker_dimension"],
                "kernel_order": row["kernel_order"],
                "hit": row["hit"],
                "delta_rank": row["delta_rank"],
                "delta_rank_mod2": row["delta_rank_mod2"],
                "coker_dimension_mod2": row["coker_dimension_mod2"],
                "dead_dimension": row["dead_dimension"],
                "live_f2_dimension": row["live_f2_dimension"],
                "live_torsion": sorted(row["live_torsion"]),
                "live_splits": row["live_splits"],
                "four_torsion_forbidden": row["four_torsion_forbidden"]}
        if stored is not None:
            tests["live"].append(stored[1] == row["rank"] and
                                 sorted(stored[2]) == sorted(row["live_torsion"]))
        if dead_stored is not None and degree < len(dead_stored):
            tests["dead"].append(row["dead_dimension"] == dead_stored[degree])
        if f2_stored is not None and degree < len(f2_stored):
            predicted = row["predicted_f2"]
            item["predicted_f2"] = predicted
            item["stored_f2"] = f2_stored[degree]
            tests["f2"].append(predicted == f2_stored[degree])
        if actual is not None:
            torsion = sorted(actual[2])
            exponent = 0
            for value in torsion:
                count = 0
                while value % 2 == 0:
                    value //= 2
                    count += 1
                exponent = max(exponent, count)
            item["actual_rank"] = actual[1]
            item["actual_torsion"] = torsion
            item["actual_order"] = torsion_order(torsion)
            item["actual_two_exponent"] = exponent
            item["actual_four_count"] = sum(1 for value in torsion if value % 4 == 0)
            tests["rank"].append(row["rank"] == actual[1])
            tests["order"].append(row["torsion_order"] == item["actual_order"])
            tests["odd"].append(odd_part(torsion) == odd_part(row["live_torsion"]))
            tests["bound"].append(exponent <= row["exponent_bound"])
            if row["four_torsion_forbidden"]:
                # P5's testable shadow.  P6 itself is not separately testable from order and
                # invariant-factor data, so no separate key is reported for it.
                tests["no_four"].append(item["actual_four_count"] == 0)
        degrees.append(item)
    return {"subgroup": label, "degrees": degrees,
            **{key + "_matches": sum(values) for key, values in tests.items()},
            **{key + "_tests": len(values) for key, values in tests.items()}}


def main():
    started = time.time()
    module91 = load("round91_cone", os.path.join(R91, "run.py"))
    with open(os.path.join(R91, "output", "cone.json")) as handle:
        cone = json.load(handle)
    with open(os.path.join(R89, "output", "integral.json")) as handle:
        integral = json.load(handle)
    boards = {}
    for name in module91.BOARDS:
        if BOARD_FILTER and name not in BOARD_FILTER:
            continue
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
                           module91.T.generators_for(found["elements"], n), found["order"]))
        entry = {"board": name, "sides": {}}
        for side, level_list in (("delta", levels), ("M", point_levels)):
            stored_rows = {row["subgroup"]: row
                           for row in integral["boards"][name]["sides"][side]["rows"]}
            cone_rows = {row["subgroup"]: row
                         for row in cone["boards"][name]["sides"][side]["rows"]}
            rows = []
            for label, gens, sub_order in roster:
                clock = time.time()
                record = module91.B.blocks(level_list, gens)
                build_seconds = round(time.time() - clock, 1)
                if not any(record["dead_counts"]):
                    rows.append({"subgroup": label, "order": sub_order,
                                 "vacuous": "no dead orbits: D = 0, so the cone is a sum"})
                    continue
                widest = max(record["live_counts"])
                if widest > CELL_BUDGET:
                    rows.append({"subgroup": label, "order": sub_order,
                                 "skipped": "widest live degree %d > %d" % (widest, CELL_BUDGET)})
                    continue
                clock = time.time()
                print("   %s/%s/%s widest=%d build=%.1fs" % (name, side, label, widest,
                                                             build_seconds), flush=True)
                prediction = K.predict(record, CHECK_LIMIT)
                stored = stored_rows.get(label, {})
                cone_row = cone_rows.get(label, {})
                exact = stored.get("integral_homology")
                item = compare(label, prediction, exact or [],
                               stored.get("live_homology") or [],
                               cone_row.get("dead_homology"),
                               cone_row.get("stored_f2"))
                item["order"] = sub_order
                item["chain_rank_violations"] = chain_rank_gate(record)
                item["widest_live_degree"] = widest
                item["dead_orbits"] = sum(record["dead_counts"])
                item["elapsed_seconds"] = round(time.time() - clock, 1)
                item["build_seconds"] = build_seconds
                item["integral_known"] = exact is not None
                rows.append(item)
            entry["sides"][side] = {"rows": rows}
        boards[name] = entry
        print("-- %s %.1fs" % (name, time.time() - started), flush=True)

    every = [row for entry in boards.values() for side in entry["sides"].values()
             for row in side["rows"]]
    known = [row for row in every if "degrees" in row]
    with_integral = [row for row in known if row["integral_known"]]
    aggregate = {
        "rows": len(every),
        "rows_with_dead_orbits": sum(1 for row in every if "dead_orbits" in row),
        "rows_vacuous": sum(1 for row in every if "vacuous" in row),
        "rows_skipped": sum(1 for row in every if "skipped" in row),
        "rows_integral_known": len(with_integral),
        "degrees": sum(len(row["degrees"]) for row in known),
        "degrees_with_integral": sum(len(row["degrees"]) for row in with_integral),
    }
    for key in ("live", "dead", "f2", "rank", "order", "odd", "bound", "no_four"):
        aggregate[key + "_matches"] = sum(row[key + "_matches"] for row in known)
        aggregate[key + "_tests"] = sum(row[key + "_tests"] for row in known)
    census = []
    for entry in boards.values():
        for side_name, side in entry["sides"].items():
            for row in side["rows"]:
                if "degrees" not in row:
                    continue
                for item in row["degrees"]:
                    if "actual_four_count" in item and item["actual_four_count"]:
                        census.append({"board": entry["board"], "side": side_name,
                                       "subgroup": row["subgroup"],
                                       "degree": item["degree"],
                                       "four_count": item["actual_four_count"],
                                       "torsion": item["actual_torsion"],
                                       "live_torsion": item["live_torsion"],
                                       "live_splits": item["live_splits"]})
    aggregate["degrees_with_four_torsion"] = len(census)
    aggregate["chain_rank_violations"] = sum(row.get("chain_rank_violations", 0) for row in known)
    aggregate["degrees_where_live_splits"] = sum(
        1 for row in with_integral for item in row["degrees"] if item["live_splits"])
    payload = {"round": 93,
               "what": "cone sequence with certified integer algebra and F_2 dead blocks",
               "boards": boards, "aggregate": aggregate, "census": census}
    payload["digest"] = digest_of(payload)
    payload["elapsed_seconds"] = round(time.time() - started, 1)
    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    with open(os.path.join(HERE, "output", "repair.json"), "w") as handle:
        json.dump(payload, handle, indent=1, sort_keys=True)
    print(json.dumps(aggregate, indent=1, sort_keys=True))
    print("census rows", len(census))
    print("digest", payload["digest"], "%.1fs" % payload["elapsed_seconds"])


if __name__ == "__main__":
    main()
