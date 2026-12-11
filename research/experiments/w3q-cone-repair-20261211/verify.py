"""Round 93 verifier: recompute every published number from primitives.

Nothing here reads a stored boolean back.  For each row it rebuilds the block record, then

1. recomputes the mod-2 Betti numbers of ``C_H`` directly from the four blocks, in the
   live-then-dead row layout: a *live* source column carries ``A`` in the live rows and
   ``B`` in the dead ones, a *dead* source column carries ``C`` in the live rows and ``E``
   in the dead ones.  Getting that layout wrong is how a direct check silently disagrees
   with three independent engines;
2. recomputes ``dim H_*(L; F_2)`` from ``A`` alone and checks the universal coefficient
   count against the artifact;
3. checks the four block relations of ``d^2 = 0`` modulo 2;
4. checks the dimension identity the long exact sequence forces,
   ``dim H_k(C_H) = (dim H_k(D) - rank delta_(k+1)) + (dim H_k(L) - rank delta_k)``;
5. recomputes every aggregate key of the artifact from the per-degree rows, and the digest.

Run ``python verify.py`` next to ``run.py``.
"""

import hashlib
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
R91 = os.path.join(EXP, "w3q-cylinder-les-20261211")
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
    """XOR of the columns selected by ``mask``."""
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


def check_aggregate(payload):
    every = [row for entry in payload["boards"].values()
             for side in entry["sides"].values() for row in side["rows"]]
    known = [row for row in every if "degrees" in row]
    integral = [row for row in known if row.get("integral_known")]
    expected = {"rows": len(every),
                "rows_with_dead_orbits": sum(1 for row in every if "dead_orbits" in row),
                "rows_vacuous": sum(1 for row in every if "vacuous" in row),
                "rows_skipped": sum(1 for row in every if "skipped" in row),
                "rows_integral_known": len(integral),
                "degrees": sum(len(row["degrees"]) for row in known),
                "degrees_with_integral": sum(len(row["degrees"]) for row in integral)}
    for key in ("live", "dead", "f2", "rank", "order", "odd", "bound", "no_four", "split"):
        expected[key + "_matches"] = sum(row[key + "_matches"] for row in known)
        expected[key + "_tests"] = sum(row[key + "_tests"] for row in known)
    expected["degrees_with_four_torsion"] = len(payload["census"])
    expected["degrees_where_live_splits"] = sum(
        1 for row in integral for item in row["degrees"] if item["live_splits"])
    return {key: (payload["aggregate"].get(key), value)
            for key, value in expected.items() if payload["aggregate"].get(key) != value}


def main():
    module91 = load("round91_cone", os.path.join(R91, "run.py"))
    with open(os.path.join(HERE, "output", "repair.json")) as handle:
        payload = json.load(handle)
    with open(os.path.join(R91, "output", "cone.json")) as handle:
        cone = json.load(handle)

    body = dict(payload)
    digest = body.pop("digest")
    body.pop("elapsed_seconds")
    recomputed = hashlib.sha256(
        json.dumps(body, sort_keys=True, separators=(",", ":")).encode()).hexdigest()

    problems = []
    identity_failures = 0
    identity_tests = 0
    against_direct = 0
    against_stored = 0
    degrees = 0
    relations = {"A_squared": 0, "E_squared": 0, "E_B_plus_B_A": 0, "C_entries": 0}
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
            for label, gens in roster:
                if label not in rows:
                    continue
                record = module91.B.blocks(level_list, gens)
                direct = betti_full(record)
                live = betti_live(record)
                lattice = K.live_lattice(record)
                dead_dims = K.dead_dimensions(record)
                delta_rank = {}
                delta_rank_mod2 = {}
                for degree in range(1, len(record["live_counts"])):
                    integral, matrix_mod2, _rel, _target = K.connecting(record, degree, lattice)
                    delta_rank[degree] = K.map_rank(integral)
                    # the dimension identity lives in mod-2 homology, so it needs the mod-2 map
                    delta_rank_mod2[degree] = K.map_rank(matrix_mod2)
                for key, value in block_relations(record).items():
                    relations[key] += value
                degrees_rows = rows[label]["degrees"]
                stored = stored_rows[label]["stored_f2"]
                for degree, item in enumerate(degrees_rows):
                    degrees += 1
                    identity_tests += 1
                    next_rank = delta_rank_mod2.get(degree + 1, 0)
                    this_rank = delta_rank.get(degree, 0)
                    this_rank_mod2 = delta_rank_mod2.get(degree, 0)
                    left = direct[degree]
                    right = (dead_dims[degree] - next_rank) + live[degree] - this_rank_mod2
                    if left != right:
                        identity_failures += 1
                        problems.append((name, side, label, degree, "les identity", left, right))
                    if item.get("delta_rank", this_rank) != this_rank:
                        problems.append((name, side, label, degree, "delta rank (integral)",
                                         item.get("delta_rank"), this_rank))
                    if item.get("delta_rank_mod2", this_rank_mod2) != this_rank_mod2:
                        problems.append((name, side, label, degree, "delta rank (mod 2)",
                                         item.get("delta_rank_mod2"), this_rank_mod2))
                    if item.get("dead_dimension", dead_dims[degree]) != dead_dims[degree]:
                        problems.append((name, side, label, degree, "dead dimension",
                                         item.get("dead_dimension"), dead_dims[degree]))
                    if left != item["predicted_f2"]:
                        against_direct += 1
                        problems.append((name, side, label, degree, "les vs direct",
                                         item["predicted_f2"], left))
                    if item["predicted_f2"] != stored[degree]:
                        against_stored += 1
                    if item["live_f2_dimension"] != live[degree]:
                        problems.append((name, side, label, degree, "live f2",
                                         item["live_f2_dimension"], live[degree]))
                if block_relations(record) != {"A_squared": 0, "E_squared": 0,
                                               "E_B_plus_B_A": 0, "C_entries": 0}:
                    problems.append((name, side, label, "-", "relations",
                                     block_relations(record), {}))
    print(json.dumps({
        "digest_matches": recomputed == digest,
        "aggregate_wrong": check_aggregate(payload),
        "degrees_checked": degrees,
        "les_identity_failures": identity_failures,
        "les_vs_direct_disagreements": against_direct,
        "les_vs_stored_disagreements": against_stored,
        "block_relation_violations": relations,
        "problems": problems[:10],
    }, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
