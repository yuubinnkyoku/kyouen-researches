"""Round 94 verifier: rebuild every number from the boards and the stored round-89 answers.

Nothing is read back from ``obstruction.json`` except the digest it claims, and the split
verdicts are recomputed with a second elimination that pivots on the *lowest* free variable
instead of the highest.  A verifier that shares its solver with the thing it verifies can
only ever confirm the shared bug; round 93 shipped exactly that mistake and this one is
built to avoid it.
"""

import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import obstruct as O  # noqa: E402

ARTIFACT = os.path.join(HERE, "output", "obstruction.json")
R93 = os.path.join(O.EXP, "w3q-cone-repair-20261211")
R91 = os.path.join(O.EXP, "w3q-cylinder-les-20261211")


def solvable_lowest(rows, unknowns):
    """Second implementation: pivot on the lowest free variable, not the highest.

    A row is ``coefficients << 1 | right_hand_side``.  The loop's ``else`` clause fires
    only when the coefficient part has been cleared without finding a new pivot, which is
    exactly when the row has become ``0 = rhs``.
    """
    basis = {}
    for row in rows:
        coefficients, right = row >> 1, row & 1
        if coefficients.bit_length() > unknowns:
            raise ValueError("row has a bit beyond the last variable")
        while coefficients:
            low = (coefficients & -coefficients).bit_length() - 1
            if low not in basis:
                basis[low] = (coefficients, right)
                break
            other_coefficients, other_right = basis[low]
            coefficients ^= other_coefficients
            right ^= other_right
        else:
            if right:
                return False
    return True


