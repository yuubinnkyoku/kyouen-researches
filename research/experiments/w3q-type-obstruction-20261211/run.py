"""Round 94 driver: the census that says which questions the cone sequence cannot answer.

The round has one negative theorem, one positive theorem, and one decision procedure:

    A  no coefficient technique can recover the integral type of H_*(C_H), because C_H is
       not a complex of free groups; the census measures the failure degree by degree
    B  when H_k(L)'s 2-primary part is elementary, order 4 in H_k(C_H) is created by the
       snake extension and is a proof that it does not split
    S  the chain-level splitting of 0 -> D -> C_H -> L -> 0 is a linear system over F_2,
       so it can simply be decided on every row small enough to hold it

Every input is recomputed before it is used: the records are rebuilt from the boards, the
mod-2 Betti numbers are recomputed from the rebuilt records and gated against round 91's
independent bit engine, and the integral answers are taken from round 93's artifact, which
gated them against round 89 on 90 of 90 degrees.
"""

import hashlib
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import obstruct as O  # noqa: E402

OUTPUT = os.path.join(HERE, "output", "obstruction.json")
R93 = os.path.join(O.EXP, "w3q-cone-repair-20261211")
UNKNOWN_BUDGET = O.UNKNOWN_BUDGET
BOARD_FILTER = [name for name in os.environ.get("ROUND94_BOARDS", "").split(",") if name]


def stored_rows():
    with open(os.path.join(R93, "output", "repair.json")) as handle:
        return json.load(handle)


def stored_dead():
    """Round 91's own ``dim H_*(D; F_2)``, the gate on the dead side of every row."""
    path = os.path.join(O.EXP, "w3q-cylinder-les-20261211", "output", "cone.json")
    with open(path) as handle:
        cone = json.load(handle)
    return {(name, side, row["subgroup"]): row.get("dead_homology")
            for name, board in cone["boards"].items()
            for side, entry in board["sides"].items()
            for row in entry["rows"]}


def classify(census, split_verdict):
    """Theorem B's two labels, applied to the census of one row."""
    created = [entry["degree"] for entry in census if O.extension_created(entry)]
    inherited = [entry["degree"] for entry in census if O.inherited_four(entry)]
    return {
        "extension_created_degrees": created,
        "inherited_degrees": inherited,
        # a row that has any degree of the first kind cannot split as a complex,
        # because splitting would make H_*(C_H) = H_*(L) (+) H_*(D) with both ends
        # free of order 4 at that degree
        "split_forbidden": bool(created),
        "split_verdict": split_verdict,
    }


