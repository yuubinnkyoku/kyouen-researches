"""Artifact-level checks for round 89.

Every check here recomputes a number from the stored vectors rather than trusting a
boolean the driver wrote.  That matters because the round's headline is a comparison
between two homology vectors, and a literal ``odd_parts_agree: true`` would be exactly
the vacuous gate round 88 was audited for.

Run ``python verify.py --check``.
"""

import argparse
import hashlib
import json
import os
import sys

import integral as I

HERE = os.path.dirname(os.path.abspath(__file__))
ARTIFACT = os.path.join(HERE, "output", "integral.json")
ODD = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)


def odd_part(rows):
    out = {}
    for degree, _free, factors in rows:
        per_prime = {}
        for prime in ODD:
            counts = I.prime_primary(factors, prime)
            if counts:
                per_prime[str(prime)] = counts
        if per_prime:
            out[str(degree)] = per_prime
    return out


def stringy(value):
    """Normalise dict keys the way a JSON round trip does, so comparisons are honest."""
    if isinstance(value, dict):
        return {str(key): stringy(item) for key, item in value.items()}
    if isinstance(value, list):
        return [stringy(item) for item in value]
    return value


def timing_free(value):
    if isinstance(value, dict):
        return {key: timing_free(item) for key, item in value.items()
                if key not in ("elapsed_seconds", "digest")}
    if isinstance(value, list):
        return [timing_free(item) for item in value]
    return value


def rows_of(artifact):
    return [row for board in artifact["boards"].values()
            for side in board["sides"].values() for row in side["rows"]]


