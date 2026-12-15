"""Round 103: the exponent of coinvariant torsion is bounded by the group order.

Round 102 left one conjecture open: for ``P`` cyclic of prime order and ``H_*(C)``
torsion-free, the coinvariant torsion appeared to be elementary (``(Z/p)^t``, never
``Z/p^2``), on the strength of 1770 filtered cases and no mechanism.  This file tests
the mechanism.

Claim.  Let ``G`` be a finite group and ``C`` a complex of ZG-modules, finitely
generated and free as abelian groups in each degree, with ``H_k(C)`` torsion-free.  Then
``tor H_k(C_G)`` is annihilated by ``|G|``.

Proof, recorded here because the code is a test of it and not a substitute:

    write n = |G|, N = sum_g g in ZG, I = ker(aug: ZG -> Z).  Then N - n in I, and
    N I = 0.  A cycle of C_G lifts to a chain c with d c in I C, so
        d(N c) = N d(c) in N I C = 0,
    i.e. N c is a cycle of C, and n [c] = [N c] in C_G because n - N in I.  Hence
    n H_k(C_G) lies in the image of H_k(C) -> H_k(C_G), which is a quotient of the free
    abelian group H_k(C) and therefore free.  So n kills the torsion.

The proof is sharp: the norm complex ``C = (ZG --N--> ZG)`` has free homology
(``H_0 = Z``, ``H_1 = ker N``) while ``C_G = (Z --n--> Z)``, so ``H_0(C_G) = Z/n``.
The same witness attains the bound on the invariant side, where the statement is
``tor H_k(C^G)`` is annihilated by ``|G|``: the proof there is the fixed-point version
(``n x = N x`` for a fixed chain) together with ``ker(H_k(C^G) -> H_k(C))`` being
n-killed -- see the item.

Gates in this driver:

    A  census rows with torsion-free H_*(C): every coinvariant factor divides |G|
    B  every census row: every factor divides |G| * exp(tor H_k(C)); the rows that
       fail the plain |G| bound are the evidence that the hypothesis is load-bearing
    C  norm complex of each group: H_*(C) free and coinvariant exponent exactly |G|
    D  the two published tables (32 invariant rows from round 86, 32 coinvariant rows
       from round 101): every factor divides the order of its subgroup
    E  the round-102 control [[N,0],[1,N]] over C_3 still produces Z/9 with torsion in
       H_*(C), so gate A is not a dead test

Audit note.  Round 102's ``exponent.py`` never checked ``d^2 = 0``: for its three-term
shapes most draws were not complexes at all, so its "4328 trials" overstates the number
of genuine complexes.  The null result is not damaged (a superset that includes
non-complexes still found no ``p^2``), but the count is, and this census filters.
"""

import hashlib
import itertools
import json
import math
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
EXPERIMENTS = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(EXPERIMENTS, "w3q-coinvariant-integral-20261211"))

import groups as G  # noqa: E402
import integral as I  # noqa: E402

MINUS_ONE_ZERO_ONE = (-1, 0, 1)
TRIAL_CAP = 60
EXHAUSTIVE_CAP = 4000


def type_of(chain_ranks, diffs):
    """``[[degree, free_rank, invariant_factors], ...]`` for a complex of free groups.

    ``diffs[j]`` is the map with target ``C_j``.  The torsion of ``H_k`` is the torsion
    of ``coker(d_(k+1))``, so it is read off the *incoming* differential, and the rank
    subtracts both neighbours.  Getting this shift wrong reports the homology of a
    complex shifted by one degree, which is why ``test_bound`` pins it.
    """
    if len(diffs) != max(len(chain_ranks) - 1, 0):
        raise ValueError("a complex with %d chain groups needs %d differentials, got %d"
                         % (len(chain_ranks), max(len(chain_ranks) - 1, 0), len(diffs)))
    out = []
    for degree in range(len(chain_ranks)):
        incoming = diffs[degree] if degree < len(diffs) else []
        outgoing = diffs[degree - 1] if degree >= 1 else []
        incoming_diagonal = I.diagonal(I.smith(incoming)[0]) if incoming else []
        incoming_rank = sum(1 for value in incoming_diagonal if value)
        outgoing_diagonal = I.diagonal(I.smith(outgoing)[0]) if outgoing else []
        outgoing_rank = sum(1 for value in outgoing_diagonal if value)
        factors = [value for value in incoming_diagonal[:incoming_rank] if value > 1]
        out.append([degree, chain_ranks[degree] - incoming_rank - outgoing_rank, factors])
    return out


