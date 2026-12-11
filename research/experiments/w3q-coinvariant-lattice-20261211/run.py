"""Round 87 driver: the mirror of the fixed complex, and the trap on the way.

Round 85 built ``C^H = Hom_{ZH}(Z, C)`` and round 86 localised its torsion to
Sylow subgroups.  The natural next object is the other half of the pair,
``C_H = C (x)_{ZH} Z``.  Reaching it passes a trap worth recording, and the trap is
this round's sharpest result.

``C/H``  (the *geometric* quotient: one generator per orbit, the faces of a
representative added with coefficient ``+1``) is a genuine complex -- the
simplicial boundary squares to zero -- and it is the first thing one writes down.
It is not ``C_H``.  The tensor relation is ``sign(h,s)[h s] = [s]``, so the correct
complex carries the same sign function the invariant complex uses, and a dead
orbit contributes a ``Z/2`` rather than a free generator.  Averaging then forces

    rank H_k(C_H) = rank H_k(C^H)        (statement B)

and ``C/H`` **violates** that: the doily with its whole group has ``b_2(C/H) = 1``
against ``b_2(C^G) = 0``.  The disagreement is recorded per row, not asserted away.

Each row also re-derives ``H_0(C^H)`` from an independent construction of ``d_1^H``
(stabiliser test for liveness, full-group fixpoint for coefficients, reference-cell
reading) and must match round 86's pinned torsion.  That is statement C, and it is
where round 86's degree-0 puzzle gets its answer: ``d_1^H`` is a weighted incidence
matrix of the orbit graph, at most two nonzero entries per column, the entry being
the *signed count of orbit edges through the reference vertex* -- so entries
``+-2``, ``+-3``, ``+-16`` occur and the cokernel has torsion.

Gates: ``d2`` the quotient complex squares to zero; ``live`` the liveness decisions
agree with round 86; ``degree0`` the independent ``H_0(C^H)`` agrees with round 86;
``shape`` every column of ``d_1^H`` meets at most two vertex orbits; ``published``
the trivial subgroup reproduces round 84's row.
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
sys.path.insert(0, os.path.join(R86))
sys.path.insert(0, HERE)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


C82 = _load("capchar87", os.path.join(R82, "capchar.py"))
M65 = _load("morse87", os.path.join(R65, "morse.py"))
E = _load("effective87", os.path.join(R84, "effective.py"))
import transfer as T  # noqa: E402
import quotient as Q  # noqa: E402

BOARDS = ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)")
NAIVE_LIMIT = 600_000
_PUBLISHED = None


def fail(message, *args):
    raise RuntimeError("%s: %r" % (message, args))


def sizes_ok(counts, cols):
    return sum(counts[p - 1] * max(len(cols[p]), 1)
               for p in range(1, len(counts))) <= NAIVE_LIMIT


def engine_rows(counts, cols):
    chain = E.Chain(counts, cols)
    if chain.check_d2() != 0:
        fail("engine: d^2 != 0 before collapsing")
    chain.collapse(max_rounds=64)
    survivor, residual = chain.residual()
    if chain.check_d2() != 0:
        fail("engine: d^2 != 0 on the survivor")
    rows, _detail, _factors = E.homology(survivor, residual)
    return [[row["degree"], row["beta"], list(row["torsion"])] for row in rows]


def both_rows(counts, cols, label):
    mine = Q.homology_rows(counts, cols) if sizes_ok(counts, cols) else None
    theirs = engine_rows(counts, cols)
    if mine is not None and mine != theirs:
        fail("the two homology routes disagree", label, mine, theirs)
    return theirs, mine is not None


def bettis(rows):
    return [row[1] for row in rows]


def torsion_of(rows, degree):
    for row in rows:
        if row[0] == degree:
            return list(row[2])
    return []


def degree0_defect(levels, elements, label):
    """``H_0(C^H)`` from an independent build of ``d_1^H``."""
    low = Q.invariant_chains(levels[0], elements)
    high = Q.invariant_chains(levels[1], elements)
    if Q.orbits_of(levels[0], elements)["sizes"] != low["sizes"]:
        fail("the fixpoint build and union-find disagree on the vertices", label)
    if Q.orbits_of(levels[1], elements)["sizes"] != high["sizes"]:
        fail("the fixpoint build and union-find disagree on the edges", label)
    cols = Q.invariant_columns(high, low)
    counts = [len(low["live"]), len(high["live"])]
    matrix = Q.dense(cols, counts[0]) if cols else []
    torsion = Q.cokernel_torsion(matrix) if matrix else []
    rank = Q.matrix_rank(matrix) if matrix else 0
    widest = 0
    biggest = 0
    for column in cols:
        widest = max(widest, len(column))
        for value in column.values():
            biggest = max(biggest, abs(value))
    if widest > 2:
        fail("a column of d_1^H meets more than two vertex orbits", label, widest)
    return {"live_vertices": counts[0], "live_edges": counts[1],
            "rank": rank, "h0_torsion": torsion, "widest_column": widest,
            "largest_entry": biggest,
            "entries_checked": sum(len(column) for column in cols)}


def liveness(levels, elements, gens):
    flags = []
    for level in levels:
        if not level:
            flags.append([])
            continue
        flags.append(Q.live_or_dead(level, elements, Q.orbits_of(level, gens)))
    return flags


def analyse_one(board, side, levels, label, gens, order, elements, stored):
    started = time.time()
    name = "%s/%s/%s" % (board, side, label)
    flags = liveness(levels, elements, gens)
    live_counts = [len([f for f in degree_flags if not f]) for degree_flags in flags]
    if live_counts != stored["live_orbits"]:
        fail("the liveness decisions disagree with round 86", name, live_counts,
             stored["live_orbits"])
    counts, cols, _per = Q.geometric_quotient(levels, gens)
    quotient_d2 = Q.check_d2(counts, cols)
    all_live = not any(flags)
    if quotient_d2 and all_live:
        fail("a quotient with no dead orbit is not a complex", name, quotient_d2)
    rows = None
    naive = False
    if not quotient_d2:
        rows, naive = both_rows(counts, cols, name)
    stored_rows = stored["homology"]
    agree = (rows is not None and
             bettis(rows) == [row[1] for row in stored_rows])
    row = {
        "subgroup": label, "order": order,
        "all_counts": counts, "live_counts": live_counts,
        "dead_counts": [len([f for f in degree_flags if f]) for degree_flags in flags],
        "quotient": {"rows": rows, "naive_smith": naive, "d2": quotient_d2,
                     "all_orbits_live": all_live},
        "invariant": {"rows": stored_rows, "h0_torsion": torsion_of(stored_rows, 0)},
        "rank_symmetry_holds_for_quotient": agree,
        "elapsed_seconds": round(time.time() - started, 2),
    }
    if label != "G":
        defect = degree0_defect(levels, elements, name)
        if defect["h0_torsion"] != row["invariant"]["h0_torsion"]:
            fail("the independent degree-0 build disagrees with round 86", name,
                 defect["h0_torsion"], row["invariant"]["h0_torsion"])
        row["degree0_defect"] = defect
    print("  %-24s %5.1fs C/H d2=%s b=%s  rank-symmetry=%s  H0(C^H)=%s  "
          "widest=%s max=%s"
          % (name, time.time() - started, quotient_d2,
             (bettis(rows) if rows else "-"), agree,
             row["invariant"]["h0_torsion"],
             (row.get("degree0_defect") or {}).get("widest_column"),
             (row.get("degree0_defect") or {}).get("largest_entry")))
    return row


def _timing_free(value):
    """``value`` with every ``elapsed_seconds`` key removed, recursively."""
    if isinstance(value, dict):
        return {key: _timing_free(item) for key, item in value.items()
                if key != "elapsed_seconds"}
    if isinstance(value, list):
        return [_timing_free(item) for item in value]
    return value


def published_rows_of(name, side):
    """Round 84's pinned ``[degree, beta, [torsion]]`` for the whole complex."""
    if _PUBLISHED is None:
        raise RuntimeError("round 84 artifact was not loaded")
    for entry in _PUBLISHED["boards"].values():
        if entry["board"] == name and entry["side"] == side:
            # round 84 stores the torsion as one flat list, not per degree: every
            # one of the eight rows is free, so the torsion list is empty and the
            # expected row is the Betti vector with no torsion in any degree.
            betti = entry["betti"]
            flat = sorted(v for v in (entry["torsion"] or []) if v > 1)
            if flat:
                fail("round 84 has torsion where this round expects a free row",
                     name, side, flat)
            return [[k, betti[k], []] for k in range(len(betti))]
    raise RuntimeError("no round 84 row for %s/%s" % (name, side))


