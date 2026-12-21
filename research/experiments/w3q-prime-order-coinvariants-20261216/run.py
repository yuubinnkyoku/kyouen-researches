"""Round 102 driver: the universal-coefficient census of the coinvariant torsion.

Five gates, all of them cross-engine: the mod-q Betti numbers come from round 101's own
rank code and the free ranks come from round 86's *invariant* rows, a different
construction that round 101 proved agrees (K2403).

  inside    -- for a prime dividing |H|, the counts t_k recovered from the mod-q
               dimensions must equal the counts of the exact type; this is the p-adic
               half that round 101's localisation gate deliberately avoided (it tested
               only q not dividing |H|);
  outside   -- for a prime not dividing |H| the counts must all be zero;
  rank101   -- q = 101 divides no group order, so dim H_*(C_H ; F_101) is the free rank;
               it must equal round 86's rank degree by degree;
  negatives -- no recovered count may be negative.  With the ranks taken from the
               invariant side this is a real test of K2403: a wrong rank shows up as a
               negative count long before it shows up anywhere else;
  control   -- shift every rank by one and re-run the census.  If the gate has teeth
               the shifted census must disagree with the exact types on a large
               fraction of the degrees.

Scope.  Universal coefficients needs degreewise *free* groups, so the census is a
statement about rows with no dead orbit.  A dead orbit makes C_H,k carry a Z/2 summand
and the mod-q homology is then not a function of the integral type; the four non-free
boards are counted as an observation (nonfree_disagree), not run as a gate.

The payoff is output/census.json: the four Sylow5 rows of W(3,3) and H(3,4), whose
Smith form is out of budget, completed to an exact type modulo the exponent conjecture.
"""

import hashlib
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
EXPERIMENTS = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import census as S  # noqa: E402

R86 = os.path.join(EXPERIMENTS, "w3q-transfer-lattice-20261211", "output", "transfer.json")
R101 = os.path.join(EXPERIMENTS, "w3q-localisation-rank-20261216", "output",
                    "localisation.json")
OUTPUT = os.path.join(HERE, "output", "census.json")
PROBES = (2, 3, 5, 7, 101)


def load_json(path):
    with open(path) as handle:
        return json.load(handle)


def digest_of(value):
    payload = json.dumps(value, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:8]


def invariant_ranks():
    """rank H_k(C^H) per (board, side, label) from round 86's table."""
    stored = load_json(R86)
    out = {}
    for name, board in stored["boards"].items():
        for side, entry in board["sides"].items():
            for label, row in entry["rows"].items():
                out[(name, side, label)] = [int(rank) for _degree, rank, _f
                                            in row["homology"]]
    return out


def stored_sections():
    """Round 101's rows, grouped by (board, side, label)."""
    out = {}
    for row in load_json(R101)["rows"]:
        out[(row["board"], row["side"], row["subgroup"])] = row
    return out


def degree_of(row):
    return [int(item["degree"]) for item in row["degrees"]]


def betti_of(row, prime):
    key = "mod%d" % prime
    return [item.get(key) for item in row["degrees"]]


def exact_type(row):
    """[[degree, rank, factors], ...] or None when round 101 had no type."""
    out = []
    for item in row["degrees"]:
        if "factors" not in item:
            return None
        out.append([int(item["degree"]), int(item["free"]), list(item["factors"])])
    return out


