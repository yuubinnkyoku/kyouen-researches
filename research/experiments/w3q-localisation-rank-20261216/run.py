"""Round 101 driver: the localisation splitting, and the odd-Sylow coinvariant rows.

Five gates, four of them on data this round does not produce.

  calibration -- re-run the sixteen rows of rounds 93/97 and reproduce their exact
                 invariant factors and free ranks degree by degree (108 degrees).  Same
                 engine, so this is a regression check on the roster and the window;
  rank        -- ``rank H_k(C^H) = rank H_k(C_H)`` against round 86's *invariant* rows,
                 which are built from the fixed subcomplex by a different module.  The
                 theorem says this holds for every row, so the sixteen odd rows are new;
  support     -- every torsion prime of a row divides that row's ``|H|``;
  localisation-- for ``q`` not dividing ``|H|``, ``dim H_*(C_H ; F_q)`` equals universal
                 coefficients applied to round 86's *integral* invariant type.  An
                 isomorphism test, not a rank test.  ``q = 101`` divides no group order in
                 the roster, so it gives the rank half of the test on *every* row, including
                 the two whose exact type is out of budget this round;
  residual    -- the live block of ``d^2`` is zero modulo every ``q`` it is read under, so
                 ``(x) F_q`` really is a complex.

The odd rows are the point.  ``Sylow3`` has order 81 and ``Sylow5`` order 5; both exist in
the roster of rounds 93 and 97 and neither was ever filled, because both rounds looked the
row up among round 89's stored answers and skipped a row with none.

Two rows are out of reach of the exact-type engine: an orbit of ``Sylow5`` has five cells,
so ``H(3,4)/M/Sylow5`` has 20429 live generators in nine degrees (widest 6844) against
813 for the same board's ``Sylow2``.  Those two rows carry the cheap gates only, and their
types are recorded as open.
"""

import hashlib
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
EXPERIMENTS = os.path.dirname(HERE)
for extra in ("w3q-type-obstruction-20261211", "w3q-torsion-type-20261211",
              "w3q-coinvariant-integral-20261211"):
    sys.path.insert(0, os.path.join(EXPERIMENTS, extra))
sys.path.insert(0, HERE)

import integral as I  # noqa: E402
import localise as L  # noqa: E402
import obstruct as O  # noqa: E402
import pairwise as P  # noqa: E402

R86 = os.path.join(EXPERIMENTS, "w3q-transfer-lattice-20261211", "output", "transfer.json")
R97 = os.path.join(EXPERIMENTS, "w3q-torsion-type-20261211", "output", "types.json")
OUTPUT = os.path.join(HERE, "output", "localisation.json")

PROBES = (2, 3, 5, 7, 101)
CHAIN_RANK_BUDGET = 900
RESIDUAL_BUDGET = 900
MODQ_BUDGET = 7000
TYPING_BUDGET = 1200


def load_json(path):
    with open(path) as handle:
        return json.load(handle)


def digest_of(value):
    payload = json.dumps(value, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:8]


def invariant_rows():
    """Round 86's ``H_*(C^H)`` as ``[[degree, free rank, invariant factors], ...]``."""
    stored = load_json(R86)
    out = {}
    for name, board in stored["boards"].items():
        for side, entry in board["sides"].items():
            for label, row in entry["rows"].items():
                out[(name, side, label)] = [[int(degree), int(rank), list(factors)]
                                            for degree, rank, factors in row["homology"]]
    return out


def stored_types():
    """Round 97's exact ``(factors, free)`` per degree, keyed like ``invariant_rows``."""
    stored = load_json(R97)
    out = {}
    for row in stored["rows"]:
        out[(row["board"], row["side"], row["subgroup"])] = {
            int(item["degree"]): ([int(value) for value in item["factors"]], int(item["free"]))
            for item in row["degrees"]}
    return out


