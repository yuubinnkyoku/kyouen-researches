"""Round 91 verifier: recompute every aggregate from the stored rows, then rebuild boards.

Two jobs, and they are different jobs.

1.  The aggregate.  Every key in ``output/cone.json["aggregate"]`` is recomputed here from
    the *row* data, not read back.  The driver's own booleans (``split``, ``f2_matches``,
    ``split_matches``, ``embedding_holds``) are recomputed from the primitives they were
    derived from, so a driver that wrote a wrong boolean rather than a wrong computation
    is caught.  The digest is recomputed last.

2.  The pipeline.  The two small boards are rebuilt from the cell model, the orbit
    decomposition and the block extraction, and their ``H_*(D)``, ``H_*(L;F_2)``, bridge
    ranks and split verdicts are compared with the stored ones.  The two large boards are
    only stored; saying so is part of the check.
"""

import hashlib
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
R82 = os.path.join(EXP, "cap-complex-equivariant-20261209")
R65 = os.path.join(EXP, "cap-complex-morse-20261210")
R86 = os.path.join(EXP, "w3q-transfer-lattice-20261211")
R88 = os.path.join(EXP, "w3q-coinvariant-blocks-20261211")
for path in (R86, R88, HERE):
    sys.path.insert(0, path)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


C82 = _load("capchar91v", os.path.join(R82, "capchar.py"))
M65 = _load("morse91v", os.path.join(R65, "morse.py"))
import transfer as T  # noqa: E402
import blocks as B  # noqa: E402
import cone as K  # noqa: E402

BOARDS = ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)")
PRIMES = (2, 3, 5, 7)
REBUILT = ("doily", "GQ(2,4)")


def fail(message, *args):
    raise RuntimeError("%s: %r" % (message, args))


def canonical(factors):
    return K.canonical_factors([value for value in factors if value > 1])


def recompute_aggregate(payload):
    rows = [row for entry in payload["boards"].values()
            for side in entry["sides"].values() for row in side["rows"]]
    known = [row for row in rows if row["integral_homology"] is not None]
    torsion = [item for row in known for item in row["torsion_degrees"]]
    base_acyclic = [item for item in torsion if item["base_betti"] == 0]
    split_matches = []
    for row in known:
        actual = [canonical(r[2]) for r in row["integral_homology"]]
        predicted = [canonical(r[2]) for r in row["split_prediction"]]
        split_matches.append((predicted, actual))
    return {
        "rows": len(rows),
        "rows_with_dead_orbits": sum(1 for row in rows if any(row["dead_counts"])),
        "rows_split": sum(1 for row in rows if all(i["vanishes"] for i in row["bridge"])),
        "rows_nonsplit": sum(1 for row in rows
                             if not all(i["vanishes"] for i in row["bridge"])),
        "rows_known_integrally": len(known),
        "rows_unknown_integrally": len(rows) - len(known),
        "split_rows_matching_exactly": sum(
            1 for row, (p, a) in zip(known, split_matches)
            if all(i["vanishes"] for i in row["bridge"]) and p == a),
        "split_rows_mismatching": sum(
            1 for row, (p, a) in zip(known, split_matches)
            if all(i["vanishes"] for i in row["bridge"]) and p != a),
        "nonsplit_rows_where_split_still_matches": sum(
            1 for row, (p, a) in zip(known, split_matches)
            if not all(i["vanishes"] for i in row["bridge"]) and p == a),
        "f2_rows_matching": sum(1 for row in rows
                                if row["predicted_f2"] == row["stored_f2"]),
        "rank_matches": sum(1 for row in known
                            if all(r[1] == item["rank"] for r, item
                                   in zip(row["integral_homology"],
                                          _prediction_items(row)))),
        "odd_matches": sum(1 for row in known
                           if all(K.odd_part_factors([value for value in r[2]
                                                      if value > 1]) == item["odd_factors"]
                                  for r, item in zip(row["integral_homology"],
                                                     _prediction_items(row)))),
        "embedding_checks": sum(len(row["embedding"]) for row in known),
        "embedding_failures": sum(1 for row in known for item in row["embedding"]
                                  if not item["embeds"]),
        "dead_chains_total": sum(sum(row["dead_counts"]) for row in rows),
        "dead_homology_total": sum(sum(row["dead_homology"]) for row in rows),
        "rows_with_formal_dead_complex": sum(
            1 for row in rows if all(value == 0 for value in row["dead_differential_ranks"])),
        "torsion_degrees_total": len(torsion),
        "torsion_degrees_with_base_acyclic": len(base_acyclic),
        "torsion_degrees_from_dead_complex": sum(1 for item in torsion
                                                 if item["dead_dim"]),
        "torsion_degrees_with_dead_dim_zero": sum(1 for item in torsion
                                                  if not item["dead_dim"]),
        "base_acyclic_degrees_with_dead_homology": sum(1 for item in base_acyclic
                                                       if item["dead_dim"]),
        "base_acyclic_degrees_with_live_torsion": sum(1 for item in base_acyclic
                                                      if item["live_torsion"]),
        "dead_orbit_rows_with_formal_dead_complex": sum(
            1 for row in rows if any(row["dead_counts"])
            and all(value == 0 for value in row["dead_differential_ranks"])),
        "two_torsion_supported_where_dead_homology_is_zero": sum(
            1 for item in torsion if not item["dead_dim"]
            and any(value % 2 == 0 for value in item["torsion"])),
        "nonsplit_rows_with_an_interaction": sum(
            1 for row in known if not all(i["vanishes"] for i in row["bridge"])
            and any(item["differs"] for item in row["interaction"])),
        "calibrations": sum(1 for entry in payload["boards"].values()
                            for side in entry["sides"].values()
                            if side["calibration"].get("matches_round84")),
    }


