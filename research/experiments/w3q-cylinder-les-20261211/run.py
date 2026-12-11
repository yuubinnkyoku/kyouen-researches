"""Round 91 driver: ``C_H`` as a mapping cone, and where that puts the torsion.

Round 88 proved the live -> live block ``C`` of the block decomposition is zero and noted
that ``0 -> D -> C_H -> L -> 0`` therefore exists.  Round 89 computed ``H_*(C_H)``
integrally and found 58 torsion degrees, 39 of them in a degree where the untwisted
complex is acyclic, with no mechanism.  This round reads the same block data as a cone.

What is new, and what is only re-gated.

New.
  ``D``            the *dead complex*: the subcomplex carried by the orbits whose
                   stabiliser contains an odd permutation.  It is a complex of
                   ``F_2``-vector spaces, round 88 never computed its homology, and it has
                   no counterpart in the untwisted complex at all.
  ``cone``         ``C_H = Cone(B)`` for the degree-``(-1)`` chain map ``B: L -> D``.  On a
                   row where ``B_* = 0`` the cone splits and ``H_*(C_H) = H_*(L) (+)
                   H_*(D)``, which is an exact prediction of every summand.
  ``f2 layer``     the mod-2 cone sequence is exact unconditionally, so
                   ``dim H_k(C_H;F_2)`` is a formula in ``dim H_k(D)``, ``dim H_k(L;F_2)``
                   and the rank of the mod-2 bridge.
  ``embedding``    ``H_k(D) = 0`` forces ``H_k(C_H) = ker(b_k) subset H_k(L)``.

Re-gated, because the cone predicts them.
  ``rank``         ``rank H_k(C_H) = rank H_k(L)`` -- a finite summand does not move a
                   rank.  An earlier form of ``cone.cone_prediction`` subtracted the
                   bridge rank here and produced a rank of ``-1``; the gate is what
                   caught it.
  ``odd``          odd-primary parts, round 88's statement, now a corollary of the cone.
  ``relations``    the four block identities, recomputed directly rather than read back.

The two rows round 89 skipped need no Smith form here: ``H_*(L)`` is round 88's exact
answer and ``H_*(D)`` is ``F_2`` linear algebra, so the mod-2 layer is predicted for them
too and the embedding applies wherever ``H_k(D)`` vanishes.  Their integral 2-primary
groups stay open, and the artifact says so in ``integral_unknown``.
"""

import hashlib
import importlib.util
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
R82 = os.path.join(EXP, "cap-complex-equivariant-20261209")
R65 = os.path.join(EXP, "cap-complex-morse-20261210")
R84 = os.path.join(EXP, "w3q-effective-homology-20261211")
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


C82 = _load("capchar91", os.path.join(R82, "capchar.py"))
M65 = _load("morse91", os.path.join(R65, "morse.py"))
import transfer as T  # noqa: E402
import blocks as B  # noqa: E402
import cone as K  # noqa: E402

BOARDS = ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)")
PRIMES = (2, 3, 5, 7)
CALIBRATION_BOARDS = ("doily", "GQ(2,4)")
CALIBRATION_LIMIT = 200


def fail(message, *args):
    raise RuntimeError("%s: %r" % (message, args))


def canonical_row(row):
    return [row[0], row[1], K.canonical_factors([value for value in row[2] if value > 1])]


