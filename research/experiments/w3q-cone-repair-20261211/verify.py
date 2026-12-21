"""Round 93 verifier: recompute every published number from primitives, and fail loudly.

Nothing here reads a stored match count back.  For each row it rebuilds the block record and
then

1. recomputes the mod-2 Betti numbers of ``C_H`` directly from the four blocks, in the
   live-then-dead row layout: a *live* source column carries ``A`` in the live rows and
   ``B`` in the dead ones, a *dead* source column carries ``C`` in the live rows and ``E`` in
   the dead ones.  Getting that layout wrong is how a direct check silently disagrees with
   three independent engines;
2. recomputes ``dim H_*(L; F_2)`` from ``A`` alone and checks the universal coefficient count;
3. checks the four block relations of ``d^2 = 0`` modulo 2, and the chain-rank gate
   ``rank d_k + rank d_(k+1) <= dim C_k``;
4. checks the dimension identity the long exact sequence forces, using the *mod-2*
   connecting map:
   ``dim H_k(C_H) = (dim H_k(D) - rank delta-bar_(k+1)) + (dim H_k(L) - rank delta-bar_k)``;
5. **re-derives the four consequences itself** against round 89's stored integral homology,
   recomputes the census, and compares its own counts with the artifact's aggregate;
6. recomputes the digest.

Round 92's audit defect was a verifier that read stored booleans; round 93's audit found the
same pattern again, in this file.  Hence 5.  The exit code is nonzero when any check fails,
because a verifier that always exits 0 is a print statement.
"""

import hashlib
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
R91 = os.path.join(EXP, "w3q-cylinder-les-20261211")
R89 = os.path.join(EXP, "w3q-coinvariant-integral-20261211")
sys.path.insert(0, HERE)

import certify as C  # noqa: E402
import cone2 as K  # noqa: E402

BOARDS = ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)")
PRIMES = (2, 3, 5)


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def apply(columns, mask):
    out = 0
    rest = mask
    while rest:
        bit = rest & -rest
        out ^= columns[bit.bit_length() - 1]
        rest ^= bit
    return out


def full_columns(record, degree):
    """Columns of ``d_degree`` modulo 2, rows live-then-dead at ``degree - 1``."""
    live = record["live_counts"]
    above = live[degree - 1]
    columns = []
    for j in range(live[degree]):
        mask = 0
        for row, value in record["A"][degree][j].items():
            if value % 2:
                mask |= 1 << row
        for row, value in record["B"][degree][j].items():
            if value % 2:
                mask |= 1 << (above + row)
        columns.append(mask)
    dead = record["E"].get(degree, [])
    c_block = record["C"].get(degree) or []
    for j in range(record["dead_counts"][degree]):
        mask = 0
        if j < len(c_block):
            for row, value in c_block[j].items():
                if value % 2:
                    mask |= 1 << row
        if j < len(dead):
            for row, value in dead[j].items():
                if value % 2:
                    mask |= 1 << (above + row)
        columns.append(mask)
    return columns


def betti_full(record):
    live, dead = record["live_counts"], record["dead_counts"]
    degrees = len(live)
    ranks = [0] * degrees
    for degree in range(1, degrees):
        ranks[degree] = C.span_rank(full_columns(record, degree))
    return [live[degree] + dead[degree] - ranks[degree]
            - (ranks[degree + 1] if degree + 1 < degrees else 0)
            for degree in range(degrees)]


def betti_live(record):
    live = record["live_counts"]
    degrees = len(live)
    ranks = [0] * degrees
    for degree in range(1, degrees):
        ranks[degree] = C.span_rank(C.masks(record["A"][degree], live[degree - 1]))
    return [live[degree] - ranks[degree] - (ranks[degree + 1] if degree + 1 < degrees else 0)
            for degree in range(degrees)]


def block_relations(record):
    """Violations of the four block relations of ``d^2 = 0``, modulo 2."""
    live, dead = record["live_counts"], record["dead_counts"]
    degrees = len(live)
    out = {"A_squared": 0, "E_squared": 0, "E_B_plus_B_A": 0, "C_entries": 0}
    for degree in range(1, degrees):
        a = C.masks(record["A"][degree], live[degree - 1])
        e = C.masks(record["E"].get(degree, []), dead[degree - 1])
        b = C.masks(record["B"][degree], dead[degree - 1])
        for column in (record["C"].get(degree) or []):
            out["C_entries"] += sum(1 for value in column.values() if value % 2)
        if degree + 1 >= degrees:
            continue
        a_above = C.masks(record["A"][degree + 1], live[degree])
        e_above = C.masks(record["E"].get(degree + 1, []), dead[degree])
        b_above = C.masks(record["B"][degree + 1], dead[degree])
        for mask in a_above:
            out["A_squared"] += 1 if apply(a, mask) else 0
        for mask in e_above:
            out["E_squared"] += 1 if apply(e, mask) else 0
        for j, mask in enumerate(b_above):
            if apply(e, mask) != apply(b, a_above[j]):
                out["E_B_plus_B_A"] += 1
    return out


