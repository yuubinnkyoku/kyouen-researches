"""Round 89 driver: the integral homology of the coinvariant complex, at last.

Round 88 proved that ``C_H`` splits as a free quotient ``L`` by a 2-torsion subcomplex
``D``, and deduced that the odd-primary parts of ``H_*(C_H)`` and ``H_*(L)`` agree
because ``D (x) Z[1/2] = 0``.  It then computed ``H_*(L)`` and ``H_*(C_H (x) F_2)`` and
left ``H_*(C_H)`` itself unclaimed: ``C_H`` is not degreewise free, so the universal
coefficient recurrence does not apply to it, and round 88 could only *assert* the
odd-primary statement.

``integral.py`` computes ``H_*(C_H)`` by giving every chain group its correct modulus,
and this driver runs it on the same 32 rows.  So the round's headline is a measurement:
the odd-primary parts really do agree, and they agree for a reason that is visible in
the data rather than assumed.

Gates.
  ``relations``    the three block identities hold and the dead -> live block is zero.
  ``permutation``  reversing the basis order inside each block cannot change the answer.
  ``ranks``        free ranks equal round 88's ``H_*(L)`` ranks, which is ``D (x) Q = 0``.
  ``odd``          odd-primary parts equal round 88's ``H_*(L)`` odd-primary parts.
  ``mod2``         the mod-2 Betti numbers equal round 88's independent computation.
  ``calibration``  the trivial subgroup of the doily gives ``C_H = C`` and reproduces
                   round 84's published homology of the full complex.

``uct_defect`` is recorded but never gated: the universal coefficient formula does not
hold on a complex that is not degreewise free, and the defect is a measure of exactly
that.  Round 88 recorded the same phenomenon as a negative ``t_k``.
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
sys.path.insert(0, R86)
sys.path.insert(0, R88)
sys.path.insert(0, HERE)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


C82 = _load("capchar89", os.path.join(R82, "capchar.py"))
M65 = _load("morse89", os.path.join(R65, "morse.py"))
import transfer as T  # noqa: E402
import blocks as B  # noqa: E402
import integral as I  # noqa: E402

BOARDS = ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)")
PRIMES = (2, 3, 5, 7, 11, 13)
CALIBRATION_BOARDS = ("doily", "GQ(2,4)")
CALIBRATION_LIMIT = 200
CELL_BUDGET = 700
SMALL_FREE_LIMIT = 80
PERMUTE_LIMIT = 120


def fail(message, *args):
    raise RuntimeError("%s: %r" % (message, args))


def odd_part(rows):
    """Odd-primary part of a homology vector, as ``{degree: {prime: {exponent: count}}}``."""
    out = {}
    for degree, _free, factors in rows:
        per_prime = {}
        for prime in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
            counts = I.prime_primary(factors, prime)
            if counts:
                per_prime[str(prime)] = counts
        if per_prime:
            out[str(degree)] = per_prime
    return out


def published_homology(entry):
    """Round 84's row as ``[[degree, betti, torsion]]``."""
    torsion = [value for value in (entry["torsion"] or []) if value > 1]
    return [[k, entry["betti"][k], torsion if k == 0 else []]
            for k in range(len(entry["betti"]))]