def roster_for(name):
    group = O.M91.C82.board_group(name)
    elements, n = group["elements"], group["n"]
    order = len(elements)
    roster = [("G", O.M91.C82.generators_for(elements, n), order)]
    for prime in O.M91.PRIMES:
        if order % prime:
            continue
        found = O.M91.T.sylow_subgroup(elements, n, prime)
        roster.append(("Sylow%d" % prime,
                       O.M91.T.generators_for(found["elements"], n), found["order"]))
    return roster


def check_row(name, side, label, gens, sub_order, levels, exact, published, gates, failures):
    clock = time.time()
    record = O.M91.B.blocks(levels, gens)
    built = round(time.time() - clock, 1)
    counts = record["live_counts"]
    dead_total = sum(record["dead_counts"])
    widest = max(counts)

    if widest <= TYPING_BUDGET:
        clock = time.time()
        types = P.all_types(record)
        typed = round(time.time() - clock, 1)
    else:
        types = []
        typed = None
        gates["type_skipped"] += 1

    reference = exact.get((name, side, label)) or []
    group_primes = L.prime_support([sub_order])
    direct = {}
    for prime in PROBES:
        if widest <= MODQ_BUDGET:
            clock = time.time()
            direct[prime] = L.betti_mod_q(record, prime)
            gates["modq_seconds"] = round(gates["modq_seconds"] + time.time() - clock, 1)
        else:
            direct[prime] = []
            gates["modq_skipped"] += 1
        if widest <= RESIDUAL_BUDGET:
            residual = L.complex_residual(record, prime)
            gates["residual"] += residual
            if residual:
                failures.append(("residual", name, side, label, prime, residual))
        else:
            gates["residual_skipped"] += 1

    if types:
        degrees = [(degree, [int(value) for value in factors], free)
                   for degree, factors, free in types]
    else:
        # no exact type: still run the mod-q gates over the degrees round 86 recorded
        degrees = [(int(degree), None, None) for degree, _rank, _f in reference]

    items = []
    torsion_primes = set()
    for degree, factors, free in degrees:
        if factors is not None:
            torsion_primes |= L.prime_support(factors)
        item = {"degree": degree}
        if factors is not None:
            item["free"] = free
            item["factors"] = factors
        predicted = [int(rank) for index, rank, _f in reference if int(index) == degree]
        if predicted and free is not None:
            gates["rank_tests"] += 1
            gates["rank_ok"] += int(predicted[0] == free)
            item["predicted_free"] = predicted[0]
            if predicted[0] != free:
                failures.append(("rank", name, side, label, degree, free, predicted[0]))
        for prime in PROBES:
            direct_value = direct[prime][degree] if degree < len(direct[prime]) else None
            item["mod%d" % prime] = direct_value
            if not reference or degree >= len(reference):
                continue
            prediction = L.uct_betti(reference, prime)[degree]
            if sub_order % prime:
                gates["localisation_tests"] += 1
                gates["localisation_ok"] += int(direct_value == prediction)
                if direct_value != prediction:
                    failures.append(("localisation", name, side, label, prime, degree,
                                     direct_value, prediction))
                item["predict%d" % prime] = prediction
            else:
                gates["control_tests"] += 1
                gates["control_mismatch"] += int(direct_value != prediction)
                item["control%d" % prime] = prediction
        items.append(item)

    if types:
        supported = L.supported_in(sorted(torsion_primes), group_primes)
        gates["support_tests"] += len(degrees)
        gates["support_ok"] += len(degrees) if supported else 0
        if not supported:
            failures.append(("support", name, side, label, sorted(torsion_primes), sub_order))

    entry = {"board": name, "side": side, "subgroup": label, "order": sub_order,
             "degrees": items, "dead_orbits": dead_total, "widest_live": widest,
             "build_seconds": built, "type_seconds": typed,
             "torsion_primes": sorted(torsion_primes), "group_primes": sorted(group_primes),
             "live_counts": list(counts)}
    # only on a free row is ``chain_matrices`` the honest integer matrix: a dead row
    # stores the *parity* of its coefficients, so a rank read off it is not a rank.
    # Round 93 gates the modulus rows through its own ``chain_rank_gate``.
    if widest <= CHAIN_RANK_BUDGET and dead_total == 0:
        count, diffs = I.chain_matrices(record)
        violations = L.chain_rank_violations(count, diffs)
        gates["chain_rank_tests"] += 1
        gates["chain_rank_violations"] += violations
        entry["chain_rank_violations"] = violations
    elif widest <= CHAIN_RANK_BUDGET:
        gates["chain_rank_skipped_modulus"] += 1
    if label in ("Sylow3", "Sylow5"):
        gates["odd_rows"] += 1
        gates["odd_degrees"] += len(degrees) if types else 0
        gates["odd_dead_orbits"] += dead_total
        if types:
            gates["odd_rows_typed"] += 1

    reference_degrees = published.get((name, side, label))
    if reference_degrees:
        for item in items:
            stored = reference_degrees.get(item["degree"])
            if not stored or "factors" not in item:
                continue
            gates["calibration_type_tests"] += 1
            gates["calibration_type_ok"] += int(stored[0] == item["factors"])
            if stored[0] != item["factors"]:
                failures.append(("calibration_type", name, side, label, item["degree"],
                                 item["factors"], stored[0]))
            gates["calibration_rank_tests"] += 1
            gates["calibration_rank_ok"] += int(stored[1] == item["free"])
            if stored[1] != item["free"]:
                failures.append(("calibration_rank", name, side, label, item["degree"],
                                 item["free"], stored[1]))

    print("[%s/%s/%s] order=%d dead=%d widest=%d degrees=%d build=%.1fs type=%s"
          % (name, side, label, sub_order, dead_total, widest, len(items), built, typed),
          flush=True)
    return entry