def main():
    with open(ARTIFACT) as handle:
        artifact = json.load(handle)
    with open(os.path.join(R93, "output", "repair.json")) as handle:
        source = json.load(handle)
    with open(os.path.join(R91, "output", "cone.json")) as handle:
        cone = json.load(handle)
    published_dead = {(name, side, row["subgroup"]): row.get("dead_homology")
                      for name, board in cone["boards"].items()
                      for side, entry in board["sides"].items()
                      for row in entry["rows"]}

    problems = []
    census_all = []
    counters = {"degrees": 0, "f2_matches": 0, "f2_tests": 0, "dead_matches": 0,
                "dead_tests": 0, "split_matches": 0, "split_tests": 0,
                "direct_sum_matches": 0, "direct_sum_tests": 0}
    verdicts = {}
    covered = []
    for name in O.M91.BOARDS:
        group = O.M91.C82.board_group(name)
        elements, n = group["elements"], group["n"]
        levels, point_levels = O.M91.M65.board_complexes(name)
        if name not in artifact["boards"]:
            problems.append("artifact is missing the board %r" % name)
            continue
        seen = set()
        for side in ("delta", "M"):
            for row in artifact["boards"][name]["sides"].get(side, {}).get("rows", []):
                seen.add(row["subgroup"])
        for label in sorted(seen):
            if label == "G":
                gens, sub_order = O.M91.C82.generators_for(elements, n), len(elements)
            else:
                prime = int(label[len("Sylow"):])
                found = O.M91.T.sylow_subgroup(elements, n, prime)
                gens, sub_order = O.M91.T.generators_for(found["elements"], n), found["order"]
            for side, level_list in (("delta", levels), ("M", point_levels)):
                # inside the side loop: appending before it used a stale ``side`` and
                # covered half the rows, which is how a 8-of-16 gate looked like 8 of 8
                covered.append((name, side, label))
                record = O.M91.B.blocks(level_list, gens)
                live, dead = record["live_counts"], record["dead_counts"]
                f2 = O.INTEGRAL.betti_f2(record)
                dead_dimensions = [len(O.CONE.dead_homology(record, degree)[1])
                                   for degree in range(len(dead))]
                stored = published_dead.get((name, side, label)) or []
                for degree, value in enumerate(dead_dimensions):
                    if degree < len(stored):
                        counters["dead_tests"] += 1
                        counters["dead_matches"] += int(value == stored[degree])
                size = O.section_size(record)
                over = size > O.UNKNOWN_BUDGET
                if not over:
                    unknowns, rows = O.section_system(record)
                    if unknowns != size:
                        problems.append("%s/%s/%s: section size %d, built %d"
                                        % (name, side, label, size, unknowns))
                    verdicts[(name, side, label)] = solvable_lowest(rows, unknowns)
                else:
                    verdicts[(name, side, label)] = "over"
                published = {row["subgroup"]: row
                             for row in source["boards"][name]["sides"][side]["rows"]}
                degrees = {item["degree"]: item
                           for item in (published.get(label) or {}).get("degrees") or []}
                exact, live_torsion = {}, {}
                for degree, item in degrees.items():
                    if item.get("actual_rank") is None:
                        continue
                    exact[degree] = [degree, item["actual_rank"], item.get("actual_torsion") or []]
                    live_torsion[degree] = item.get("live_torsion") or []
                for degree in f2:
                    if degree in degrees and degrees[degree].get("stored_f2") is not None:
                        counters["f2_tests"] += 1
                        counters["f2_matches"] += int(f2[degree] == degrees[degree]["stored_f2"])
                census = O.census_row(exact, live_torsion, dead, f2)
                for item in census:
                    item["live_factors"] = live_torsion.get(item["degree"], [])
                    item["row"] = "%s/%s/%s" % (name, side, label)
                census_all.extend(census)
                key = (name, side, label)
                if key in verdicts and verdicts[key] is True:
                    for degree, item in degrees.items():
                        if item.get("actual_rank") is None:
                            continue
                        predicted = sorted([int(value) for value in live_torsion.get(degree, [])]
                                           + [2] * dead_dimensions[degree])
                        actual = sorted(int(value) for value in item.get("actual_torsion") or [])
                        counters["direct_sum_tests"] += 1
                        counters["direct_sum_matches"] += int(actual == predicted)
    # every covered row must appear in the artifact, and its verdict must survive a second
    # elimination order; an earlier version printed the counter without ever failing on it
    published = {entry["name"]: entry["verdict"] for entry in artifact["split"]}
    for key in covered:
        name = "/".join(key)
        if name not in published:
            problems.append("artifact is missing the split verdict for %s" % name)
            continue
        counters["split_tests"] += 1
        expected = verdicts.get(key)
        claimed = published[name]
        if expected == "over":
            counters["split_matches"] += int(claimed == "over")
            continue
        if expected is None:
            problems.append("verifier could not rebuild the verdict for %s" % name)
            continue
        counters["split_matches"] += int(expected == (claimed == "split"))

    deviations = O.deviations(census_all)
    recomputed = {
        "rows": len(artifact["split"]),
        "degrees_censused": len(census_all),
        "split_rows": sum(1 for data in verdicts.values() if data is True),
        "not_split_rows": sum(1 for data in verdicts.values() if data is False),
        "over_budget_rows": sum(1 for value in verdicts.values() if value == "over"),
        "f2_matches": counters["f2_matches"], "f2_tests": counters["f2_tests"],
        "dead_matches": counters["dead_matches"], "dead_tests": counters["dead_tests"],
        "split_direct_sum_matches": counters["direct_sum_matches"],
        "split_direct_sum_tests": counters["direct_sum_tests"],
    }
    for key, value in recomputed.items():
        if artifact["aggregate"].get(key) != value:
            problems.append("aggregate %s: artifact %r, recomputed %r"
                            % (key, artifact["aggregate"].get(key), value))
    if artifact["theorem_a"]["degrees_where_uct_fails"] != len(deviations):
        problems.append("theorem_a degrees_where_uct_fails: artifact %r, recomputed %r"
                        % (artifact["theorem_a"]["degrees_where_uct_fails"], len(deviations)))
    if artifact["theorem_a"]["degrees_with_integral_answer"] != len(census_all):
        problems.append("theorem_a degrees_with_integral_answer: artifact %r, recomputed %r"
                        % (artifact["theorem_a"]["degrees_with_integral_answer"],
                           len(census_all)))
    created = sum(1 for entry in census_all if O.extension_created(entry))
    if len(artifact["theorem_b"]["extension_created"]) != created:
        problems.append("theorem_b extension_created: artifact %r, recomputed %r"
                        % (len(artifact["theorem_b"]["extension_created"]), created))
    bare = json.loads(json.dumps(artifact))
    claimed = bare.pop("digest", None)
    bare.pop("elapsed_seconds", None)
    for entry in bare["boards"].values():
        for side in entry["sides"].values():
            for row in side["rows"]:
                row.pop("build_seconds", None)
    digest = hashlib.sha256(json.dumps(bare, sort_keys=True).encode("utf-8")).hexdigest()
    if digest != claimed:
        problems.append("digest: artifact %r, recomputed %r" % (claimed, digest))

    print("degrees censused          %d" % len(census_all))
    print("uct failures              %d" % len(deviations))
    print("f2 gate                   %d / %d" % (counters["f2_matches"], counters["f2_tests"]))
    print("dead gate                 %d / %d"
          % (counters["dead_matches"], counters["dead_tests"]))
    print("split verdicts            %d / %d"
          % (counters["split_matches"], counters["split_tests"]))
    if counters["split_matches"] != counters["split_tests"]:
        problems.append("split verdicts: %d of %d agree"
                        % (counters["split_matches"], counters["split_tests"]))
    print("split direct sum          %d / %d"
          % (counters["direct_sum_matches"], counters["direct_sum_tests"]))
    print("digest                    %s" % digest)
    print("problems                  %d" % len(problems))
    for problem in problems:
        print("  " + problem)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
