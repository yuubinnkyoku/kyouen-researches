"""Round 91 verifier: recompute every aggregate from the rows, then rebuild the pipeline.

Three jobs.

1.  The aggregate.  Every key in ``output/cone.json["aggregate"]`` is recomputed here from
    the *row* data, not read back.  That includes the derived flags: ``predicted_f2`` is
    rebuilt from ``live_f2``, ``dead_homology`` and the bridge ranks rather than taken from
    the stored list; ``embeds`` is recomputed by ``cone.divides_torsion`` rather than read
    from the stored boolean; ``differs`` is recomputed from ``split_prediction`` against
    ``integral_homology``; and the calibration matches are recomputed against round 89's own
    artifact.  An earlier version of this file read five of those back, which is the defect
    round 89's audit taught us to look for.

2.  The pipeline.  The doily and ``GQ(2,4)`` are rebuilt from the cell model, the orbit
    decomposition and the block extraction, and the four block relations, ``H_*(D)``, the
    dead differential ranks, ``H_*(L;F_2)``, the bridge ranks and the split verdicts are
    compared with the stored ones.

3.  The digest, recomputed last.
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
R89 = os.path.join(EXP, "w3q-coinvariant-integral-20261211")
for path in (R86, R88, R89, HERE):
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

# ``run`` is a name several experiment directories use, and one of them is already in
# ``sys.modules`` by the time this file is imported, so it is loaded by path.
R = _load("run91", os.path.join(HERE, "run.py"))
for _module, _expected in ((B, R88), (K, HERE)):
    if not os.path.abspath(_module.__file__).startswith(os.path.abspath(_expected)):
        fail("module %r came from %r, not %r" % (_module.__name__, _module.__file__,
                                                 _expected))

BOARDS = ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)")
PRIMES = (2, 3, 5, 7)
REBUILT = ("doily", "GQ(2,4)")


def fail(message, *args):
    raise RuntimeError("%s: %r" % (message, args))


def canonical(factors):
    return K.canonical_factors([value for value in factors if value > 1])


def rebuild_prediction(row):
    """The per-degree prediction, rebuilt from the row's primitives."""
    ranks = {item["degree"]: item["rank_of_image"] for item in row["bridge"]}
    return K.cone_prediction(row["live_homology"], row["dead_homology"],
                             ranks, row["live_f2"])


def iter_rows(payload):
    """Every row with the board and side it belongs to."""
    for name in sorted(payload["boards"]):
        entry = payload["boards"][name]
        for side in sorted(entry["sides"]):
            side_entry = entry["sides"][side]
            for row in side_entry["rows"]:
                yield name, side, row, side_entry