def check_relations(record, levels):
    """Recompute the four block identities directly, over ``F_2``.

    ``A`` is the live differential, ``E`` the dead one, ``B`` the bridge; the identities
    are ``A A = 0``, ``E E = 0``, ``E B + B A = 0`` and ``C = 0``.  ``C`` cannot be
    nonzero -- a homomorphism ``Z/2 -> Z`` is zero -- so the last check is that the raw
    dead-to-live entries are all zero rather than that a computed product vanishes.
    """
    worst_a = worst_e = worst_eb = entries_c = 0
    for degree in range(1, len(levels)):
        a_here = K.live_complex_columns(record, degree)
        e_here = K.dead_complex_columns(record, degree)
        b_here = K.bridge_columns(record, degree)
        entries_c = max(entries_c, sum(len(column) for column in record["C"][degree]))
        if degree == 1:
            continue
        a_below = K.live_complex_columns(record, degree - 1)
        e_below = K.dead_complex_columns(record, degree - 1)
        b_below = K.bridge_columns(record, degree - 1)
        for column in range(len(a_here)):
            worst_a = max(worst_a, _weight(_apply(a_below, a_here[column])))
            worst_eb = max(worst_eb, _weight(_apply(e_below, b_here[column])
                                             ^ _apply(b_below, a_here[column])))
        for column in range(len(e_here)):
            worst_e = max(worst_e, _weight(_apply(e_below, e_here[column])))
    return {"A_squared": worst_a, "E_squared": worst_e,
            "E_B_plus_B_A": worst_eb, "C_entries": entries_c}


def _weight(mask):
    return bin(mask).count("1")


def _apply(columns, mask):
    """Apply a matrix given as columns (bitsets over rows) to a chain bitset."""
    out = 0
    rest = mask
    while rest:
        bit = rest & -rest
        index = bit.bit_length() - 1
        if index < len(columns):
            out ^= columns[index]
        rest ^= bit
    return out


def calibration(published, name, side, levels, n_points):
    """The trivial subgroup: no stabiliser is nontrivial, so ``D = 0`` and ``C_H = C``."""
    counts = [len(level) for level in levels]
    if max(counts) > CALIBRATION_LIMIT:
        return {"skipped": "too large", "counts": counts}
    record = B.blocks(levels, [tuple(range(n_points))])
    dead_dim, _ = K.dead_homology(record)
    if any(record["dead_counts"]) or any(dead_dim):
        fail("the trivial subgroup produced a dead orbit", name, side)
    bridge = K.bridge_on_homology(record)
    if not all(item["vanishes"] for item in bridge):
        fail("the trivial subgroup has a nonzero bridge", name, side)
    entry = published["boards"]["%s/%s" % (name, side)]
    published_rows = [[k, entry["betti"][k],
                       [value for value in (entry["torsion"] or []) if value > 1]]
                      for k in range(len(entry["betti"]))]
    predicted = K.split_prediction(
        [[row[0], row[1], []] for row in published_rows], dead_dim)
    if [canonical_row(row) for row in predicted] != published_rows:
        fail("the trivial subgroup does not reduce to round 84", name, side)
    return {"counts": counts, "published_betti": entry["betti"],
            "matches_round84": True, "dead_counts": record["dead_counts"]}


