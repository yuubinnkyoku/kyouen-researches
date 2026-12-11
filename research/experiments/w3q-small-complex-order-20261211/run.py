"""Round 96 driver: the exact 2-primary order, and the repair of round 95's corollary.

Two independent bodies of stored data are compared, neither of them recomputed here:

    repair.json    (round 93)  live_torsion, hit, kernel_order, coker_dimension,
                               delta_rank, actual_torsion, predicted_order
    connecting.json (round 95) even_torsion, rank_delta, free_hit, coker_dim, beta

The formula under test, for every degree ``k``,

    v_2 |tor H_k(C_H)| = Omega_k - r_k + c_k,

with ``Omega_k = v_2 |tor H_k(L)|`` (the exponent *sum*), ``r_k = dim delta_k(T_k)`` and
``c_k = dim H_k(D;F_2) - rank delta_(k+1)``.  In round 93's vocabulary ``Omega_k`` is the
2-valuation of ``live_torsion``, ``r_k`` is ``hit`` and ``c_k`` is ``coker_dimension``, so
the formula is the identity ``v_2(actual_torsion) = v_2(kernel_order) + coker_dimension``
that round 93 already satisfied.

Gate A re-derives ``Omega``, ``hit``, ``coker`` and ``rank delta`` from the blocks for the
rows small enough to diagonalise here, which is what shows that the stored fields mean
what the formula needs.  Gate B is the formula itself on every stored degree.

The correction census lists every degree where round 95's
``(t_k - rank delta_k) + c_k`` differs from the exact answer, together with the cause:
the exponent excess ``e_k = Omega_k - t_k`` (an invariant factor of 4 or more) or the free
summand (``rank delta_k > t_k``).
"""

import hashlib
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
EXPERIMENTS = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(EXPERIMENTS, "w3q-type-obstruction-20261211"))
sys.path.insert(0, HERE)

import obstruct as O  # noqa: E402
import orders as R  # noqa: E402

OUTPUT = os.path.join(HERE, "output", "orders.json")
ROUND93 = os.path.join(EXPERIMENTS, "w3q-cone-repair-20261211")
ROUND95 = os.path.join(EXPERIMENTS, "w3q-connecting-block-20261211")
DEFAULT_LIMIT = 60


def load_json(path):
    with open(path) as handle:
        return json.load(handle)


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


def two_valuation(value):
    return R.two_valuation(value)


def two_part_of(factors):
    """``(exponent sum, number of even factors)`` of a list of invariant factors."""
    if not factors:
        return 0, 0
    exponent = 0
    count = 0
    for value in factors:
        power = two_valuation(value)
        if power:
            exponent += power
            count += 1
    return exponent, count


def exact_two(row):
    """The exact 2-valuation of round 89's torsion, when round 93 stored one."""
    torsion = row.get("actual_torsion")
    if torsion is None:
        return None
    return two_part_of(torsion)[0] if torsion else 0