def main():
    started = time.time()
    ranks = invariant_ranks()
    sections = stored_sections()
    gates = {"inside_tests": 0, "inside_ok": 0, "outside_tests": 0, "outside_ok": 0,
             "rank101_tests": 0, "rank101_ok": 0, "negatives": 0,
             "control_tests": 0, "control_mismatch": 0,
             "uct_tests": 0, "uct_ok": 0, "skipped_degrees": 0,
             "nonfree_tests": 0, "nonfree_disagreements": 0,
             "free_rows": 0, "nonfree_rows": 0}
    failures, completed, entries = [], [], []

    for key in sorted(sections, key=lambda item: (item[0], item[1], item[2])):
        row = sections[key]
        name, side, label = key
        order = int(row["order"])
        group_primes = S.prime_divisors(order)
        degrees = degree_of(row)
        reference = ranks.get(key)
        if reference is None:
            failures.append(("no_rank_row", name, side, label))
            continue
        if len(reference) != len(degrees):
            failures.append(("degree_mismatch", name, side, label, len(degrees),
                             len(reference)))
            continue
        exact = exact_type(row)
        # A dead orbit makes C_H,k carry a Z/2 summand, and universal coefficients needs
        # degreewise free groups: on a non-free row the mod-q homology is not a function
        # of the integral type.  Round 101 restricted its chain-rank gate the same way,
        # for a different reason (a dead row stores only the parity of its coefficients).
        free = int(row["dead_orbits"]) == 0
        gates["free_rows" if free else "nonfree_rows"] += 1
        entry = {"board": name, "side": side, "subgroup": label, "order": order,
                 "group_primes": group_primes, "degrees": degrees, "free": free,
                 "ranks": reference, "typed": exact is not None, "primes": {}}
        if exact is not None:
            entry["exact"] = exact

        for prime in PROBES:
            betti = betti_of(row, prime)
            if S.skipped_degrees(betti):
                gates["skipped_degrees"] += len(S.skipped_degrees(betti))
                entry["primes"][str(prime)] = {"skipped": True}
                continue
            counts = S.counts_from_betti(betti, reference)
            record = {"betti": betti, "counts": counts}

            if prime == 101:
                gates["rank101_tests"] += len(degrees)
                agree = sum(1 for left, right in zip(betti, reference) if left == right)
                gates["rank101_ok"] += agree
                if agree != len(degrees):
                    failures.append(("rank101", name, side, label, agree))

            if free:
                gates["negatives"] += len(S.negative_degrees(counts))
                if S.negative_degrees(counts):
                    failures.append(("negative", name, side, label, prime,
                                     S.negative_degrees(counts)))

            if exact is None:
                entry["primes"][str(prime)] = record
                continue

            predicted = S.type_counts(exact, prime)
            record["exact_counts"] = predicted
            if not free:
                gates["nonfree_tests"] += len(degrees)
                gates["nonfree_disagreements"] += sum(
                    1 for left, right in zip(counts, predicted) if left != right)
            elif prime in group_primes:
                gates["inside_tests"] += len(degrees)
                same = sum(1 for left, right in zip(counts, predicted) if left == right)
                gates["inside_ok"] += same
                if same != len(degrees):
                    failures.append(("inside", name, side, label, prime, same))
                gates["uct_tests"] += len(degrees)
                predicted_betti = S.betti_from_type(exact, prime)
                gates["uct_ok"] += sum(1 for left, right in zip(betti, predicted_betti)
                                       if left == right)
                if predicted_betti != betti:
                    failures.append(("uct", name, side, label, prime))
                shifted = S.counts_from_betti(betti, [rank + 1 for rank in reference])
                gates["control_tests"] += len(degrees)
                gates["control_mismatch"] += sum(
                    1 for left, right in zip(shifted, predicted) if left != right)
            else:
                gates["outside_tests"] += len(degrees)
                gates["outside_ok"] += sum(1 for value in counts if value == 0)
                if any(value != 0 for value in counts):
                    failures.append(("outside", name, side, label, prime, counts))
            entry["primes"][str(prime)] = record

        if exact is None:
            prime = 5 if 5 in group_primes else group_primes[-1]
            counts = S.counts_from_betti(betti_of(row, prime), reference)
            entry["completion"] = {"prime": prime,
                                   "factors": S.factors_from_counts(counts, prime),
                                   "torsion_count": S.total_order(counts, prime),
                                   "counts": counts,
                                   "exponent_one": True}
            completed.append(entry)
        entry["clean"] = not [item for item in failures if item[1:4] == (name, side, label)]
        banner = "" if exact is not None else (
            "  completion: (Z/%d)^%d" % (entry["completion"]["prime"],
                                         entry["completion"]["torsion_count"]))
        print("[%s/%s/%s] order=%d primes=%s free=%s typed=%s%s"
              % (name, side, label, order, group_primes, free, exact is not None, banner),
              flush=True)
        entries.append(entry)

    payload = {"round": "102", "gates": dict(gates), "failures": failures,
               "completed": [{"board": entry["board"], "side": entry["side"],
                              "subgroup": entry["subgroup"], "order": entry["order"],
                              "ranks": entry["ranks"],
                              "completion": entry["completion"]}
                             for entry in completed],
               "rows": entries,
               "elapsed_seconds": round(time.time() - started, 1)}
    payload["digest"] = digest_of({key: value for key, value in payload.items()
                                   if key != "elapsed_seconds"})
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w") as handle:
        json.dump(payload, handle, indent=1, sort_keys=True)
    for name in sorted(gates):
        print("  %-22s %s" % (name, gates[name]))
    print("failures %d  digest %s  elapsed %.1fs"
          % (len(failures), payload["digest"], payload["elapsed_seconds"]))
    for failure in failures[:20]:
        print("   FAIL", failure)


if __name__ == "__main__":
    main()