def analyse(name, side, levels, label, gens, order, stored, exact, base_betti):
    record = B.blocks(levels, gens)
    relations = check_relations(record, levels)
    if any(relations.values()):
        fail("the block complex does not satisfy its relations", name, label, relations)
    dead_dim, dead_details = K.dead_homology(record)
    bridge = K.bridge_on_homology(record)
    split = all(item["vanishes"] for item in bridge)
    ranks = {item["degree"]: item["rank_of_image"] for item in bridge}
    live_f2 = K.live_f2_dimensions(record)
    prediction = K.cone_prediction(stored["live_homology"], dead_dim, ranks, live_f2)
    predicted_f2 = [item["predicted_f2"] for item in prediction]
    f2_matches = predicted_f2 == stored["betti_f2_combined"]
    if not f2_matches:
        fail("the mod-2 cone layer does not reproduce round 88", name, label,
             predicted_f2, stored["betti_f2_combined"])
    split_prediction = [canonical_row(row) for row in
                        K.split_prediction(stored["live_homology"], dead_dim)]
    actual = exact["integral_homology"]
    row = {
        "subgroup": label,
        "order": order,
        "live_counts": record["live_counts"],
        "dead_counts": record["dead_counts"],
        "chain_ranks": record["all_counts"],
        "relations": relations,
        "dead_homology": dead_dim,
        "dead_differential_ranks": [detail["rank_d_degree"] for detail in dead_details],
        "dead_complex_is_formal": all(detail["rank_d_degree"] == 0
                                      for detail in dead_details),
        "bridge": bridge,
        "split": split,
        "split_prediction": split_prediction,
        "live_f2": live_f2,
        "predicted_f2": predicted_f2,
        "stored_f2": stored["betti_f2_combined"],
        "f2_matches": f2_matches,
        "integral_homology": actual,
        "integral_unknown": actual is None,
        "split_matches": (split_prediction == [canonical_row(r) for r in actual]
                          if actual is not None else None),
        "live_homology": stored["live_homology"],
    }
    if actual is not None:
        checks = K.cone_matches(prediction, actual)
        row["rank_matches"] = all(item["rank"] for item in checks)
        row["odd_matches"] = all(item["odd"] for item in checks)
        row["embedding"] = K.embedding_check(dead_dim, stored["live_homology"], actual)
        row["embedding_holds"] = all(item["embeds"] for item in row["embedding"])
        tweaks = []
        for (item, real, would) in zip(prediction, actual, split_prediction):
            actual_torsion = K.canonical_factors([value for value in real[2] if value > 1])
            tweaks.append({
                "degree": item["degree"],
                "dead_dim": item["dead_dim"],
                "split_would_give": would[2],
                "actual": actual_torsion,
                "differs": would[2] != actual_torsion,
            })
        row["interaction"] = tweaks
        row["torsion_degrees"] = [
            {"degree": real[0],
             "base_betti": base_betti[real[0]] if real[0] < len(base_betti) else None,
             "dead_dim": dead_dim[real[0]] if real[0] < len(dead_dim) else 0,
             "live_torsion": K.canonical_factors(
                 [value for value in stored["live_homology"][real[0]][2] if value > 1]),
             "torsion": K.canonical_factors([value for value in real[2] if value > 1])}
            for real in actual if any(value > 1 for value in real[2])]
    else:
        row["rank_matches"] = None
        row["odd_matches"] = None
        row["embedding"] = None
        row["embedding_holds"] = None
        row["interaction"] = None
        row["torsion_degrees"] = None
    print("  %-26s dead=%s H(D)=%s split=%-5s f2=%s"
          % ("%s/%s/%s" % (name, side, label), record["dead_counts"], dead_dim,
             split, f2_matches))
    return row


def _timing_free(value):
    if isinstance(value, dict):
        return {key: _timing_free(item) for key, item in value.items()
                if key != "elapsed_seconds"}
    if isinstance(value, list):
        return [_timing_free(item) for item in value]
    return value


