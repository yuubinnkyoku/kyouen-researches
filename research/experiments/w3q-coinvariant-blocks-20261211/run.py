"""Round 88 driver: the block structure of the coinvariant complex.

Round 87 built ``C_H`` and could not make its differential square to zero, so it
claimed nothing about ``H_*(C_H)``.  The culprit was the *dead* orbits, and the fix is
the block decomposition of ``blocks.py``: the dead -> live block vanishes identically,
so the dead summands form a subcomplex ``D`` (2-torsion only) and the live summands
form a free *quotient* complex ``L``.  Then

    rank H_k(C_H) = rank H_k(L),

every torsion class of ``C_H`` that ``L`` does not have is 2-primary, and rank symmetry
-- the averaging prediction of round 87, statement B -- becomes a statement about the
honest free complex ``L``.  That is what this driver tests, against round 86's pinned
``H_*(C^H)``.

The half that round 87 never reached is the mod-2 comparison.  Over ``F_2`` a ``Z``
summand and a ``Z/2`` summand are both one-dimensional, so ``C_H (x) F_2`` and
``C^H (x) F_2`` are the same size but not the same complex, and their Betti vectors
are compared row by row.

Gates.
  ``relations``    the three block identities hold on the matrices, and ``C`` vanishes.
  ``liveness``     the live-orbit counts agree with round 86's independent build.
  ``witness``      for affordable groups, the dead orbits are re-decided by scanning
                   the whole group at each representative.
  ``symmetric``    ``betti H_*(L)`` equals round 86's ``betti H_*(C^H)``.
  ``calibration``  the trivial subgroup gives ``L = C``, reproducing round 84.
  ``odd_order``    an odd-order subgroup has no dead orbit (round 86's theorem).
  ``mod2``         ``d^2 = 0`` on ``C_H (x) F_2`` as an explicit parity matrix.

Free-complex homology is computed twice per row where the matrix is small enough: the
naive Smith normal form of round 87 and the collapse engine of round 84 must agree.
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
R87 = os.path.join(EXP, "w3q-coinvariant-lattice-20261211")
sys.path.insert(0, R86)
sys.path.insert(0, R87)
sys.path.insert(0, HERE)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


C82 = _load("capchar88", os.path.join(R82, "capchar.py"))
M65 = _load("morse88", os.path.join(R65, "morse.py"))
EFF = _load("effective88", os.path.join(R84, "effective.py"))
import transfer as T  # noqa: E402
import quotient as Q  # noqa: E402
import blocks as B  # noqa: E402

BOARDS = ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)")
PRIMES = (2, 3, 5, 7, 11, 13)
NAIVE_LIMIT = 600_000
WITNESS_LIMIT = 4096
_PUBLISHED = None


def fail(message, *args):
    raise RuntimeError("%s: %r" % (message, args))


def sizes_ok(counts, cols):
    return sum(counts[p - 1] * max(len(cols[p]), 1)
               for p in range(1, len(counts))) <= NAIVE_LIMIT


def engine_rows(counts, cols):
    chain = EFF.Chain(counts, cols)
    if chain.check_d2() != 0:
        fail("engine: d^2 != 0 before collapsing")
    chain.collapse(max_rounds=64)
    survivor, residual = chain.residual()
    if chain.check_d2() != 0:
        fail("engine: d^2 != 0 on the survivor")
    rows, _detail, _factors = EFF.homology(survivor, residual)
    return [[row["degree"], row["beta"], list(row["torsion"])] for row in rows]


def both_rows(counts, cols, label):
    mine = Q.homology_rows(counts, cols) if sizes_ok(counts, cols) else None
    theirs = engine_rows(counts, cols)
    if mine is not None and mine != theirs:
        fail("the two homology routes disagree", label, mine, theirs)
    return theirs, mine is not None


def live_columns(record, levels):
    cols = [[] for _ in levels]
    for deg in range(1, len(levels)):
        cols[deg] = [dict(column) for column in record["A"][deg]]
    return record["live_counts"], cols


def dead_columns(record, levels):
    cols = [[] for _ in levels]
    for deg in range(1, len(levels)):
        cols[deg] = [dict(column) for column in record["E"][deg]]
    return record["dead_counts"], cols


def d2_defect(counts, cols):
    """Nonzero entries of ``d^2`` over ``F_2`` -- every column entry is a parity."""
    bad = 0
    for deg in range(2, len(counts)):
        for column in cols[deg]:
            acc = {}
            for row in column:
                for row2 in cols[deg - 1][row]:
                    acc[row2] = (acc.get(row2, 0) + 1) % 2
            bad += sum(1 for value in acc.values() if value)
    return bad


def published_rows_of(name, side):
    if _PUBLISHED is None:
        raise RuntimeError("round 84 artifact was not loaded")
    for entry in _PUBLISHED["boards"].values():
        if entry["board"] == name and entry["side"] == side:
            betti = entry["betti"]
            flat = sorted(v for v in (entry["torsion"] or []) if v > 1)
            if flat:
                fail("round 84 has torsion where this round expects a free row",
                     name, side, flat)
            return [[k, betti[k], []] for k in range(len(betti))]
    raise RuntimeError("no round 84 row for %s/%s" % (name, side))


def calibration(levels, name, side, n_points):
    """Trivial subgroup: one orbit per cell, all live, so ``L`` is ``C`` itself."""
    identity = tuple(range(n_points))
    record = B.blocks(levels, [identity])
    if any(record["dead_counts"]):
        fail("the trivial subgroup produced a dead orbit", name, side)
    counts, cols = live_columns(record, levels)
    rows, naive = both_rows(counts, cols, "%s/%s/1" % (name, side))
    published = published_rows_of(name, side)
    if rows != [list(row) for row in published]:
        fail("the trivial subgroup does not reproduce round 84", name, side,
             rows, published)
    return {"counts": counts, "rows": rows, "naive_smith": naive}


def analyse(board, side, levels, label, gens, subset, order, stored, n_points):
    started = time.time()
    name = "%s/%s/%s" % (board, side, label)
    record = B.blocks(levels, gens)
    rel = B.relations(record, levels)
    if rel["A_squared"] or rel["E_squared"] or rel["E_B_plus_B_A"]:
        fail("the block complex does not square to zero", name, rel)
    if rel["C_entries"]:
        fail("the dead -> live block is not zero, so D is not a subcomplex",
             name, rel, list(record["dead_to_live"].items())[:3])
    if order % 2 and any(record["dead_counts"]):
        fail("an odd-order subgroup has a dead orbit", name, record["dead_counts"])
    if record["live_counts"] != stored["live_orbits"]:
        fail("the liveness decisions disagree with round 86", name,
             record["live_counts"], stored["live_orbits"])
    witness = {"checked": False, "orbits_scanned": 0, "disagreements": 0}
    if len(subset) <= WITNESS_LIMIT:
        total, scanned = 0, 0
        for deg, level in enumerate(levels):
            if not level:
                continue
            disagree, count = B.witness_count(level, subset, record["per"][deg],
                                              record["per"][deg]["dead"])
            total += disagree
            scanned += count
        witness = {"checked": True, "orbits_scanned": scanned, "disagreements": total}
        if total:
            fail("the representative witness disagrees with the propagation", name,
                 total)
    counts, cols = live_columns(record, levels)
    live_rows, live_naive = both_rows(counts, cols, name)
    live_betas = [row[1] for row in live_rows]
    invariant_betas = [row[1] for row in stored["homology"]]
    symmetric = live_betas == invariant_betas
    if not symmetric:
        fail("rank symmetry fails on L", name, live_betas, invariant_betas)
    counts_all, cols_all = B.combined_f2(levels, record)
    combined = d2_defect(counts_all, cols_all)
    if combined:
        fail("d^2 != 0 on C_H (x) F_2", name, combined)
    betti_combined = B.betti_f2(counts_all, cols_all)
    dcounts, dcols = dead_columns(record, levels)
    betti_dead = B.betti_f2(dcounts, dcols)
    inv_counts = [len(per["live"]) for per in record["per"]]
    inv_cols = B.parity(B.invariant_columns(levels, gens, record))
    inv_d2 = d2_defect(inv_counts, inv_cols)
    if inv_d2:
        fail("d^2 != 0 on C^H (x) F_2", name, inv_d2)
    betti_invariant = B.betti_f2(inv_counts, inv_cols)
    widest = 0
    biggest = 0
    for deg in range(1, len(levels)):
        for column in record["A"][deg]:
            widest = max(widest, len(column))
            for value in column.values():
                biggest = max(biggest, abs(value))
    row = {
        "subgroup": label, "order": order,
        "live_counts": record["live_counts"],
        "dead_counts": record["dead_counts"],
        "all_counts": record["all_counts"],
        "relations": rel,
        "live_homology": live_rows,
        "live_naive_smith": live_naive,
        "invariant_homology": stored["homology"],
        # computed from the two homology vectors above, never a literal
        "live_betas": live_betas,
        "invariant_betas": invariant_betas,
        "rank_symmetry": symmetric,
        # how much of the block structure is actually populated, so that a vacuous
        # zero on this row can be told apart from a real one
        "dead_block_entries": sum(len(column) for deg in record["E"]
                                  for column in record["E"][deg]),
        "live_to_dead_entries": sum(len(column) for deg in record["B"]
                                    for column in record["B"][deg]),
        "witness": witness,
        "betti_f2_live": B.betti_f2(counts, cols),
        "betti_f2_combined": betti_combined,
        "betti_f2_dead": betti_dead,
        "betti_f2_invariant": betti_invariant,
        "f2_halves_agree": betti_combined == betti_invariant,
        "f2_full_agrees": betti_combined == B.betti_f2(counts, cols),
        "widest_live_column": widest,
        "largest_live_entry": biggest,
        "elapsed_seconds": round(time.time() - started, 2),
    }
    print("  %-22s live=%-15s dead=%-15s L=%-26s F2 L=%s D=%s C^H=%s"
          % (name, str(record["live_counts"]), str(record["dead_counts"]),
             str([r[1] for r in live_rows]), B.betti_f2(counts, cols), betti_dead,
             betti_invariant))
    return row


def _timing_free(value):
    if isinstance(value, dict):
        return {key: _timing_free(item) for key, item in value.items()
                if key != "elapsed_seconds"}
    if isinstance(value, list):
        return [_timing_free(item) for item in value]
    return value


def main():
    global _PUBLISHED
    started = time.time()
    with open(os.path.join(R86, "output", "transfer.json")) as handle:
        published = json.load(handle)
    with open(os.path.join(R84, "output", "effective.json")) as handle:
        _PUBLISHED = json.load(handle)
    boards = {}
    for name in BOARDS:
        group = C82.board_group(name)
        elements, n = group["elements"], group["n"]
        levels, m_levels = M65.board_complexes(name)
        order = len(elements)
        roster = [("G", C82.generators_for(elements, n), elements, order)]
        for p in PRIMES:
            if order % p:
                continue
            found = T.sylow_subgroup(elements, n, p)
            if found["order"] != T.p_power_part(order, p):
                fail("Sylow order is not the p-part", name, p, found["order"])
            roster.append(("Sylow%d" % p,
                           T.generators_for(found["elements"], n),
                           found["elements"], found["order"]))
        entry = {"board": name,
                 "group": {"label": group["label"], "order": order, "n_points": n},
                 "sides": {}}
        for side, lv in (("delta", levels), ("M", m_levels)):
            print("== %s/%s" % (name, side))
            stored = published["boards"][name]["sides"][side]["rows"]
            entry["sides"][side] = {
                "f_vector": [len(level) for level in lv],
                "rows": [analyse(name, side, lv, label, gens, subset, sub_order,
                                 stored[label], n)
                         for label, gens, subset, sub_order in roster],
                "calibration": calibration(lv, name, side, n),
            }
        boards[name] = entry
        print("-- %s done %.1fs" % (name, time.time() - started))
    rows = [row for entry in boards.values()
            for side in entry["sides"].values() for row in side["rows"]]
    payload = {
        "round": 88,
        "aggregate": {
            "rows": len(rows),
            "rows_with_dead_orbits": sum(1 for row in rows if any(row["dead_counts"])),
            "dead_orbits_total": sum(sum(row["dead_counts"]) for row in rows),
            "odd_order_rows": sum(1 for row in rows if row["order"] % 2),
            "odd_order_rows_with_dead": sum(
                1 for row in rows if row["order"] % 2 and any(row["dead_counts"])),
            "rank_symmetry_holds": sum(1 for row in rows if row["rank_symmetry"]),
            "dead_to_live_total": sum(row["relations"]["C_entries"] for row in rows),
            "rows_with_nonzero_dead_block": sum(
                1 for row in rows if row["dead_block_entries"]),
            "rows_with_nonzero_live_to_dead_block": sum(
                1 for row in rows if row["live_to_dead_entries"]),
            "rows_with_no_dead_orbits": sum(
                1 for row in rows if not any(row["dead_counts"])),
            "rows_single_route_homology": sum(
                1 for row in rows if not row["live_naive_smith"]),
            "witness_rows": sum(1 for row in rows if row["witness"]["checked"]),
            "witness_disagreements": sum(row["witness"]["disagreements"]
                                         for row in rows),
            "largest_live_entry": max(row["largest_live_entry"] for row in rows),
            "widest_live_column": max(row["widest_live_column"] for row in rows),
            "f2_halves_agree": sum(1 for row in rows if row["f2_halves_agree"]),
            "f2_full_agrees": sum(1 for row in rows if row["f2_full_agrees"]),
            "rows_where_dead_homology_nonzero": sum(
                1 for row in rows if any(row["betti_f2_dead"])),
        },
        "what": "the coinvariant complex is a two-step extension of a free complex L "
                "by a 2-torsion complex D; the dead -> live block vanishes, so D is a "
                "subcomplex and L is the quotient; rank symmetry holds on L, which is "
                "what round 87 could not test",
        "boards": boards,
    }
    digest = hashlib.sha256(json.dumps(_timing_free(payload), sort_keys=True,
                                       default=str).encode()).hexdigest()
    payload["digest"] = digest
    payload["elapsed_seconds"] = round(time.time() - started, 2)
    outdir = os.path.join(HERE, "output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "blocks.json"), "w") as handle:
        json.dump(payload, handle, indent=1, sort_keys=True)
    print("digest", digest, "elapsed", payload["elapsed_seconds"])


if __name__ == "__main__":
    main()