def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_LIMIT
    started = time.time()
    source93 = load_json(os.path.join(ROUND93, "output", "repair.json"))
    source95 = load_json(os.path.join(ROUND95, "output", "connecting.json"))
    gates = {"degrees": 0, "exact_degrees": 0, "formula_ok": 0, "predicted_ok": 0,
             "lower_ok": 0, "impl_tests": 0, "impl_ok": 0, "impl_rows": 0,
             "impl_skipped": 0, "exponent_gap": 0, "free_gap": 0}
    failures = []
    correction = []
    rows = []
    for name in O.M91.BOARDS:
        levels, point_levels = O.M91.M65.board_complexes(name)
        for side, level_list in (("delta", levels), ("M", point_levels)):
            for label, gens, sub_order in roster_for(name):
                published = {row["subgroup"]: row
                             for row in source93["boards"][name]["sides"][side]["rows"]}
                stored_row = published.get(label) or {}
                if "degrees" not in stored_row:
                    continue
                records = {row["subgroup"]: row for row in
                           (source95["boards"].get(name, {}).get("sides", {})
                            .get(side, []) or [])}
                flat = {item["degree"]: item
                        for item in (records.get(label) or {}).get("degrees", [])}
                by_degree = {item["degree"]: item for item in stored_row["degrees"]}
                live_counts = (records.get(label) or {}).get("live_counts") or []
                report = None
                if limit and live_counts and max(live_counts) <= limit:
                    try:
                        record = O.M91.B.blocks(level_list, gens)
                        clock = time.time()
                        report = R.analyse(record)
                        build = round(time.time() - clock, 2)
                        gates["impl_rows"] += 1
                    except Exception as error:  # a row we cannot build is a skip, not a pass
                        failures.append(("build", name, side, label, repr(error)))
                elif limit:
                    gates["impl_skipped"] += 1
                checks = []
                for degree in sorted(by_degree):
                    stored = by_degree[degree]
                    gates["degrees"] += 1
                    omega, count = two_part_of(stored.get("live_torsion") or [])
                    hit = stored.get("hit")
                    coker = stored.get("coker_dimension")
                    if hit is None or coker is None:
                        continue
                    predicted = omega - hit + coker
                    exact = exact_two(stored)
                    if exact is None:
                        expected = two_valuation(stored["predicted_order"])
                        gates["predicted_ok"] += int(predicted == expected)
                        if predicted != expected:
                            failures.append(("predicted", name, side, label, degree,
                                             predicted, expected))
                        coverage = "predicted"
                    else:
                        gates["exact_degrees"] += 1
                        gates["formula_ok"] += int(predicted == exact)
                        if predicted != exact:
                            failures.append(("formula", name, side, label, degree,
                                             predicted, exact))
                        gates["lower_ok"] += int(exact >= coker)
                        coverage = "exact"
                    # round 95's version, for the correction census
                    t = stored.get("even_torsion")
                    if t is None and degree in flat:
                        t = flat[degree].get("even_torsion")
                    rank = stored.get("delta_rank")
                    if t is not None and rank is not None:
                        old = t - rank + coker
                        if old != predicted:
                            correction.append({
                                "board": name, "side": side, "subgroup": label,
                                "degree": degree, "even_factors": t, "omega": omega,
                                "exponent_excess": omega - t, "rank_delta": rank,
                                "hit": hit, "coker_dim": coker,
                                "round95": old, "exact_formula": predicted,
                                "exact": exact,
                            })
                            if omega > t:
                                gates["exponent_gap"] += 1
                            if rank > t:
                                gates["free_gap"] += 1
                    # Gate A on the rows small enough to rebuild here
                    if report is not None:
                        mine = report["degrees"][degree]
                        gates["impl_tests"] += 1
                        good = (mine["omega"] == omega and mine["r"] == hit
                                and mine["coker_dim"] == coker
                                and mine["rank_delta"] == rank)
                        gates["impl_ok"] += int(good)
                        if not good:
                            failures.append(("impl", name, side, label, degree,
                                             (mine["omega"], mine["r"], mine["coker_dim"],
                                              mine["rank_delta"]),
                                             (omega, hit, coker, rank)))
                    checks.append({"degree": degree, "omega": omega, "t": t, "hit": hit,
                                   "coker_dim": coker, "rank_delta": rank,
                                   "predicted": predicted, "exact": exact,
                                   "coverage": coverage})
                rows.append({"board": name, "side": side, "subgroup": label,
                             "order": sub_order, "rebuilt": report is not None,
                             "degrees": checks})
    payload = {
        "round": 96,
        "limit": limit,
        "rows": rows,
        "gates": gates,
        "failures": failures,
        "correction": correction,
        "elapsed_seconds": round(time.time() - started, 2),
    }
    blob = json.dumps({k: v for k, v in payload.items() if k != "elapsed_seconds"},
                      sort_keys=True, separators=(",", ":")).encode()
    payload["digest"] = hashlib.sha256(blob).hexdigest()[:8]
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w") as handle:
        json.dump(payload, handle, indent=1, sort_keys=True)
    print("rows %d degrees %d (exact %d) rebuilt %d skipped %d"
          % (len(rows), gates["degrees"], gates["exact_degrees"], gates["impl_rows"],
             gates["impl_skipped"]))
    print("formula %d/%d  predicted %d  lower %d/%d  impl %d/%d"
          % (gates["formula_ok"], gates["exact_degrees"], gates["predicted_ok"],
             gates["lower_ok"], gates["exact_degrees"], gates["impl_ok"],
             gates["impl_tests"]))
    print("correction degrees %d (exponent excess %d, free summand %d)"
          % (len(correction), gates["exponent_gap"], gates["free_gap"]))
    for failure in failures:
        print("FAIL", failure)
    print("elapsed %.1f s digest %s" % (payload["elapsed_seconds"], payload["digest"]))
    print("--- degrees where round 95's count formula is not the answer ---")
    for item in correction:
        print("%(board)s/%(side)s/%(subgroup)s degree %(degree)d: t=%(even_factors)d "
              "Omega=%(omega)d e=%(exponent_excess)d rank=%(rank_delta)d "
              "hit=%(hit)d c=%(coker_dim)d round95=%(round95)d "
              "exact=%(exact_formula)d" % item)
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