def lcm(left, right):
    return left * right // math.gcd(left, right)


def tors_exponent(factors):
    exponent = 1
    for value in factors:
        exponent = lcm(exponent, value)
    return exponent


def all_torsion_exponents(chain_type):
    return [tors_exponent(factors) for _degree, _rank, factors in chain_type]


def torsion_free(chain_type):
    return not any(factors for _degree, _rank, factors in chain_type)


def factors_of(chain_type):
    return [value for _degree, _rank, factors in chain_type for value in factors]


def degree_factors(chain_type, degree):
    return chain_type[degree][2]


# ----------------------------------------------------------------------------- gates


def gate_a_b(rows, group_order):
    """A: torsion-free rows obey the |G| bound.  B: all rows obey |G| * exp."""
    free_rows, free_degrees, free_violations = 0, 0, []
    bound_b_violations, beyond_plain = [], []
    for row in rows:
        integral_type, coin_type = row["integral_type"], row["coinvariant_type"]
        exponents = all_torsion_exponents(integral_type)
        if torsion_free(integral_type):
            free_rows += 1
            for degree, _rank, factors in coin_type:
                free_degrees += 1 if factors else 0
                for value in factors:
                    if group_order % value:
                        free_violations.append([row["group"], row["ranks"], degree, value])
        for degree, _rank, factors in coin_type:
            limit = group_order * exponents[degree]
            for value in factors:
                if limit % value:
                    bound_b_violations.append([row["group"], row["ranks"], degree, value,
                                               exponents[degree]])
                if group_order % value:
                    beyond_plain.append([row["group"], row["ranks"], degree, value])
    return {"free_rows": free_rows, "free_degrees_with_torsion": free_degrees,
            "free_violations": free_violations,
            "bound_violations": bound_b_violations,
            "factors_beyond_plain_bound": beyond_plain}


def exhaustive_entries(group, slots, code):
    """The ``code``-th coefficient choice, as ``slots`` vectors on the group.

    Each block gets its own digits; sharing one code across blocks would enumerate the
    same vector in every block (a bug this helper exists to make testable).
    """
    entries = []
    for _ in range(slots):
        coefficients = []
        for _ in range(group.order):
            coefficients.append(MINUS_ONE_ZERO_ONE[code % 3])
            code //= 3
        entries.append(coefficients)
    return entries


def census():
    """Random and exhaustive complexes of free modules, per group and chain shape."""
    groups = G.catalogue()
    shapes = [[1, 1], [2, 1], [1, 2], [1, 1, 1], [2, 2]]
    generator = random.Random(103)
    rows, skipped = [], 0
    for group in groups:
        for ranks in shapes:
            slots = sum(ranks[degree - 1] * ranks[degree]
                        for degree in range(1, len(ranks)))
            space = len(MINUS_ONE_ZERO_ONE) ** (slots * group.order)
            drawn, attempts = 0, 0
            while drawn < TRIAL_CAP and attempts < 40 * TRIAL_CAP:
                attempts += 1
                if space <= EXHAUSTIVE_CAP and drawn < space:
                    entries = exhaustive_entries(group, slots, drawn)
                    drawn += 1
                else:
                    entries = [[generator.choice(MINUS_ONE_ZERO_ONE) for _ in range(group.order)]
                               for _ in range(slots)]
                    drawn += 1
                chain_ranks, diffs = G.free_complex(group, ranks, entries)
                if not G.check_complex(chain_ranks, diffs):
                    skipped += 1
                    continue
                coin_ranks, coin_diffs = G.coinvariant_complex(group, ranks, entries)
                rows.append({"group": group.name, "order": group.order, "ranks": ranks,
                             "entries": entries,
                             "integral_type": type_of(chain_ranks, diffs),
                             "coinvariant_type": type_of(coin_ranks, coin_diffs)})
                if rows and len(rows) % 50 == 0:
                    print("  census %d rows (%s %s)" % (len(rows), group.name, ranks), flush=True)
    return rows, skipped