def chain_rank_violations(record):
    live, dead = record["live_counts"], record["dead_counts"]
    degrees = len(live)
    ranks = [0] * degrees
    for degree in range(1, degrees):
        ranks[degree] = C.span_rank(C.masks(record["A"][degree], live[degree - 1])
                                    + C.masks(record["C"].get(degree) or [], live[degree - 1]))
    bad = 0
    for degree in range(degrees):
        above = ranks[degree + 1] if degree + 1 < degrees else 0
        if ranks[degree] + above > live[degree] + dead[degree]:
            bad += 1
    return bad


def order_of(values):
    product = 1
    for value in values:
        product *= value
    return product


def odd_part(values):
    out = []
    for value in values:
        while value % 2 == 0 and value:
            value //= 2
        if value > 1:
            out.append(value)
    return sorted(out)


def two_exponent(values):
    best = 0
    for value in values:
        count = 0
        while value % 2 == 0 and value:
            value //= 2
            count += 1
        best = max(best, count)
    return best


def consequences(row, actual_rank, actual_torsion):
    """P1-P4 and P5 recomputed from the prediction and round 89's numbers."""
    torsion = sorted(actual_torsion)
    return {
        "rank": row["rank"] == actual_rank,
        "order": row["torsion_order"] == order_of(torsion),
        "odd": odd_part(torsion) == odd_part(row["live_torsion"]),
        "bound": two_exponent(torsion) <= row["exponent_bound"],
        "no_four": (sum(1 for value in torsion if value % 4 == 0) == 0
                    if row["four_torsion_forbidden"] else None),
        "four_count": sum(1 for value in torsion if value % 4 == 0),
    }