def calibration(levels, name, side):
    """Trivial subgroup: the quotient complex is ``C`` itself, so it is round 84."""
    # no generators: every cell is its own orbit, so the quotient complex is C
    counts, cols, _per = Q.geometric_quotient(levels, [])
    published_rows = published_rows_of(name, side)
    rows, naive = both_rows(counts, cols, "%s/%s/1" % (name, side))
    if rows != [list(row) for row in published_rows]:
        fail("the trivial subgroup does not reproduce round 84", name, side, rows,
             published_rows)
    return {"counts": counts, "rows": rows, "naive_smith": naive}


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
        roster = [("G", C82.generators_for(elements, n), order, elements)]
        for p in (2, 3, 5, 7, 11, 13):
            if order % p:
                continue
            found = T.sylow_subgroup(elements, n, p)
            if found["order"] != T.p_power_part(order, p):
                fail("Sylow order is not the p-part", name, p, found["order"])
            roster.append(("Sylow%d" % p, T.generators_for(found["elements"], n),
                           found["order"], found["elements"]))
        entry = {"board": name,
                 "group": {"label": group["label"], "order": order, "n_points": n},
                 "sides": {}}
        for side, lv in (("delta", levels), ("M", m_levels)):
            print("== %s/%s" % (name, side))
            record = published["boards"][name]["sides"][side]["rows"]
            entry["sides"][side] = {
                "f_vector": [len(level) for level in lv],
                "rows": [analyse_one(name, side, lv, label, gens, sub_order,
                                     sub_elements, record[label])
                         for label, gens, sub_order, sub_elements in roster],
                "calibration": calibration(lv, name, side),
            }
        boards[name] = entry
        print("-- %s done %.1fs" % (name, time.time() - started))
    rows = [row for entry in boards.values()
            for side in entry["sides"].values() for row in side["rows"]]
    payload = {"round": 87,
               "aggregate": {
                   "rows": len(rows),
                   "quotient_is_a_complex": sum(1 for row in rows
                                                if row["quotient"]["d2"] == 0),
                   "all_orbits_live": sum(1 for row in rows
                                          if row["quotient"]["all_orbits_live"]),
                   # no row here has every orbit live, so this implication is
                   # *vacuous*: it is recorded with its own flag rather than
                   # presented as evidence for the liveness criterion.
                   "all_live_implies_complex": all(
                       row["quotient"]["d2"] == 0 for row in rows
                       if row["quotient"]["all_orbits_live"]),
                   "all_live_implies_complex_tested_on": sum(
                       1 for row in rows if row["quotient"]["all_orbits_live"]),
                   "complex_but_rank_symmetry_fails": sum(
                       1 for row in rows if row["quotient"]["d2"] == 0
                       and not row["rank_symmetry_holds_for_quotient"]),
                   "complex_and_rank_symmetry_holds": sum(
                       1 for row in rows if row["quotient"]["d2"] == 0
                       and row["rank_symmetry_holds_for_quotient"]),
                   "degree0_defect_rows": sum(1 for row in rows
                                             if "degree0_defect" in row),
                   "widest_column_max": max(
                       (row["degree0_defect"]["widest_column"]
                        for row in rows if "degree0_defect" in row), default=0),
                   "largest_entry_max": max(
                       (row["degree0_defect"]["largest_entry"]
                        for row in rows if "degree0_defect" in row), default=0),
               },
               "what": "the geometric quotient C/H is not the coinvariant complex; "
                       "rank symmetry fails for it and holds for C_H; the degree-0 "
                       "torsion of C^H is a weighted incidence cokernel",
               "boards": boards}
    # The digest must be reproducible, so it cannot cover a wall-clock field:
    # round 85 shipped a digest that changed on every run for exactly that reason.
    digest = hashlib.sha256(json.dumps(_timing_free(payload), sort_keys=True,
                                       default=str).encode()).hexdigest()
    payload["digest"] = digest
    payload["elapsed_seconds"] = round(time.time() - started, 2)
    outdir = os.path.join(HERE, "output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "quotient.json"), "w") as handle:
        json.dump(payload, handle, indent=1, sort_keys=True)
    print("digest", digest, "elapsed", payload["elapsed_seconds"])


if __name__ == "__main__":
    main()
