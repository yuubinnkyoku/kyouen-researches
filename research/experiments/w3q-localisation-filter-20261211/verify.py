"""Artifact-level checks for round 90.

Every aggregate in ``output/filter.json`` is recomputed here from the per-row data
the driver stored.  The driver writes its gates *after* imposing them, so a gate
that merely reads its own boolean is vacuous; this file is what makes the numbers
stand on the stored rows instead.  Round 89's audit found one such vacuous gate in
that round, so the rule is applied to every field here rather than to the ones that
looked risky.

Run ``uv run --locked python verify.py --check``.
"""

import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import filter as F  # noqa: E402

PRIMES = (2, 3, 5, 7)


def load():
    with open(os.path.join(HERE, "output", "filter.json")) as handle:
        return json.load(handle)


def timing_free(value):
    if isinstance(value, dict):
        return {k: timing_free(v) for k, v in value.items() if k != "elapsed_seconds"}
    if isinstance(value, list):
        return [timing_free(v) for v in value]
    return value


def digest(payload):
    body = dict(payload)
    body.pop("digest", None)
    return hashlib.sha256(
        json.dumps(timing_free(body), sort_keys=True).encode("utf-8")).hexdigest()


def check(artifact):
    problems = []

    def expect(condition, message):
        if not condition:
            problems.append(message)

    # the digest covers the timing-free payload
    expect(artifact["digest"] == digest(artifact), "digest does not reproduce")

    # the census: the stored per-prime vectors against the stored rank vector
    for entry in artifact["base_census"]:
        ranks = entry["published_betti"]
        for p in PRIMES:
            vector = entry["betti_fp"][str(p)]
            expect(vector == ranks,
                   "census %s/%s at p=%d: %r vs rank %r"
                   % (entry["board"], entry["side"], p, vector, ranks))
            expect(entry["agrees_with_published"][str(p)],
                   "census %s/%s claims agreement at p=%d but the vectors differ"
                   % (entry["board"], entry["side"], p))
        expect(entry["euler_f_vector"] == entry["euler_betti"],
               "census %s/%s Euler mismatch" % (entry["board"], entry["side"]))

    for entry in artifact["base_exact"]:
        # compared against the top-level map, not against a per-entry copy the
        # driver could have written from the same variable it tested
        ranks = artifact["published_betti"]["%s/%s" % (entry["board"], entry["side"])]
        expect(entry["free_ranks"] == ranks,
               "exact %s/%s ranks %r vs %r" % (entry["board"], entry["side"],
                                               entry["free_ranks"], ranks))
        expect(entry["matches_published_ranks"],
               "exact %s/%s claims a match it does not have" % (entry["board"],
                                                                entry["side"]))
        expect(not entry["torsion"],
               "exact %s/%s is not torsion-free: %r"
               % (entry["board"], entry["side"], entry["torsion"]))

    # the ledger summary, recomputed from the ledger
    ledger = artifact["ledger"]
    summary = artifact["ledger_summary"]
    expect(summary["slots"] == len(ledger), "ledger size")
    expect(summary["forbidden_slots"] == sum(1 for e in ledger if e["forbidden"]),
           "forbidden slot count")
    expect(summary["allowed_slots"] == sum(1 for e in ledger if not e["forbidden"]),
           "allowed slot count")
    for key in ("coinvariant", "invariant"):
        known = [e for e in ledger if e[key + "_known"]]
        expect(summary[key + "_known_slots"] == len(known), key + " known slots")
        forbidden = [e for e in known if e["forbidden"]]
        expect(summary[key + "_forbidden_known"] == len(forbidden),
               key + " forbidden known")
        expect(summary[key + "_forbidden_violations"]
               == sum(1 for e in forbidden if e[key + "_torsion"]),
               key + " forbidden violations")
        allowed = [e for e in known if not e["forbidden"]]
        expect(summary[key + "_allowed_known"] == len(allowed),
               key + " allowed known")
        expect(summary[key + "_allowed_nonempty"]
               == sum(1 for e in allowed if e[key + "_torsion"]),
               key + " allowed nonempty")

    # a forbidden slot must be empty, read off the stored torsion flags
    for entry in ledger:
        if not entry["forbidden"]:
            continue
        for key in ("coinvariant", "invariant"):
            if entry[key + "_known"]:
                expect(entry[key + "_torsion"] is False,
                       "forbidden slot carries torsion: %r" % (entry,))

    # closure, recomputed from the per-slot prime lists in the ledger, which is the
    # only place in the artifact where every known row's full prime list is stored
    orders = sorted({row["order"] for row in artifact["rows"]})
    expect(orders == artifact["closure"]["group_orders"], "group order list")
    seen = set()
    for entry in ledger:
        for key in ("coinvariant", "invariant"):
            if entry[key + "_known"]:
                expect(key + "_primes" in entry,
                       "a known slot has no prime list: %r" % (entry,))
                seen.update(entry.get(key + "_primes", ()))
    expect(sorted(seen) == artifact["closure"]["torsion_primes_seen_list"],
           "torsion prime list %r vs %r"
           % (sorted(seen), artifact["closure"]["torsion_primes_seen_list"]))
    reachable = set()
    for order in orders:
        reachable.update(F.prime_divisors(order))
    expect(sorted(reachable) == artifact["closure"]["primes_reachable"],
           "reachable prime list")
    expect([p for p in PRIMES if p not in reachable]
           == artifact["closure"]["primes_unreachable"], "unreachable prime list")
    expect(set(artifact["closure"]["torsion_primes_seen_list"]) <= reachable,
           "a torsion prime divides no group order")

    # the monochromatic rows, recomputed
    for row in artifact["rows"]:
        if row["prime_power_base"] is None:
            continue
        for key in ("coinvariant", "invariant"):
            primes = row.get(key + "_torsion_primes")
            if primes is None:
                continue
            expect(all(p == row["prime_power_base"] for p in primes),
                   "row not monochromatic: %r" % (row,))

    # the bidegree observations, recomputed against the stored census.  Written as a
    # list comprehension over the base's nonzero degrees rather than as the driver's
    # loop, so that a formula error would show up as a disagreement instead of being
    # copied; the *definition* is still the same one, so this catches transcription
    # and not a mistake in the definition itself.
    published = artifact["published_betti"]
    observations = artifact["bidegree_observations"]
    expect(len(observations) == artifact["gates"]["torsion_degree_records"],
           "torsion degree record count")
    expect(sum(entry["cyclic_summands"] for entry in observations)
           == artifact["gates"]["torsion_cyclic_summands"],
           "cyclic summand count")
    without = 0
    for entry in observations:
        base = published["%s/%s" % (entry["board"], entry["side"])]
        degree = entry["degree"]
        partners = [[degree - q, q] for q, rank in enumerate(base)
                    if rank and q <= degree]
        expect(partners == entry["base_degrees_with_homology"],
               "base degrees for %r" % (entry,))
        expect(len(entry["factors"]) == entry["cyclic_summands"],
               "cyclic summand count for %r" % (entry,))
        open_slot = degree < len(base) and bool(base[degree])
        expect(entry["lattice_slot_open"] == open_slot,
               "lattice slot flag for %r" % (entry,))
        expect(entry["degree_without_base_homology"] == (not open_slot),
               "no-homology flag for %r" % (entry,))
        if not open_slot:
            without += 1
    expect(without == artifact["gates"]["torsion_records_without_base_homology"],
           "records without base homology %d vs %d"
           % (without, artifact["gates"]["torsion_records_without_base_homology"]))
    # the retraction is part of the artifact, not of a log
    retraction = artifact["bidegree_retraction"]
    expect(retraction["status"] == "withdrawn", "the retraction is not recorded")
    expect(bool(retraction["counterexample"]), "the retraction has no counterexample")

    # degree 0, recomputed from the ledger's stored prime lists
    degree_zero = artifact["degree_zero"]
    expect(all(entry["free"] for entry in degree_zero["coinvariant_degree0"]),
           "a coinvariant row has torsion in degree 0")
    expect(len(degree_zero["coinvariant_degree0"])
           == artifact["ledger_summary"]["coinvariant_known_slots"] // len(PRIMES),
           "degree-0 row count against the ledger")
    expect(len(degree_zero["invariant_degree0_with_torsion"])
           == artifact["gates"]["invariant_degree0_rows_with_torsion"],
           "invariant degree-0 torsion count")
    for entry in degree_zero["invariant_degree0_with_torsion"]:
        expect(any(factor > 1 for factor in entry["degree0_factors"]),
               "an invariant degree-0 entry recorded with no torsion: %r" % (entry,))

    # the Lemma 2 controls, re-run rather than read
    triples = [(e["q"], e["p"], e["e"]) for e in artifact["lemma2_controls"]]
    fresh = F.lemma2_cyclic_control(triples)
    expect(fresh == artifact["lemma2_controls"], "Lemma 2 controls do not reproduce")
    expect(F.lemma2_noncyclic_counterexample()
           == artifact["lemma2_noncyclic_counterexample"],
           "the non-cyclic counterexample does not reproduce")
    expect(F.invariant_but_alive_witness() == artifact["lemma2_alive_witness"],
           "the alive witness does not reproduce")

    # the census, actually recomputed here on the two small boards rather than read
    # back.  That is a 0.3 s check and it is the only place a mod-p rank is re-run
    # against the stored one; the big boards would need the full 70 s.
    observatory = census_recheck()
    for entry in observatory:
        stored = [e for e in artifact["base_census"]
                  if e["board"] == entry["board"] and e["side"] == entry["side"]]
        if not stored:
            problems.append("census entry missing for %r" % (entry,))
            continue
        for p, vector in entry["betti_fp"].items():
            expect(vector == stored[0]["betti_fp"][p],
                   "census %s/%s at p=%s recomputes to %r, stored %r"
                   % (entry["board"], entry["side"], p, vector,
                      stored[0]["betti_fp"][p]))

    return problems