def main():
    module91 = load("round91_cone", os.path.join(R91, "run.py"))
    with open(os.path.join(HERE, "output", "repair.json")) as handle:
        payload = json.load(handle)
    with open(os.path.join(R91, "output", "cone.json")) as handle:
        cone = json.load(handle)
    with open(os.path.join(R89, "output", "integral.json")) as handle:
        integral = json.load(handle)

    body = dict(payload)
    digest = body.pop("digest")
    body.pop("elapsed_seconds")
    recomputed_digest = hashlib.sha256(
        json.dumps(body, sort_keys=True, separators=(",", ":")).encode()).hexdigest()

    problems = []
    relations = {"A_squared": 0, "E_squared": 0, "E_B_plus_B_A": 0, "C_entries": 0}
    chain_gate = 0
    degrees = 0
    identity_tests = identity_failures = 0
    against_direct = 0
    against_stored = 0
    counts = {"live": 0, "dead": 0, "f2": 0, "rank": 0, "order": 0, "odd": 0,
              "bound": 0, "no_four": 0}
    totals = dict(counts)
    census = []
    integral_degrees = 0

    for name in BOARDS:
        group = module91.C82.board_group(name)
        elements, n = group["elements"], group["n"]
        levels, point = module91.M65.board_complexes(name)
        roster = [("G", module91.C82.generators_for(elements, n))]
        for prime in PRIMES:
            found = module91.T.sylow_subgroup(elements, n, prime)
            roster.append(("Sylow%d" % prime,
                           module91.T.generators_for(found["elements"], n)))
        for side, level_list in (("delta", levels), ("M", point)):
            rows = {row["subgroup"]: row
                    for row in payload["boards"][name]["sides"][side]["rows"]
                    if "degrees" in row}
            stored_rows = {row["subgroup"]: row
                           for row in cone["boards"][name]["sides"][side]["rows"]}
            integral_rows = {row["subgroup"]: row
                             for row in integral["boards"][name]["sides"][side]["rows"]}
            for label, gens in roster:
                if label not in rows:
                    continue
                record = module91.B.blocks(level_list, gens)
                direct = betti_full(record)
                live = betti_live(record)
                dead_dims = K.dead_dimensions(record)
                lattice = K.live_lattice(record)
                prediction = K.predict(record)
                for key, value in block_relations(record).items():
                    relations[key] += value
                chain_gate += chain_rank_violations(record)
                stored = stored_rows[label]["stored_f2"]
                delta_rank = {}
                delta_rank_mod2 = {}
                for degree in range(1, len(record["live_counts"])):
                    integral_matrix, matrix_mod2, _r, _t = K.connecting(record, degree, lattice)
                    delta_rank[degree] = K.map_rank(integral_matrix)
                    delta_rank_mod2[degree] = K.map_rank(matrix_mod2)

                exact = integral_rows[label].get("integral_homology") or []
                actual = {item[0]: (item[1], sorted(item[2])) for item in exact}
                live_stored = {item[0]: (item[1], sorted(item[2]))
                               for item in (integral_rows[label].get("live_homology") or [])}
                for degree, row, item in zip(range(len(prediction)), prediction,
                                             rows[label]["degrees"]):
                    degrees += 1
                    if live_stored.get(degree) is not None:
                        totals["live"] += 1
                        counts["live"] += int(live_stored[degree] ==
                                              (row["rank"], sorted(row["live_torsion"])))
                    totals["dead"] += 1
                    counts["dead"] += int(row["dead_dimension"] == dead_dims[degree])
                    totals["f2"] += 1
                    counts["f2"] += int(row["predicted_f2"] == stored[degree])
                    identity_tests += 1
                    left = direct[degree]
                    right = (dead_dims[degree] - delta_rank_mod2.get(degree + 1, 0)) \
                        + live[degree] - delta_rank_mod2.get(degree, 0)
                    if left != right:
                        identity_failures += 1
                        problems.append((name, side, label, degree, "les identity", left, right))
                    if row["predicted_f2"] != left:
                        against_direct += 1
                        problems.append((name, side, label, degree, "les vs direct",
                                         row["predicted_f2"], left))
                    if row["predicted_f2"] != stored[degree]:
                        against_stored += 1
                        problems.append((name, side, label, degree, "les vs stored",
                                         row["predicted_f2"], stored[degree]))
                    if row["live_f2_dimension"] != live[degree]:
                        problems.append((name, side, label, degree, "live f2",
                                         row["live_f2_dimension"], live[degree]))
                    if delta_rank.get(degree, 0) != item.get("delta_rank", -1):
                        problems.append((name, side, label, degree, "delta rank (integral)",
                                         item.get("delta_rank"), delta_rank.get(degree, 0)))
                    if delta_rank_mod2.get(degree, 0) != item.get("delta_rank_mod2", -1):
                        problems.append((name, side, label, degree, "delta rank (mod 2)",
                                         item.get("delta_rank_mod2"),
                                         delta_rank_mod2.get(degree, 0)))
                    if degree in actual:
                        integral_degrees += 1
                        result = consequences(row, actual[degree][0], actual[degree][1])
                        for key in ("rank", "order", "odd", "bound"):
                            totals[key] += 1
                            counts[key] += int(result[key])
                        if result["no_four"] is not None:
                            totals["no_four"] += 1
                            counts["no_four"] += int(result["no_four"])
                        if result["four_count"]:
                            census.append({"board": name, "side": side, "subgroup": label,
                                           "degree": degree,
                                           "four_count": result["four_count"],
                                           "torsion": actual[degree][1],
                                           "live_torsion": sorted(row["live_torsion"])})
                if block_relations(record) != {"A_squared": 0, "E_squared": 0,
                                               "E_B_plus_B_A": 0, "C_entries": 0}:
                    problems.append((name, side, label, "-", "relations",
                                     block_relations(record), {}))

    artifact = payload["aggregate"]
    wrong = {key: (artifact.get(key), value) for key, value in counts.items()
             if artifact.get(key + "_matches") != value}
    for key in counts:
        if artifact.get(key + "_tests") != totals[key]:
            wrong[key + "_tests"] = (artifact.get(key + "_tests"), totals[key])
    if artifact.get("degrees") != degrees:
        wrong["degrees"] = (artifact.get("degrees"), degrees)
    if artifact.get("degrees_with_integral") != integral_degrees:
        wrong["degrees_with_integral"] = (artifact.get("degrees_with_integral"),
                                          integral_degrees)
    if artifact.get("degrees_with_four_torsion") != len(census):
        wrong["degrees_with_four_torsion"] = (artifact.get("degrees_with_four_torsion"),
                                              len(census))
    if artifact.get("chain_rank_violations") != chain_gate:
        wrong["chain_rank_violations"] = (artifact.get("chain_rank_violations"), chain_gate)
    artifact_census = {(item["board"], item["side"], item["subgroup"], item["degree"])
                       for item in payload["census"]}
    recomputed_census = {(item["board"], item["side"], item["subgroup"], item["degree"])
                         for item in census}
    if artifact_census != recomputed_census:
        wrong["census"] = (sorted(artifact_census), sorted(recomputed_census))

    report = {
        "digest_matches": recomputed_digest == digest,
        "aggregate_wrong": wrong,
        "degrees_checked": degrees,
        "degrees_with_integral": integral_degrees,
        "les_identity_failures": identity_failures,
        "les_vs_direct_disagreements": against_direct,
        "les_vs_stored_disagreements": against_stored,
        "block_relation_violations": relations,
        "chain_rank_violations": chain_gate,
        "recomputed_consequence_counts": {key: "%d / %d" % (counts[key], totals[key])
                                          for key in counts},
        "census": census,
        "problems": problems[:12],
        "problems_total": len(problems),
    }
    report["ok"] = (not wrong and recomputed_digest == digest and not problems
                    and not any(relations.values()) and not chain_gate)
    print(json.dumps(report, indent=1, sort_keys=True))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