def main():
    started = time.time()
    source = stored_rows()
    published_dead_map = stored_dead()
    boards = {}
    record_rows = []
    census_all = []
    split_all = {}
    gates = {"f2_matches": 0, "f2_tests": 0, "dead_matches": 0, "dead_tests": 0,
             "split_direct_sum_matches": 0, "split_direct_sum_tests": 0,
             "theorem_b_matches": 0, "theorem_b_tests": 0}
    for name in O.M91.BOARDS:
        if BOARD_FILTER and name not in BOARD_FILTER:
            continue
        group = O.M91.C82.board_group(name)
        elements, n = group["elements"], group["n"]
        levels, point_levels = O.M91.M65.board_complexes(name)
        order = len(elements)
        roster = [("G", O.M91.C82.generators_for(elements, n), order)]
        for prime in O.M91.PRIMES:
            if order % prime:
                continue
            found = O.M91.T.sylow_subgroup(elements, n, prime)
            roster.append(("Sylow%d" % prime,
                           O.M91.T.generators_for(found["elements"], n), found["order"]))
        entry = {"board": name, "sides": {}}
        for side, level_list in (("delta", levels), ("M", point_levels)):
            rows = []
            for label, gens, sub_order in roster:
                stored = {row["subgroup"]: row
                          for row in source["boards"][name]["sides"][side]["rows"]}
                published = stored.get(label) or {}
                if "degrees" not in published:
                    continue
                clock = time.time()
                record = O.M91.B.blocks(level_list, gens)
                build_seconds = round(time.time() - clock, 1)
                live, dead = record["live_counts"], record["dead_counts"]
                count, diffs = O.INTEGRAL.chain_matrices(record)
                f2 = O.INTEGRAL.betti_f2(record)
                dead_dimensions = [0] * len(dead)
                for degree in range(len(dead)):
                    _cycles, quotient = O.CONE.dead_homology(record, degree)
                    dead_dimensions[degree] = len(quotient)
                published_dead = published_dead_map.get((name, side, label))
                if published_dead:
                    for degree, value in enumerate(dead_dimensions):
                        if degree < len(published_dead):
                            gates["dead_tests"] += 1
                            gates["dead_matches"] += int(value == published_dead[degree])
                degrees = {item["degree"]: item for item in published["degrees"]}
                exact, live_torsion = {}, {}
                for degree, item in degrees.items():
                    rank = item.get("actual_rank")
                    if rank is None:
                        continue
                    exact[degree] = [degree, rank, item.get("actual_torsion") or []]
                    live_torsion[degree] = item.get("live_torsion") or []
                for degree in f2:
                    if degree in degrees and degrees[degree].get("stored_f2") is not None:
                        gates["f2_tests"] += 1
                        gates["f2_matches"] += int(f2[degree] == degrees[degree]["stored_f2"])
                census = O.census_row(exact, live_torsion, dead, f2)
                verdict, split_data = O.splits_as_complex(record, UNKNOWN_BUDGET)
                split_all["%s/%s/%s" % (name, side, label)] = dict(split_data, verdict=verdict)
                if verdict == "split":
                    for degree, item in degrees.items():
                        if item.get("actual_rank") is None:
                            continue
                        predicted = sorted([int(value) for value in live_torsion.get(degree, [])]
                                           + [2] * dead_dimensions[degree])
                        actual = sorted(int(value) for value in item.get("actual_torsion") or [])
                        gates["split_direct_sum_tests"] += 1
                        gates["split_direct_sum_matches"] += int(actual == predicted)
                labels = classify(census, verdict)
                gates["theorem_b_tests"] += 1
                gates["theorem_b_matches"] += int(
                    not (labels["split_forbidden"] and verdict == "split"))
                for item in census:
                    item["live_factors"] = live_torsion.get(item["degree"], [])
                    item["row"] = "%s/%s/%s" % (name, side, label)
                census_all.extend(census)
                row = {
                    "name": "%s/%s/%s" % (name, side, label),
                    "board": name,
                    "side": side,
                    "subgroup": label,
                    "order": sub_order,
                    "live_counts": live,
                    "dead_counts": dead,
                    "chain_counts": count,
                    "dead_dimensions": dead_dimensions,
                    "dead_degrees": O.chain_torsion_present(record),
                    "build_seconds": build_seconds,
                    **labels,
                }
                rows.append(row)
                record_rows.append(row)
                print("  %s/%s/%s dead_degrees=%s split=%s four=%s"
                      % (name, side, label, row["dead_degrees"], verdict,
                         labels["extension_created_degrees"]), flush=True)
            entry["sides"][side] = {"rows": rows}
        boards[name] = entry
        print("%s done in %.0fs" % (name, time.time() - started), flush=True)

    deviations = O.deviations(census_all)
    scope = O.obstruction_scope(record_rows)
    aggressive = [dict(name=name, **data) for name, data in split_all.items()]
    payload = {
        "round": 94,
        "what": "the cone sequence's limits, measured: no coefficient route, and the chain "
                "level splitting decided as a linear system over F_2",
        "boards": boards,
        "census": census_all,
        "split": aggressive,
        "theorem_a": {
            "statement": "C_H is not a complex of free groups; Tor_1(C_k, F_2) = C_k[2] is "
                         "nonzero exactly on the degrees with dead chains, so the coefficient "
                         "sequence is not exact and no Bockstein, Tor or universal-coefficient "
                         "formula applies",
            "scope": scope,
            "degrees_with_integral_answer": len(census_all),
            "degrees_where_uct_fails": len(deviations),
            "deviation_min": min([entry["deviation"] for entry in deviations] or [0]),
            "deviation_max": max([entry["deviation"] for entry in deviations] or [0]),
            "positive_deviation_degrees": sum(1 for entry in deviations
                                              if entry["deviation"] > 0),
            "negative_deviation_degrees": sum(1 for entry in deviations
                                              if entry["deviation"] < 0),
        },
        "theorem_b": {
            "statement": "if H_k(L)'s 2-primary part is elementary then H_k(C_H) is elementary "
                         "exactly when the snake sequence splits, so every element of order 4 "
                         "in such a degree is created by the extension",
            "extension_created": [dict(row=entry["row"], degree=entry["degree"],
                                       factors=entry["factors"], live=entry["live_factors"])
                                  for entry in census_all if O.extension_created(entry)],
            "inherited": [dict(row=entry["row"], degree=entry["degree"],
                               factors=entry["factors"], live=entry["live_factors"])
                          for entry in census_all if O.inherited_four(entry)],
        },
        "aggregate": {
            "rows": len(record_rows),
            "degrees_censused": len(census_all),
            "split_rows": sum(1 for data in split_all.values() if data["verdict"] == "split"),
            "not_split_rows": sum(1 for data in split_all.values()
                                  if data["verdict"] == "not_split"),
            "over_budget_rows": sum(1 for data in split_all.values()
                                    if data["verdict"] == "over"),
            **gates,
        },
        "elapsed_seconds": round(time.time() - started, 1),
    }
    bare = json.loads(json.dumps(payload))
    bare.pop("elapsed_seconds", None)
    for entry in bare["boards"].values():
        for side in entry["sides"].values():
            for row in side["rows"]:
                row.pop("build_seconds", None)
    payload["digest"] = hashlib.sha256(
        json.dumps(bare, sort_keys=True).encode("utf-8")).hexdigest()
    with open(OUTPUT, "w") as handle:
        json.dump(payload, handle, indent=1, sort_keys=True)
    print("wrote %s in %.0fs" % (OUTPUT, time.time() - started))
    print("aggregate:", json.dumps(payload["aggregate"]))


if __name__ == "__main__":
    main()