def analyse(name, side, levels, label, gens, order, stored):
    started = time.time()
    record = B.blocks(levels, gens)
    relations = B.relations(record, levels)
    if (relations["A_squared"] or relations["E_squared"]
            or relations["E_B_plus_B_A"] or relations["C_entries"]):
        fail("the block complex does not square to zero", name, label, relations)
    live, dead = record["live_counts"], record["dead_counts"]
    count, diffs = I.chain_matrices(record)
    # the Smith form is pure Python, so the budget is on the total number of cells
    computed = sum(count) <= (CELL_BUDGET if any(dead) else SMALL_FREE_LIMIT)
    permutation_checked = False
    if computed:
        rows = I.homology_from(count, diffs, live, dead)
        if max(count) <= PERMUTE_LIMIT:
            _permuted_count, permuted, _maps = I.permuted_differentials(
                diffs, live, dead, reverse=True)
            if I.homology_from(count, permuted, live, dead) != rows:
                fail("the homology depends on the order of the basis", name, label)
            permutation_checked = True
        route = "computed"
    elif not any(dead):
        # D = 0, so C_H = L on the nose and round 88's free-complex answer is the
        # integral answer.  Recording that as an identity is honest; pretending to have
        # run a Smith form we did not run would not be.
        rows = [list(row) for row in stored["live_homology"]]
        route = "identity dead-free"
    else:
        rows = None
        route = "skipped too large"
    betti_f2 = I.betti_f2_sparse(record)
    if rows is not None:
        integral_betas = [row[1] for row in rows]
        if integral_betas != stored["live_betas"]:
            fail("free ranks disagree with round 88's H_*(L)", name, label,
                 integral_betas, stored["live_betas"])
        mine_odd = odd_part(rows)
        their_odd = odd_part(stored["live_homology"])
        if mine_odd != their_odd:
            fail("odd-primary parts disagree with round 88's H_*(L)", name, label,
                 mine_odd, their_odd)
    if betti_f2 != stored["betti_f2_combined"]:
        fail("mod-2 Betti numbers disagree with round 88", name, label,
             betti_f2, stored["betti_f2_combined"])
    same_as_live = rows == [list(row) for row in stored["live_homology"]]
    row = {
        "subgroup": label,
        "order": order,
        "live_counts": live,
        "dead_counts": dead,
        "chain_ranks": count,
        "relations": relations,
        "route": route,
        # on the dead-free identity route rows is round 88's own H_*(L), so the rank and
        # odd-part comparisons below compare a vector with itself; they are recorded but
        # they are not evidence, and the aggregate counts them separately
        "gates_meaningful": route == "computed",
        "permutation_checked": permutation_checked,
        "integral_homology": rows,
        "integral_betas": [r[1] for r in rows] if rows else None,
        "integral_prime_parts": [I.prime_parts(r[2]) for r in rows] if rows else None,
        "odd_torsion": odd_part(rows) if rows else None,
        "live_homology": stored["live_homology"],
        "invariant_homology": stored["invariant_homology"],
        "integral_equals_live": same_as_live,
        "integral_equals_invariant": (rows == [list(r) for r in stored["invariant_homology"]]
                                      if rows else None),
        "betti_f2_integral": betti_f2,
        "betti_f2_stored": stored["betti_f2_combined"],
        "uct_defect": ([a - b for a, b in zip(betti_f2, I.uct_prediction(rows))]
                       if rows else None),
        "elapsed_seconds": round(time.time() - started, 3),
    }
    print("  %-24s live=%-13s dead=%-13s %-9s C_H=%s"
          % ("%s/%s/%s" % (name, side, label), live, dead, route, rows))
    return row


def calibration(published, name, side, levels, n_points):
    """Trivial subgroup: ``C_H`` is the honest complex, so round 84 must be reproduced."""
    counts = [len(level) for level in levels]
    if max(counts) > CALIBRATION_LIMIT:
        return {"skipped": "too large", "counts": counts}
    record = B.blocks(levels, [tuple(range(n_points))])
    if any(record["dead_counts"]):
        fail("the trivial subgroup produced a dead orbit", name, side)
    rows = I.homology_rows(record)
    expect = published["boards"]["%s/%s" % (name, side)]
    if rows != published_homology(expect):
        fail("the trivial subgroup does not reproduce round 84", name, side, rows,
             published_homology(expect))
    return {"counts": counts, "rows": rows, "matches_round84": True}


def _timing_free(value):
    if isinstance(value, dict):
        return {key: _timing_free(item) for key, item in value.items()
                if key != "elapsed_seconds"}
    if isinstance(value, list):
        return [_timing_free(item) for item in value]
    return value