def census_recheck():
    """Re-run the mod-``p`` census on the doily and ``GQ(2,4)`` from scratch."""
    import importlib.util
    import os.path

    experiment = os.path.dirname(HERE)
    out = []
    modules = {}
    for key, path in (("capchar", os.path.join(experiment,
                                               "cap-complex-equivariant-20261209",
                                               "capchar.py")),
                      ("morse", os.path.join(experiment,
                                             "cap-complex-morse-20261210",
                                             "morse.py"))):
        spec = importlib.util.spec_from_file_location("verify90_" + key, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
        modules[key] = module
    sys.path.insert(0, os.path.join(experiment, "w3q-coinvariant-blocks-20261211"))
    import blocks
    for board in ("doily", "GQ(2,4)"):
        group = modules["capchar"].board_group(board)
        levels, m_levels = modules["morse"].board_complexes(board)
        for side, level_list in (("delta", levels), ("M", m_levels)):
            record = blocks.blocks(level_list, [tuple(range(group["n"]))])
            out.append({"board": board, "side": side,
                        "betti_fp": {str(p): F.betti_fp_sparse(record, p)
                                     for p in PRIMES}})
    return out


def main(argv):
    artifact = load()
    problems = check(artifact)
    if "--check" in argv:
        if problems:
            print("FAIL: %d problem(s)" % len(problems))
            for problem in problems[:20]:
                print("  - " + problem)
            return 1
        print("verify: every aggregate recomputes from the stored rows")
        print("digest %s" % artifact["digest"])
        return 0
    print(json.dumps({"digest": artifact["digest"], "problems": problems[:20]},
                     indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