def _prediction_items(row):
    """Rebuild the per-degree prediction from the stored primitives."""
    ranks = {item["degree"]: item["rank_of_image"] for item in row["bridge"]}
    prediction = K.cone_prediction(row["live_homology"], row["dead_homology"],
                                   ranks, row["live_f2"])
    return [{"rank": item["rank"], "odd_factors": item["odd_factors"],
             "degree": item["degree"]} for item in prediction]


def rebuild(name):
    """Rebuild one board's rows and compare ``D``, ``L (x) F_2``, the bridge and split."""
    group = C82.board_group(name)
    elements, n = group["elements"], group["n"]
    levels, m_levels = M65.board_complexes(name)
    order = len(elements)
    roster = [("G", C82.generators_for(elements, n), order)]
    for prime in PRIMES:
        if order % prime:
            continue
        found = T.sylow_subgroup(elements, n, prime)
        roster.append(("Sylow%d" % prime, T.generators_for(found["elements"], n),
                       found["order"]))
    out = {}
    for side, level_list in (("delta", levels), ("M", m_levels)):
        for label, gens, _order in roster:
            record = B.blocks(level_list, gens)
            dead_dim, details = K.dead_homology(record)
            bridge = K.bridge_on_homology(record)
            out[(side, label)] = {
                "dead_homology": dead_dim,
                "dead_differential_ranks": [d["rank_d_degree"] for d in details],
                "live_f2": K.live_f2_dimensions(record),
                "ranks": {item["degree"]: item["rank_of_image"] for item in bridge},
                "split": all(item["vanishes"] for item in bridge),
                "dead_counts": record["dead_counts"],
            }
    return out


def main():
    with open(os.path.join(HERE, "output", "cone.json")) as handle:
        payload = json.load(handle)
    stored = payload["aggregate"]
    recomputed = recompute_aggregate(payload)
    if set(stored) != set(recomputed):
        fail("aggregate keys disagree", sorted(set(stored) ^ set(recomputed)))
    bad = {key: (stored[key], recomputed[key]) for key in stored
           if stored[key] != recomputed[key]}
    if bad:
        fail("aggregate disagrees", bad)
    print("aggregate: %d keys recomputed, all agree" % len(stored))
    rebuilt = 0
    for name in REBUILT:
        fresh = rebuild(name)
        for side in ("delta", "M"):
            for row in payload["boards"][name]["sides"][side]["rows"]:
                mine = fresh[(side, row["subgroup"])]
                if mine["dead_homology"] != row["dead_homology"]:
                    fail("dead homology disagrees", name, side, row["subgroup"])
                if mine["dead_differential_ranks"] != row["dead_differential_ranks"]:
                    fail("dead differential ranks disagree", name, side, row["subgroup"])
                if mine["live_f2"] != row["live_f2"]:
                    fail("live F_2 dimensions disagree", name, side, row["subgroup"])
                if mine["ranks"] != {i["degree"]: i["rank_of_image"] for i in row["bridge"]}:
                    fail("bridge ranks disagree", name, side, row["subgroup"])
                if mine["split"] != row["split"]:
                    fail("split verdict disagrees", name, side, row["subgroup"])
                if mine["dead_counts"] != row["dead_counts"]:
                    fail("dead counts disagree", name, side, row["subgroup"])
                rebuilt += 1
    print("pipeline: %d rows rebuilt on %s, all agree" % (rebuilt, ", ".join(REBUILT)))
    for name in BOARDS:
        if name in REBUILT:
            continue
        if payload["boards"][name]["sides"]["delta"]["rows"]:
            print("  %s: stored only, not rebuilt" % name)
    body = json.dumps({key: value for key, value in payload.items()
                       if key not in ("digest", "elapsed_seconds")},
                      sort_keys=True, default=str)
    digest = hashlib.sha256(body.encode()).hexdigest()
    if digest != payload["digest"]:
        fail("digest does not reproduce", digest, payload["digest"])
    print("digest reproduces:", digest)
    print("rows", recomputed["rows"], "split", recomputed["rows_split"],
          "non-split", recomputed["rows_nonsplit"])


if __name__ == "__main__":
    main()