def check(artifact):
    problems = []
    rows = rows_of(artifact)
    aggregate = artifact["aggregate"]
    if len(rows) != aggregate["rows"]:
        problems.append("row count %r vs %r" % (len(rows), aggregate["rows"]))
    routes = [row["route"] for row in rows]
    counted = (aggregate["rows_computed_exactly"]
               + aggregate["rows_by_dead_free_identity"] + aggregate["rows_skipped"])
    if counted != len(rows):
        problems.append("route counts sum to %r, not %r" % (counted, len(rows)))
    for row in rows:
        label = "%s/%s" % (row["subgroup"], row["order"])
        for key, value in row["relations"].items():
            if value:
                problems.append("%s: relation %s is %r" % (label, key, value))
        if row["betti_f2_integral"] != row["betti_f2_stored"]:
            problems.append("%s: mod-2 Betti numbers differ from round 88" % label)
        if row["route"] == "identity dead-free":
            # the identity C_H = L is only legitimate when there is no dead orbit
            if any(row["dead_counts"]):
                problems.append("%s: used the dead-free identity with dead orbits" % label)
            if row["integral_homology"] != row["live_homology"]:
                problems.append("%s: identity row does not equal H_*(L)" % label)
        if row["integral_homology"] is None:
            continue
        homology = row["integral_homology"]
        if [entry[1] for entry in homology] != [e[1] for e in row["live_homology"]]:
            problems.append("%s: free ranks differ from H_*(L)" % label)
        if stringy(odd_part(homology)) != stringy(odd_part(row["live_homology"])):
            problems.append("%s: odd-primary parts differ from H_*(L)" % label)
        if stringy(row["odd_torsion"]) != stringy(odd_part(homology)):
            problems.append("%s: stored odd part is not the recomputed one" % label)
        prediction = I.uct_prediction(homology)
        defect = [a - b for a, b in zip(row["betti_f2_integral"], prediction)]
        if defect != row["uct_defect"]:
            problems.append("%s: uct_defect is not the recomputed one" % label)
        if len(homology) != len(row["chain_ranks"]):
            problems.append("%s: homology has the wrong number of degrees" % label)
    recomputed = {
        "rows": len(rows),
        "odd_parts_agree": sum(1 for row in rows if row["integral_homology"] is not None
                               and odd_part(row["integral_homology"])
                               == odd_part(row["live_homology"])),
        "ranks_agree": sum(1 for row in rows if row["integral_homology"] is not None
                           and [e[1] for e in row["integral_homology"]]
                           == [e[1] for e in row["live_homology"]]),
        "mod2_agree": sum(1 for row in rows
                          if row["betti_f2_integral"] == row["betti_f2_stored"]),
        "odd_parts_agree_computed": sum(
            1 for row in rows if row["integral_homology"] is not None
            and row["route"] == "computed"
            and stringy(odd_part(row["integral_homology"]))
            == stringy(odd_part(row["live_homology"]))),
        "odd_parts_agree_by_identity": sum(
            1 for row in rows if row["integral_homology"] is not None
            and row["route"] != "computed"),
        "ranks_agree_computed": sum(
            1 for row in rows if row["integral_homology"] is not None
            and row["route"] == "computed"
            and [e[1] for e in row["integral_homology"]]
            == [e[1] for e in row["live_homology"]]),
        "rows_with_meaningful_gates": sum(
            1 for row in rows if row["integral_homology"] is not None
            and row["route"] == "computed"),
        "rows_with_odd_torsion_in_C_H": sum(
            1 for row in rows if row["integral_homology"] is not None
            and odd_part(row["integral_homology"])),
        "rows_computed_exactly": sum(1 for row in routes if row == "computed"),
        "rows_by_dead_free_identity": sum(
            1 for row in routes if row == "identity dead-free"),
        "rows_skipped": sum(1 for row in routes if row == "skipped too large"),
        "rows_with_dead_orbits": sum(1 for row in rows if any(row["dead_counts"])),
        "dead_orbits_total": sum(sum(row["dead_counts"]) for row in rows),
        "live_orbits_total": sum(sum(row["live_counts"]) for row in rows),
        "rows_with_torsion_in_C_H": sum(
            1 for row in rows if row["integral_homology"] is not None
            and any(entry[2] for entry in row["integral_homology"])),
        "rows_with_two_torsion_in_C_H": sum(
            1 for row in rows if row["integral_homology"] is not None
            and any(value % 2 == 0 for entry in row["integral_homology"]
                    for value in entry[2])),
        "rows_where_integral_equals_live": sum(
            1 for row in rows if row["integral_homology"] is not None
            and row["integral_homology"] == row["live_homology"]),
        "rows_where_integral_equals_invariant": sum(
            1 for row in rows if row["integral_homology"] is not None
            and row["integral_homology"] == row["invariant_homology"]),
        "uct_nonzero_rows": sum(
            1 for row in rows if row["integral_homology"] is not None
            and any(value for value in row["uct_defect"])),
        "largest_uct_defect": max([abs(value) for row in rows
                                   if row["integral_homology"] is not None
                                   for value in row["uct_defect"]] or [0]),
        "rows_permutation_checked": sum(
            1 for row in rows if row["permutation_checked"]),
        "calibrations": sum(
            1 for board in artifact["boards"].values()
            for side in board["sides"].values()
            if side["calibration"].get("matches_round84")),
        "odd_parts_agree_with_dead_orbits": sum(
            1 for row in rows if row["integral_homology"] is not None
            and row["route"] == "computed" and any(row["dead_counts"])
            and stringy(odd_part(row["integral_homology"]))
            == stringy(odd_part(row["live_homology"]))),
        "rows_computed_with_dead_orbits": sum(
            1 for row in rows if row["integral_homology"] is not None
            and row["route"] == "computed" and any(row["dead_counts"])),
    }
    missing = set(aggregate) - set(recomputed)
    if missing:
        problems.append("aggregate keys never recomputed: %r" % (sorted(missing),))
    for key, value in recomputed.items():
        if key not in aggregate:
            problems.append("recomputed key %r is absent from the artifact" % (key,))
        elif aggregate[key] != value:
            problems.append("aggregate %r is %r, recomputed %r"
                            % (key, aggregate[key], value))
    digest = hashlib.sha256(json.dumps(timing_free(artifact), sort_keys=True,
                                       default=str).encode()).hexdigest()
    if digest != artifact["digest"]:
        problems.append("digest %r does not reproduce, got %r"
                        % (artifact["digest"], digest))
    return problems, recomputed


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--path", default=ARTIFACT)
    args = parser.parse_args()
    with open(args.path) as handle:
        artifact = json.load(handle)
    problems, recomputed = check(artifact)
    print("digest", artifact["digest"])
    for key in sorted(recomputed):
        print("  %-32s %s" % (key, recomputed[key]))
    if problems:
        print("PROBLEMS")
        for problem in problems:
            print("  -", problem)
        return 1
    print("no problems")
    return 0


if __name__ == "__main__":
    sys.exit(main())