def main():
    started = time.time()
    with open(os.path.join(R86, "output", "transfer.json")) as handle:
        json.load(handle)  # round 86 must be present; its rows are read by round 88
    with open(os.path.join(R88, "output", "blocks.json")) as handle:
        blocks_artifact = json.load(handle)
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
            roster.append(("Sylow%d" % prime, T.generators_for(found["elements"], n),
                           found["order"]))
        entry = {"board": name, "group_order": order, "sides": {}}
        for side, level_list in (("delta", levels), ("M", m_levels)):
            print("== %s/%s" % (name, side))
            stored_rows = {row["subgroup"]: row
                           for row in blocks_artifact["boards"][name]["sides"][side]["rows"]}
            entry["sides"][side] = {
                "f_vector": [len(level) for level in level_list],
                "rows": [analyse(name, side, level_list, label, gens, sub_order,
                                 stored_rows[label])
                         for label, gens, sub_order in roster],
                "calibration": (calibration(published, name, side, level_list, n)
                                if name in CALIBRATION_BOARDS else {"skipped": "board"}),
            }
        boards[name] = entry
        print("-- %s done %.1fs" % (name, time.time() - started))
    rows = [row for entry in boards.values()
            for side in entry["sides"].values() for row in side["rows"]]
    known = [row for row in rows if row["integral_homology"] is not None]
    aggregate = {
        "rows": len(rows),
        "rows_computed_exactly": sum(1 for row in rows if row["route"] == "computed"),
        "rows_by_dead_free_identity": sum(
            1 for row in rows if row["route"] == "identity dead-free"),
        "rows_skipped": sum(1 for row in rows if row["route"] == "skipped too large"),
        "rows_permutation_checked": sum(
            1 for row in rows if row["permutation_checked"]),
        "rows_with_dead_orbits": sum(1 for row in rows if any(row["dead_counts"])),
        "rows_where_integral_equals_live": sum(
            1 for row in known if row["integral_equals_live"]),
        "rows_where_integral_equals_invariant": sum(
            1 for row in known if row["integral_equals_invariant"]),
        "rows_with_odd_torsion_in_C_H": sum(1 for row in known if row["odd_torsion"]),
        "rows_with_two_torsion_in_C_H": sum(
            1 for row in known if any(n % 2 == 0 for r in row["integral_homology"]
                                      for n in r[2])),
        "rows_with_torsion_in_C_H": sum(
            1 for row in known if any(r[2] for r in row["integral_homology"])),
        "odd_parts_agree": sum(
            1 for row in known if row["odd_torsion"] == odd_part(row["live_homology"])),
        "odd_parts_agree_computed": sum(
            1 for row in known if row["gates_meaningful"]
            and row["odd_torsion"] == odd_part(row["live_homology"])),
        "odd_parts_agree_by_identity": sum(
            1 for row in known if not row["gates_meaningful"]),
        "ranks_agree": sum(
            1 for row in known if row["integral_betas"]
            == [r[1] for r in row["live_homology"]]),
        "ranks_agree_computed": sum(
            1 for row in known if row["gates_meaningful"]
            and row["integral_betas"] == [r[1] for r in row["live_homology"]]),
        "rows_with_meaningful_gates": sum(
            1 for row in known if row["gates_meaningful"]),
        "odd_parts_agree_with_dead_orbits": sum(
            1 for row in known if row["gates_meaningful"]
            and any(row["dead_counts"])
            and row["odd_torsion"] == odd_part(row["live_homology"])),
        "rows_computed_with_dead_orbits": sum(
            1 for row in known if row["gates_meaningful"] and any(row["dead_counts"])),
        "mod2_agree": sum(1 for row in rows
                          if row["betti_f2_integral"] == row["betti_f2_stored"]),
        "uct_nonzero_rows": sum(1 for row in known if any(row["uct_defect"])),
        "largest_uct_defect": max([abs(value) for row in known
                                   for value in row["uct_defect"]] or [0]),
        "calibrations": sum(
            1 for entry in boards.values() for side in entry["sides"].values()
            if side["calibration"].get("matches_round84")),
        "dead_orbits_total": sum(sum(row["dead_counts"]) for row in rows),
        "live_orbits_total": sum(sum(row["live_counts"]) for row in rows),
    }
    payload = {
        "round": 89,
        "aggregate": aggregate,
        "what": "H_*(C_H) computed integrally for the first time, by giving every chain "
                "group its modulus 0 on live orbits and 2 on dead ones; the odd-primary "
                "parts of H_*(C_H) and H_*(L) really do agree, which round 88 could only "
                "assert",
        "boards": boards,
    }
    digest = hashlib.sha256(json.dumps(_timing_free(payload), sort_keys=True,
                                       default=str).encode()).hexdigest()
    payload["digest"] = digest
    payload["elapsed_seconds"] = round(time.time() - started, 2)
    outdir = os.path.join(HERE, "output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "integral.json"), "w") as handle:
        json.dump(payload, handle, indent=1, sort_keys=True)
    print("digest", digest, "elapsed", payload["elapsed_seconds"])
    for key in sorted(aggregate):
        print("  %-40s %s" % (key, aggregate[key]))


if __name__ == "__main__":
    main()