def recompute_aggregate(payload, exact):
    rows = []
    split_matches = {}
    embedding = {}
    calibration = []
    for name, side, row, _side_entry in iter_rows(payload):
        rows.append(row)
        key = (name, side, row["subgroup"])
        if row["integral_homology"] is None:
            split_matches[key] = None
            embedding[key] = None
        else:
            split_matches[key] = ([canonical(r[2]) for r in row["split_prediction"]]
                                  == [canonical(r[2]) for r in row["integral_homology"]])
            embedding[key] = K.embedding_check(row["dead_homology"],
                                               row["live_homology"],
                                               row["integral_homology"])
    for name in sorted(payload["boards"]):
        for side in sorted(payload["boards"][name]["sides"]):
            side_entry = payload["boards"][name]["sides"][side]
            lookup = {r["subgroup"]: r for r in
                      exact["boards"][name]["sides"][side]["rows"]}
            for item in side_entry["calibration"].get("rows", []):
                target = lookup[item["subgroup"]]["integral_homology"]
                calibration.append(target is not None
                                   and [R.canonical_row(r) for r in item["recomputed"]]
                                   == [R.canonical_row(r) for r in target])
    keyed = []
    for name, side, row, _side_entry in iter_rows(payload):
        keyed.append((split_matches[(name, side, row["subgroup"])], row))
    known = [row for row in rows if row["integral_homology"] is not None]
    torsion = [item for row in known for item in row["torsion_degrees"]]
    base_acyclic = [item for item in torsion if item["base_betti"] == 0]
    rank_ok = []
    odd_ok = []
    interaction = []
    for row in known:
        items = rebuild_prediction(row)
        rank_ok.append(all(real[1] == item["rank"]
                           for real, item in zip(row["integral_homology"], items)))
        odd_ok.append(all(K.odd_part_factors([value for value in real[2] if value > 1])
                          == item["odd_factors"]
                          for real, item in zip(row["integral_homology"], items)))
        differs = []
        for real, would in zip(row["integral_homology"], row["split_prediction"]):
            differs.append(canonical(would[2])
                           != canonical([value for value in real[2] if value > 1]))
        interaction.append(any(differs))
    return {
        "rows": len(rows),
        "rows_with_dead_orbits": sum(1 for row in rows if any(row["dead_counts"])),
        "rows_split": sum(1 for row in rows if row["split"]),
        "rows_nonsplit": sum(1 for row in rows if not row["split"]),
        "rows_known_integrally": len(known),
        "rows_unknown_integrally": len(rows) - len(known),
        "split_rows_matching_exactly": sum(
            1 for match, row in keyed if row["split"] and match),
        "split_rows_mismatching": sum(
            1 for match, row in keyed if row["split"] and match is False),
        "split_rows_on_the_identity_route": sum(
            1 for row in known if row["split"] and row["round89_route"] != "computed"),
        "split_rows_computed_by_round89": sum(
            1 for row in known if row["split"] and row["round89_route"] == "computed"),
        "split_rows_with_dead_orbits": sum(
            1 for row in known if row["split"] and any(row["dead_counts"])),
        "split_rows_exercising_a_nonzero_dead_homology": sum(
            1 for row in known if row["split"] and any(row["dead_homology"])),
        "dead_homology_agrees_with_round88": sum(
            1 for row in rows if row["dead_homology"] == row["dead_homology_round88"]),
        "f2_rows_matching": sum(
            1 for row in rows
            if [item["predicted_f2"] for item in rebuild_prediction(row)]
            == row["stored_f2"]),
        "rank_matches": sum(1 for value in rank_ok if value),
        "odd_matches": sum(1 for value in odd_ok if value),
        "embedding_checks": sum(len(value) for value in embedding.values()
                                if value is not None),
        "embedding_failures": sum(1 for value in embedding.values() if value
                                  for item in value if not item["embeds"]),
        "dead_chains_total": sum(sum(row["dead_counts"]) for row in rows),
        "dead_homology_total": sum(sum(row["dead_homology"]) for row in rows),
        "dead_orbit_rows_with_zero_dead_differential": sum(
            1 for row in rows if any(row["dead_counts"])
            and all(rank == 0 for rank in row["dead_differential_ranks"])),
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
        "two_torsion_supported_where_dead_homology_is_zero": sum(
            1 for item in torsion if not item["dead_dim"]
            and any(value % 2 == 0 for value in item["torsion"])),
        "nonsplit_rows_with_an_interaction": sum(
            1 for row, differs in zip(known, interaction)
            if not row["split"] and differs),
        "calibration_rows_recomputed": len(calibration),
        "calibration_rows_matching_round89": sum(1 for value in calibration if value),
    }


def rebuild(name):
    """Rebuild one board's rows from the cell model."""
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
                "relations": R.check_relations(record, level_list),
            }
    return out


def main():
    with open(os.path.join(HERE, "output", "cone.json")) as handle:
        payload = json.load(handle)
    with open(os.path.join(R89, "output", "integral.json")) as handle:
        exact = json.load(handle)
    stored = payload["aggregate"]
    recomputed = recompute_aggregate(payload, exact)
    if set(stored) != set(recomputed):
        fail("aggregate keys disagree", sorted(set(stored) ^ set(recomputed)))
    bad = {key: (stored[key], recomputed[key]) for key in sorted(stored)
           if stored[key] != recomputed[key]}
    if bad:
        fail("aggregate disagrees", bad)
    print("aggregate: %d keys recomputed from the rows, all agree" % len(stored))
    rebuilt = 0
    violated = 0
    for name in REBUILT:
        fresh = rebuild(name)
        for side in ("delta", "M"):
            for row in payload["boards"][name]["sides"][side]["rows"]:
                mine = fresh[(side, row["subgroup"])]
                for field in ("dead_homology", "dead_differential_ranks", "live_f2",
                              "split", "dead_counts"):
                    if mine[field] != row[field]:
                        fail("rebuilt %s disagrees" % field, name, side,
                             row["subgroup"], mine[field], row[field])
                if mine["ranks"] != {item["degree"]: item["rank_of_image"]
                                     for item in row["bridge"]}:
                    fail("bridge ranks disagree", name, side, row["subgroup"])
                if mine["relations"] != row["relations"]:
                    fail("the block relations disagree", name, side, row["subgroup"])
                if any(mine["relations"].values()):
                    violated += 1
                rebuilt += 1
    print("pipeline: %d rows rebuilt on %s, %d relation violations"
          % (rebuilt, ", ".join(REBUILT), violated))
    for name in BOARDS:
        if name not in REBUILT:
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