def main():
    started = time.time()
    exact = invariant_rows()
    published = stored_types()
    gates = {"calibration_type_tests": 0, "calibration_type_ok": 0,
             "calibration_rank_tests": 0, "calibration_rank_ok": 0,
             "rank_tests": 0, "rank_ok": 0,
             "support_tests": 0, "support_ok": 0,
             "localisation_tests": 0, "localisation_ok": 0,
             "control_tests": 0, "control_mismatch": 0,
             "residual": 0, "chain_rank_tests": 0, "chain_rank_violations": 0,
             "chain_rank_skipped_modulus": 0,
             "odd_rows": 0, "odd_rows_typed": 0, "odd_degrees": 0, "odd_dead_orbits": 0,
             "modq_seconds": 0.0, "modq_skipped": 0, "residual_skipped": 0,
             "type_skipped": 0}
    failures = []
    rows = []
    for name in O.M91.BOARDS:
        levels, point_levels = O.M91.M65.board_complexes(name)
        for side, level_list in (("delta", levels), ("M", point_levels)):
            for label, gens, sub_order in roster_for(name):
                rows.append(check_row(name, side, label, gens, sub_order, level_list,
                                      exact, published, gates, failures))

    payload = {"round": "101",
               "what": "localisation splitting; odd-Sylow coinvariant rows",
               "gates": gates, "failures": failures, "rows": rows,
               "elapsed_seconds": round(time.time() - started, 1)}
    payload["digest"] = digest_of({key: value for key, value in payload.items()
                                   if key != "elapsed_seconds"})
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w") as handle:
        json.dump(payload, handle, indent=1, sort_keys=True)
    for key in sorted(gates):
        print("  %-24s %s" % (key, gates[key]))
    print("failures %d  digest %s  elapsed %.1fs"
          % (len(failures), payload["digest"], payload["elapsed_seconds"]))
    for failure in failures[:20]:
        print("   FAIL", failure)


if __name__ == "__main__":
    main()