def main():
    started = time.time()
    with open(os.path.join(R88, "output", "blocks.json")) as handle:
        blocks_artifact = json.load(handle)
    with open(os.path.join(R89, "output", "integral.json")) as handle:
        integral_artifact = json.load(handle)
    with open(os.path.join(R84, "output", "effective.json")) as handle:
        published = json.load(handle)
    boards = {}
    for name in BOARDS:
        group = C82.board_group(name)
        elements, n = group["elements"], group["n"]
        levels, m_levels = M65.board_complexes(name)
        order = len(elements)
        roster = [("G", C82.generators_for(elements, n), order)]
        for prime in PRIMES:
            if order % prime:
                continue
            found = T.sylow_subgroup(elements, n, prime)
            if found["order"] != T.p_power_part(order, prime):
                fail("Sylow order is not the p-part", name, prime, found["order"])
            roster.append(("Sylow%d" % prime,
                           T.generators_for(found["elements"], n), found["order"]))
        entry = {"board": name, "group_order": order, "sides": {}}
        for side, level_list in (("delta", levels), ("M", m_levels)):
            print("== %s/%s" % (name, side))
            stored_rows = {row["subgroup"]: row
                           for row in blocks_artifact["boards"][name]["sides"][side]["rows"]}
            exact_rows = {row["subgroup"]: row
                          for row in integral_artifact["boards"][name]["sides"][side]["rows"]}
            base_betti = published["boards"]["%s/%s" % (name, side)]["betti"]
            entry["sides"][side] = {
                "f_vector": [len(level) for level in level_list],
                "base_betti": base_betti,
                "rows": [analyse(name, side, level_list, label, gens, sub_order,
                                 stored_rows[label], exact_rows[label], base_betti)
                         for label, gens, sub_order in roster],
                "calibration": (calibration(published, name, side, level_list, n)
                                if name in CALIBRATION_BOARDS else {"skipped": "board"}),
            }
        boards[name] = entry
        print("-- %s done %.1fs" % (name, time.time() - started))
    rows = [row for entry in boards.values()
            for side in entry["sides"].values() for row in side["rows"]]
    known = [row for row in rows if not row["integral_unknown"]]
    torsion = [item for row in known for item in row["torsion_degrees"]]
    base_acyclic = [item for item in torsion if item["base_betti"] == 0]
    aggregate = {
        "rows": len(rows),
        "rows_with_dead_orbits": sum(1 for row in rows if any(row["dead_counts"])),
        "rows_split": sum(1 for row in rows if row["split"]),
        "rows_nonsplit": sum(1 for row in rows if not row["split"]),
        "rows_known_integrally": len(known),
        "rows_unknown_integrally": len(rows) - len(known),
        "split_rows_matching_exactly": sum(1 for row in known if row["split_matches"]),
        "split_rows_mismatching": sum(1 for row in known
                                      if row["split"] and not row["split_matches"]),
        "nonsplit_rows_where_split_still_matches": sum(
            1 for row in known if not row["split"] and row["split_matches"]),
        "f2_rows_matching": sum(1 for row in rows if row["f2_matches"]),
        "rank_matches": sum(1 for row in known if row["rank_matches"]),
        "odd_matches": sum(1 for row in known if row["odd_matches"]),
        "embedding_checks": sum(len(row["embedding"]) for row in known),
        "embedding_failures": sum(1 for row in known for item in row["embedding"]
                                  if not item["embeds"]),
        "dead_chains_total": sum(sum(row["dead_counts"]) for row in rows),
        "dead_homology_total": sum(sum(row["dead_homology"]) for row in rows),
        "rows_with_formal_dead_complex": sum(1 for row in rows
                                             if row["dead_complex_is_formal"]),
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
            1 for row in rows if any(row["dead_counts"]) and row["dead_complex_is_formal"]),
        "two_torsion_supported_where_dead_homology_is_zero": sum(
            1 for item in torsion if not item["dead_dim"]
            and any(value % 2 == 0 for value in item["torsion"])),
        "nonsplit_rows_with_an_interaction": sum(
            1 for row in known if not row["split"]
            and any(item["differs"] for item in row["interaction"])),
        "calibrations": sum(1 for entry in boards.values()
                            for side in entry["sides"].values()
                            if side["calibration"].get("matches_round84")),
    }
    payload = {
        "round": 91,
        "aggregate": aggregate,
        "what": "C_H is the mapping cone of the live->dead chain map; the dead complex D "
                "is computed for the first time; on the rows where the cone splits "
                "H_*(C_H) = H_*(L) (+) H_*(D) exactly, and the mod-2 layer holds on every "
                "row",
        "boards": boards,
    }
    digest = hashlib.sha256(json.dumps(_timing_free(payload), sort_keys=True,
                                       default=str).encode()).hexdigest()
    payload["digest"] = digest
    payload["elapsed_seconds"] = round(time.time() - started, 2)
    outdir = os.path.join(HERE, "output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "cone.json"), "w") as handle:
        json.dump(payload, handle, indent=1, sort_keys=True)
    print("digest", digest, "elapsed", payload["elapsed_seconds"])
    for key in sorted(aggregate):
        print("  %-52s %s" % (key, aggregate[key]))


if __name__ == "__main__":
    main()
