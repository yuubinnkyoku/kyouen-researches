"""Round 97 driver: the exact type of ``H_*(C_H)`` in every degree of every row.

Two gates, on data that neither this round nor round 96 produced:

  type gate  -- reproduce round 89's stored exact ``actual_torsion`` and ``actual_rank``
                on the fourteen rows it managed.  Same engine, but a three-degree window
                instead of the whole complex, so this is a regression check on the window;
  order gate -- ``v_2`` of the 2-part must equal round 96's ``Omega_k - r_k + c_k``, which
                is computed from the small complex ``L`` plus mod-2 ranks.  A different
                object by a different route; agreement is evidence both are right.

What is new is the two rows round 89 skipped on a cell budget -- the two ``H(3,4)``
Sylow-2 rows, the widest in the programme.  Their types have never been computed; only their
orders, in round 96.  Round 98 audit: the two ``W(3,3)`` Sylow-2 rows were computed by round
89 and belong to the 90/90 gate.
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
import pairwise as P  # noqa: E402

OUTPUT = os.path.join(HERE, "output", "types.json")
ROUND93 = os.path.join(EXPERIMENTS, "w3q-cone-repair-20261211")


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


def two_exponent(factors):
    return sum(value.bit_length() - 1 for value in P.two_part(factors))


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else None
    started = time.time()
    source = load_json(os.path.join(ROUND93, "output", "repair.json"))
    gates = {"degrees": 0, "type_tests": 0, "type_ok": 0, "rank_tests": 0, "rank_ok": 0,
             "order_tests": 0, "order_ok": 0, "new_degrees": 0, "rows": 0}
    failures = []
    rows = []
    for name in O.M91.BOARDS:
        if only and name != only:
            continue
        levels, point_levels = O.M91.M65.board_complexes(name)
        for side, level_list in (("delta", levels), ("M", point_levels)):
            for label, gens, sub_order in roster_for(name):
                stored_row = None
                for candidate in source["boards"][name]["sides"][side]["rows"]:
                    if candidate.get("subgroup") == label:
                        stored_row = candidate
                if not stored_row or "degrees" not in stored_row:
                    continue
                by_degree = {item["degree"]: item for item in stored_row["degrees"]}
                clock = time.time()
                record = O.M91.B.blocks(level_list, gens)
                built = round(time.time() - clock, 1)
                known = bool(stored_row.get("integral_known"))
                checks = []
                print("[%s/%s/%s] built %.1fs degrees %d known=%s"
                      % (name, side, label, built, len(record["live_counts"]), known),
                      flush=True)
                for degree in sorted(by_degree):
                    stored = by_degree[degree]
                    clock = time.time()
                    factors, free = P.degree_type(record, degree)
                    spent = round(time.time() - clock, 2)
                    gates["degrees"] += 1
                    exact_two = two_exponent(factors)
                    expected = None
                    omega = sum(value.bit_length() - 1
                                for value in P.two_part(stored.get("live_torsion") or []))
                    hit = stored.get("hit")
                    coker = stored.get("coker_dimension")
                    if hit is not None and coker is not None:
                        gates["order_tests"] += 1
                        expected = omega - hit + coker
                        gates["order_ok"] += int(expected == exact_two)
                        if expected != exact_two:
                            failures.append(("order", name, side, label, degree,
                                             exact_two, expected))
                    stored_factors = stored.get("actual_torsion")
                    stored_free = stored.get("actual_rank")
                    if stored_factors is not None:
                        gates["type_tests"] += 1
                        same = [int(v) for v in stored_factors] == [int(v) for v in factors]
                        gates["type_ok"] += int(same)
                        if not same:
                            failures.append(("type", name, side, label, degree,
                                             list(factors), list(stored_factors)))
                        gates["rank_tests"] += 1
                        gates["rank_ok"] += int(free == stored_free)
                        if free != stored_free:
                            failures.append(("rank", name, side, label, degree, free,
                                             stored_free))
                    else:
                        gates["new_degrees"] += 1
                    checks.append({
                        "degree": degree,
                        "factors": [int(v) for v in factors],
                        "free": free,
                        "two_part": [int(v) for v in P.two_part(factors)],
                        "two_exponent": exact_two,
                        "elementary": P.elementary(P.two_part(factors)),
                        "shadow": list(P.shadow(P.two_part(factors))),
                        "repeated_odd": P.type_summary(factors)["repeated_odd"],
                        "stored_factors": None if stored_factors is None
                        else [int(v) for v in stored_factors],
                        "order_formula": expected,
                        "seconds": spent,
                    })
                    print("    degree %d %s free %d  %.2fs" % (degree, factors, free, spent),
                          flush=True)
                rows.append({"board": name, "side": side, "subgroup": label,
                             "order": sub_order, "integral_known": known,
                             "degrees": checks, "build_seconds": built})
                gates["rows"] += 1
    payload = {
        "round": 97,
        "rows": rows,
        "gates": gates,
        "failures": failures,
        "elapsed_seconds": round(time.time() - started, 1),
    }
    blob = json.dumps({k: v for k, v in payload.items() if k != "elapsed_seconds"},
                      sort_keys=True, separators=(",", ":")).encode()
    payload["digest"] = hashlib.sha256(blob).hexdigest()[:8]
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w") as handle:
        json.dump(payload, handle, indent=1, sort_keys=True)
    print("\nrows %d degrees %d (new %d)" % (gates["rows"], gates["degrees"],
                                             gates["new_degrees"]))
    print("type %d/%d  rank %d/%d  order %d/%d"
          % (gates["type_ok"], gates["type_tests"], gates["rank_ok"], gates["rank_tests"],
             gates["order_ok"], gates["order_tests"]))
    for failure in failures:
        print("FAIL", failure)
    print("elapsed %.1f s digest %s" % (payload["elapsed_seconds"], payload["digest"]))
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