def sharpness(groups):
    """The norm complex of each group: free homology, coinvariant exponent exactly |G|."""
    out = []
    for group in groups:
        ranks = [1, 1]
        entries = [group.norm()]
        chain_ranks, diffs = G.free_complex(group, ranks, entries)
        coin_ranks, coin_diffs = G.coinvariant_complex(group, ranks, entries)
        integral_type = type_of(chain_ranks, diffs)
        coin_type = type_of(coin_ranks, coin_diffs)
        out.append({"group": group.name, "order": group.order,
                    "integral_type": integral_type, "coinvariant_type": coin_type,
                    "integral_free": torsion_free(integral_type),
                    "coinvariant_exponent": max(all_torsion_exponents(coin_type)),
                    "attains_order": max(all_torsion_exponents(coin_type)) == group.order})
    return out


def retro_gate():
    """The published tables, both sides, against the |H| divisibility prediction."""
    invariant_path = os.path.join(EXPERIMENTS, "w3q-transfer-lattice-20261211",
                                  "output", "transfer.json")
    coinvariant_path = os.path.join(EXPERIMENTS, "w3q-localisation-rank-20261216",
                                    "output", "localisation.json")
    out = {"invariant": {}, "coinvariant": {}}
    with open(invariant_path) as handle:
        transfer = json.load(handle)
    rows, factors, violations, attainment = 0, 0, [], []
    for board in transfer["boards"].values():
        for side in board["sides"].values():
            for label, row in side["rows"].items():
                rows += 1
                found = [value for _degree, _rank, factor_list in row["homology"]
                         for value in factor_list]
                factors += len(found)
                for value in found:
                    if row["order"] % value:
                        violations.append([board["board"], label, value, row["order"]])
                if found and max(found) == row["order"]:
                    attainment.append([board["board"], label, row["order"], max(found)])
    out["invariant"] = {"rows": rows, "factors": factors, "violations": violations,
                        "attains_order": attainment}
    with open(coinvariant_path) as handle:
        localisation = json.load(handle)
    rows, factors, violations, attainment = 0, 0, [], []
    for row in localisation["rows"]:
        rows += 1
        found = [value for degree in row["degrees"] for value in (degree.get("factors") or [])]
        factors += len(found)
        for value in found:
            if row["order"] % value:
                violations.append([row["board"], row["side"], row["subgroup"], value,
                                   row["order"]])
        if found and max(found) == row["order"]:
            attainment.append([row["board"], row["side"], row["subgroup"], row["order"],
                               max(found)])
    out["coinvariant"] = {"rows": rows, "factors": factors, "violations": violations,
                          "attains_order": attainment}
    return out


def control():
    """Round 102's control: Z/9 in the coinvariants, and torsion in H_*(C) as well."""
    group = G.cyclic(3)
    ranks = [2, 2]
    entries = [group.norm(), group.zero(), group.trivial(), group.norm()]
    chain_ranks, diffs = G.free_complex(group, ranks, entries)
    coin_ranks, coin_diffs = G.coinvariant_complex(group, ranks, entries)
    integral_type = type_of(chain_ranks, diffs)
    coin_type = type_of(coin_ranks, coin_diffs)
    exponent = max(all_torsion_exponents(coin_type))
    return {"group": group.name, "ranks": ranks, "integral_type": integral_type,
            "coinvariant_type": coin_type,
            "integral_free": torsion_free(integral_type),
            "coinvariant_exponent": exponent,
            "exceeds_order": exponent > group.order}


def shift_control():
    """A truth-shift control: dropping the differential must change the type."""
    group = G.cyclic(3)
    ranks = [1, 1]
    chain_ranks, diffs = G.free_complex(group, ranks, [group.norm()])
    coin_ranks, coin_diffs = G.coinvariant_complex(group, ranks, [group.norm()])
    good = type_of(coin_ranks, coin_diffs)
    shifted = type_of(coin_ranks, [[[0] * len(coin_ranks)]])
    return {"good": good, "shifted": shifted, "differs": good != shifted}


def digest(report):
    payload = {key: value for key, value in report.items()
               if key not in ("digest", "elapsed_seconds")}
    text = json.dumps(payload, sort_keys=True, default=str)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:8]


def main():
    started = time.time()
    report = {"round": 103, "what": "exponent bound for coinvariant and invariant torsion"}
    groups = G.catalogue()
    print("groups %s" % [group.name for group in groups], flush=True)
    rows, skipped = census()
    print("census rows=%d skipped_not_complex=%d" % (len(rows), skipped), flush=True)
    report["census"] = {"rows": len(rows), "skipped_not_complex": skipped}
    per_group = {}
    labels = []
    for group in groups:
        if group.name not in labels:
            labels.append(group.name)
    for label in labels:
        subset = [row for row in rows if row["group"] == label]
        order = subset[0]["order"] if subset else next(
            group.order for group in groups if group.name == label)
        gate = gate_a_b(subset, order)
        per_group[label] = {"order": order,
                            **{key: (len(value) if isinstance(value, list) else value)
                               for key, value in gate.items()},
                            "violation_examples": gate["free_violations"][:3] +
                                                  gate["bound_violations"][:3]}
        print("  %-4s order %-2d rows %-4d free_rows %-4d free_violations %d "
              "bound_violations %d beyond_plain %d"
              % (label, order, len(subset), gate["free_rows"],
                 len(gate["free_violations"]), len(gate["bound_violations"]),
                 len(gate["factors_beyond_plain_bound"])), flush=True)
    report["per_group"] = per_group
    total_free = sum(item["free_rows"] for item in per_group.values())
    total_free_bad = sum(item["free_violations"] for item in per_group.values())
    total_bad = sum(item["bound_violations"] for item in per_group.values())
    total_beyond = sum(item["factors_beyond_plain_bound"] for item in per_group.values())
    report["gates"] = {"a_free_rows": total_free, "a_violations": total_free_bad,
                       "b_violations": total_bad, "b_beyond_plain": total_beyond}

    report["sharpness"] = sharpness(groups)
    sharp_ok = all(item["integral_free"] and item["attains_order"]
                   for item in report["sharpness"])
    print("sharpness %d/%d groups attain |G| with free H_*(C)"
          % (sum(1 for item in report["sharpness"] if item["attains_order"]),
             len(report["sharpness"])), flush=True)

    report["retro"] = retro_gate()
    inv, coi = report["retro"]["invariant"], report["retro"]["coinvariant"]
    print("retro invariant rows=%d factors=%d violations=%d attaining=%d"
          % (inv["rows"], inv["factors"], len(inv["violations"]), len(inv["attains_order"])),
          flush=True)
    print("retro coinvariant rows=%d factors=%d violations=%d attaining=%d"
          % (coi["rows"], coi["factors"], len(coi["violations"]),
             len(coi["attains_order"])), flush=True)

    report["control"] = control()
    report["shift_control"] = shift_control()
    print("control integral=%s coinvariant=%s exceeds=%s"
          % (report["control"]["integral_type"], report["control"]["coinvariant_type"],
             report["control"]["exceeds_order"]), flush=True)
    print("shift control differs=%s" % report["shift_control"]["differs"], flush=True)

    report["failures"] = []
    if report["gates"]["a_violations"]:
        report["failures"].append("gate A: torsion-free row violates the |G| bound")
    if report["gates"]["b_violations"]:
        report["failures"].append("gate B: factor exceeds |G| * exp(tor H_k(C))")
    if not report["gates"]["b_beyond_plain"]:
        report["failures"].append("gate B: no row exceeds the plain |G| bound, so the "
                                  "torsion-free hypothesis is untested")
    if not sharp_ok:
        report["failures"].append("gate C: a norm complex does not attain |G|")
    if inv["violations"] or coi["violations"]:
        report["failures"].append("gate D: a published factor does not divide |H|")
    if not report["control"]["exceeds_order"]:
        report["failures"].append("gate E: the control does not exceed |G|")
    if not report["shift_control"]["differs"]:
        report["failures"].append("shift control: the type did not move")
    report["elapsed_seconds"] = round(time.time() - started, 2)
    report["digest"] = digest(report)
    with open(os.path.join(HERE, "output", "bound.json"), "w") as handle:
        json.dump(report, handle, indent=1, sort_keys=True)
    print("failures=%d digest=%s elapsed=%ss"
          % (len(report["failures"]), report["digest"], report["elapsed_seconds"]))
    for failure in report["failures"]:
        print("  FAIL", failure)


if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    main()
