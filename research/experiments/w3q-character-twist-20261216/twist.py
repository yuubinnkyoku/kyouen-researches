"""Round 108: the character twist -- rounds 88 and 104--107 are the trivial slice.

Rounds 88, 104, 105, 106 and 107 built five complexes around a finite group ``H``
acting on the cap complex ``C``:

    ``D = ker t``,  ``L = C_H / D``,  ``C_H``,  ``C^H``,  ``Q = C^H / im t``

and every one of them used the *trivial* coefficient system.  ``C^H`` is the
``H``-invariants of ``C`` and ``C_H`` its coinvariants, for the module structure in
which ``h`` sends a cell ``sigma`` to ``sgn(h, sigma) . h sigma`` -- the oriented
convention, in which a stabiliser element of odd sign kills the invariant chain.
That is why round 88's "dead" orbits exist at all.

This file replaces the trivial character by an arbitrary homomorphism
``eps: H -> {+-1}``.  For an orbit ``O`` with cell stabiliser ``S`` and orientation
character ``sgn_O: S -> {+-1}``, ``h |-> sgn(h, sigma)`` -- a genuine character,
because ``S`` permutes the vertices of ``sigma`` -- the summand is induced,
``Z.O = Ind_S^H Z_sgn_O``.  Two different adjunctions then give the two sides: the
invariant line uses Frobenius reciprocity (induction as the right adjoint of
restriction, which needs the finite index to identify induction with coinduction),
the coinvariant line uses the tensor form (induction as the left adjoint, which needs
no finite index):

    (Z.O)^H_eps   = Hom_{ZS}(Z_eps, Z_sgn)   =  Z   if eps|_S = sgn_O, else 0
    (Z.O)_{H,eps} = Z_sgn (x)_{ZS} Z_eps     =  Z   if eps|_S = sgn_O, else Z/2

so a single character ``psi_O = eps . sgn_O`` governs both sides, the two sides
differ only by ``Z`` against ``Z/2``, and ``eps = 1`` recovers round 88 exactly.
Consequences, proved in ``README.md`` and gated here:

  * ``C^H_eps`` is free on the ``psi``-live orbits; ``C_{H,eps}`` is free there and
    ``Z/2`` on the ``psi``-dead ones.  Neither depends on anything else.
  * ``Q_eps = C^H_eps / im t_eps`` has ``Z/|Stab_O|`` on the ``psi``-live orbits, so
    the ``|H|``-divisibility behind K2114 is character-independent, while the
    differential and the homology are not.
  * ``t_eps([sigma_O]) = |Stab_O| . x_O`` -- the same diagonal as round 106 -- so the
    gauge identity and ``im t_eps = L_eps`` hold for every ``eps``.

The whole diamond is a functor of the pair ``(complex, coefficient system)``, and
``eps = 1`` is one point of it, not the canonical one.  The regression that ``eps = 1``
reproduces round 107's published rows digit for digit is the main gate on this file.

This file only measures.  Proofs and consequences are in ``README.md``.
"""

import importlib.util
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
BOARDS = ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)")
SIDES = ("M", "delta")
# A row is computed when every degree has at most this many orbit generators in the
# widest complex; larger rows are recorded as skipped with their size, never dropped.
RANK_LIMIT = int(os.environ.get("TWIST_RANK_LIMIT", "40"))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


C82 = _load("capchar108t", os.path.join(EXP, "cap-complex-equivariant-20261209",
                                        "capchar.py"))
M65 = _load("morse108t", os.path.join(EXP, "cap-complex-morse-20261210", "morse.py"))
for extra in ("w3q-coinvariant-blocks-20261211", "w3q-coinvariant-integral-20261211",
              "w3q-transfer-lattice-20261211", "w3q-invariant-complex-20261216"):
    sys.path.insert(0, os.path.join(EXP, extra))
import blocks as B  # noqa: E402
D = _load("diamond108t", os.path.join(EXP, "w3q-diamond-20261216", "diamond.py"))


# ------------------------------------------------------------------- characters
def characters(elements, gens, n):
    """Every ``eps: H -> {+-1}``, as dicts on the whole group.

    A character to ``{+-1}`` is the same thing as an ``F_2``-valued homomorphism, so
    write ``v_i = 1`` when ``eps(g_i) = -1``.  One breadth-first pass over the Cayley
    graph records, for every element, the exponent parity vector ``p(e)`` of any word
    reaching it; every edge then yields the relation vector ``p(e g_i) + p(e) + e_i``,
    and a vector ``v`` is a character exactly when it is orthogonal to all of them.
    Deriving the relations once and then testing ``2^#gens <= 256`` vectors is
    complete, unlike sampling, and avoids re-walking the group per candidate.
    """
    identity = C82.identity(n)
    width = len(gens)
    parity = {identity: 0}
    stack = [identity]
    relations = []
    while stack:
        current = stack.pop()
        base = parity[current]
        for index, gen in enumerate(gens):
            image = C82.compose(current, gen)
            want = base ^ (1 << index)
            seen = parity.get(image)
            if seen is None:
                parity[image] = want
                stack.append(image)
            else:
                relations.append(seen ^ want)
    if len(parity) != len(elements):
        raise RuntimeError("the generators do not generate the group")

    # Row-echelon basis of the relation span, so the orthogonality test is O(#gens).
    echelon = []
    for vector in relations:
        current = vector
        for base in echelon:
            current = min(current, current ^ base)
        if current:
            echelon.append(current)
            echelon.sort(reverse=True)

    tables = []
    for signature in range(1 << width):
        if any(bin(signature & base).count("1") % 2 for base in echelon):
            continue
        tables.append({element: (-1 if bin(signature & bits).count("1") % 2 else 1)
                       for element, bits in parity.items()})
    found = {}
    for table in tables:
        found.setdefault(frozenset(k for k, v in table.items() if v == 1), table)
    return [found[key] for key in sorted(found, key=lambda ker: (-len(ker), sorted(ker)))]


def character_dimension(elements, gens, n):
    """``dim_{F_2} Hom(H, {+-1})``, i.e. the number of independent sign characters."""
    return len(characters(elements, gens, n)).bit_length() - 1


def restriction(eps, sub):
    return {element: eps[element] for element in sub}


# ------------------------------------------------- twisted coefficient propagation
def eps_coefficients(level, gens, eps, record):
    """``coeff(hc) = eps(h) sgn(h,c) coeff(c)``, or ``None`` when no chain exists.

    Same propagation as ``blocks.coefficients`` with ``eps`` folded into the sign.
    A conflict is a witness ``eps(s) sgn(s,c) = -1`` for a stabiliser element ``s``,
    and by Frobenius reciprocity that is exactly the condition for the summand to
    contribute nothing to ``C^H_eps``.
    """
    out = []
    for orbit, rep in enumerate(record["reps"]):
        coeff = {rep: 1}
        changed, conflict = True, False
        while changed and not conflict:
            changed = False
            for gen in gens:
                for cell, value in list(coeff.items()):
                    image = B.shuffle(gen, cell)
                    want = value * eps[gen] * B.sign_of(gen, cell)
                    seen = coeff.get(image)
                    if seen is None:
                        coeff[image] = want
                        changed = True
                    elif seen != want:
                        conflict = True
                        break
                if conflict:
                    break
        if conflict:
            out.append(None)
            continue
        if len(coeff) != record["sizes"][orbit]:
            raise RuntimeError("an eps-invariant chain left its orbit")
        out.append(coeff)
    return out


def eps_bundle(level, gens, eps, record=None):
    """The orbit partition is character-independent, so it can be passed in."""
    if not level:
        return {"reps": [], "index": {}, "sizes": [], "coeffs": [], "dead": [],
                "live": [], "weight": {}}
    if record is None:
        record = B.orbits(level, gens)
    else:
        record = {"reps": record["reps"], "index": record["index"],
                  "sizes": record["sizes"]}
    coeffs = eps_coefficients(level, gens, eps, record)
    record["coeffs"] = coeffs
    record["dead"] = [c is None for c in coeffs]
    record["live"] = [o for o, dead in enumerate(record["dead"]) if not dead]
    record["weight"] = {cell: (1 if record["dead"][orbit] else coeffs[orbit][cell])
                        for cell, orbit in record["index"].items()}
    return record


def eps_blocks(levels, gens, eps, orbit_records=None):
    """``blocks.blocks`` with the eps-twisted coefficient system.

    Copied rather than parameterised because ``C_{H,eps}`` is a different complex,
    not the same one over another ring: its target weights are ``eps``-twisted even
    where the orbit is live.  ``orbit_records``, when given, is the precomputed
    character-independent partition of each level.
    """
    per = [eps_bundle(level, gens, eps,
                      None if orbit_records is None else orbit_records[k])
           for k, level in enumerate(levels)]
    live_of = [{o: i for i, o in enumerate(b["live"])} for b in per]
    dead_of = [{o: i for i, o in enumerate(o for o, f in enumerate(b["dead"]) if f)}
               for b in per]
    A, Bb, Cc, E = {}, {}, {}, {}
    for deg in range(1, len(levels)):
        above, below = per[deg], per[deg - 1]
        a, bcols, ccols, ecols = [], [], [], []
        for orbit, rep in enumerate(above["reps"]):
            acc = {}
            for face, face_sign in B.boundary(rep).items():
                row = below["index"][face]
                acc[row] = acc.get(row, 0) + face_sign * below["weight"][face]
            is_dead = above["dead"][orbit]
            col_a, col_b, col_c, col_e = {}, {}, {}, {}
            for row, value in acc.items():
                if below["dead"][row]:
                    if value % 2:
                        (col_e if is_dead else col_b)[dead_of[deg - 1][row]] = 1
                elif is_dead:
                    if value:
                        col_c[live_of[deg - 1][row]] = value
                elif value:
                    col_a[live_of[deg - 1][row]] = value
            if is_dead:
                ccols.append(col_c)
                ecols.append(col_e)
            else:
                a.append(col_a)
                bcols.append(col_b)
        A[deg], Bb[deg], Cc[deg], E[deg] = a, bcols, ccols, ecols
    return {"per": per, "A": A, "B": Bb, "C": Cc, "E": E,
            "live_counts": [len(b["live"]) for b in per],
            "dead_counts": [len([f for f in b["dead"] if f]) for b in per],
            "all_counts": [len(b["reps"]) for b in per]}


# ------------------------------------------------------------------------ gates
def gates_eps(record, order, complexes, meta, elements, eps):
    """Round 107's gates, with the liveness criterion generalised to ``psi``."""
    out = {"failures": []}
    top = len(record["per"]) - 1

    # (1) im t_eps is isomorphic to L_eps: stabilising the target and un-stabilising
    #     the source turns d^H into A, entry by entry.
    for k in range(1, top + 1):
        left, right = meta["q_orders"][k - 1], meta["q_orders"][k]
        scaled = {}
        for j, column in enumerate(meta["inv_columns"][k]):
            for row, value in column.items():
                num = right[j] * value
                if num % left[row]:
                    out["failures"].append(["im_t_not_divisible", k, row, j])
                    continue
                scaled.setdefault(row, {})[j] = num // left[row]
        for j, column in enumerate(meta["live_columns"][k]):
            for row, value in column.items():
                if scaled.get(row, {}).get(j, 0) != value:
                    out["failures"].append(["im_t_not_L", k, row, j])
        for row, column in scaled.items():
            for j, value in column.items():
                if meta["live_columns"][k][j].get(row, 0) != value:
                    out["failures"].append(["im_t_not_L_extra", k, row, j])

    # (2) the C block of the twisted coinvariant complex is zero, per degree.
    for k in range(1, top + 1):
        for column in record["C"].get(k, []):
            if column:
                out["failures"].append(["c_block_nonzero", k, dict(column)])

    # (3) the liveness criterion, re-decided against the whole group: an orbit is
    #     psi-live iff eps(s) sgn(s, rep) = +1 for every stabiliser element s.
    scanned = scanned_dead = 0
    for k in range(top + 1):
        level = record["per"][k]
        for orbit, is_dead in enumerate(level["dead"]):
            rep = level["reps"][orbit]
            count = 0
            positive = True
            for perm in elements:
                if B.shuffle(perm, rep) == rep:
                    count += 1
                    if eps[perm] * B.sign_of(perm, rep) < 0:
                        positive = False
            if count != order // level["sizes"][orbit]:
                out["failures"].append(["stab_order", k, orbit, count])
            if is_dead:
                scanned_dead += 1
                if positive:
                    out["failures"].append(["psi_dead_orbit_has_no_witness", k, orbit])
            else:
                scanned += 1
                if not positive:
                    out["failures"].append(["psi_live_orbit_has_witness", k, orbit])
    out["scanned_orbits"] = scanned
    out["scanned_dead"] = scanned_dead

    # (4) ranks: the gauge is a diagonal similarity, so it preserves every rank.
    for k in range(top + 1):
        ranks = {name: D.free_rank(complexes[name][k]) for name in complexes}
        if ranks["L"] != ranks["C^H"] or ranks["L"] != ranks["C_H"]:
            out["failures"].append(["rank_mismatch", k, ranks])
        if ranks["D"] or ranks["Q"]:
            out["failures"].append(["unexpected_free_part", k, ranks])

    # (5) D is 2-torsion, so odd primes see H_*(C_H) and H_*(L) the same way.
    for k in range(top + 1):
        for p in D.primes_below(14):
            if p == 2:
                continue
            if D.prime_part(complexes["D"][k], p):
                out["failures"].append(["dead_complex_odd_torsion", k, p])
            if D.prime_part(complexes["C_H"][k], p) != D.prime_part(complexes["L"][k], p):
                out["failures"].append(["odd_primary_mismatch", k, p])

    # (6) Q_eps has summand orders |Stab_O|, so p not dividing |H| sees nothing.
    for k in range(top + 1):
        for p in D.primes_below(20):
            if order % p == 0:
                continue
            if D.prime_part(complexes["Q"][k], p):
                out["failures"].append(["q_has_p_torsion", k, p])
            if D.prime_part(complexes["C^H"][k], p) != D.prime_part(complexes["L"][k], p):
                out["failures"].append(["localisation", k, p])

    # (7) the torsion-Euler product of a bounded complex of finite groups.
    hom_num, hom_den = D.torsion_euler(complexes, top)
    chn_num, chn_den = D.chain_euler(meta, top)
    out["torsion_euler_homology"] = D.reduce_fraction(hom_num, hom_den)
    out["torsion_euler_chain"] = D.reduce_fraction(chn_num, chn_den)
    if hom_num * chn_den != chn_num * hom_den:
        out["failures"].append(["torsion_euler", [hom_num, hom_den], [chn_num, chn_den]])
    return out


# ------------------------------------------------------------------------ witness
def witness():
    """A hand-computable complex where eps = 1 and eps = sgn differ.

    ``C_2 = {1, t}`` on two vertices ``a, b`` swapped by ``t``, and one edge ``e``
    between them, so ``t e = -e`` in the oriented convention and ``d e = b - a``.
    Hand computation:

        C^H        = (0  --?--> Z)         H_0 = Z,      H_1 = 0
        C^H_sgn    = (Z --(-1)--> Z)       H_0 = 0,      H_1 = 0
        C_H        = (Z/2 --0--> Z)        H_0 = Z,      H_1 = Z/2
        C_{H,sgn}  = (Z --(-2)--> Z)       H_0 = Z/2,    H_1 = 0

    The edge orbit has stabiliser ``C_2`` with ``sgn(t, e) = -1``, so it is live for
    ``eps = sgn`` and dead for ``eps = 1``; the vertex orbit is free, so it is live
    for both.  Both liveness rules and both differentials are exercised.
    """
    n = 2
    swap = (1, 0)
    identity = (0, 1)
    elements = [identity, swap]
    gens = [swap]
    # levels[0] = vertices, levels[1] = edges, as vertex bitmasks.
    levels = [[1, 2], [3]]
    vertices = {1: 0, 2: 1}
    reports = []
    for label, eps in (("trivial", {identity: 1, swap: 1}),
                       ("sign", {identity: 1, swap: -1})):
        record = eps_blocks(levels, gens, eps)
        complexes, meta = D.diamond(record, len(elements))
        reports.append({"eps": label,
                        "types": {name: [D.type_string(value[k])
                                         for k in sorted(value)]
                                  for name, value in complexes.items()},
                        "record": record, "complexes": complexes, "meta": meta})
    return {"n": n, "reports": reports, "vertices": vertices}


# ------------------------------------------------------------------------- sweep
def row_for(name, side, label, gens, sub, sub_order, levels, eps, eps_label,
            orbit_records=None, widest=None, eps_values=None):
    if widest is None:
        record = eps_blocks(levels, gens, eps, orbit_records)
        widest = max(max(record["live_counts"]), max(record["dead_counts"]),
                     max(record["all_counts"]))
    row = {"board": name, "side": side, "subgroup": label, "order": sub_order,
           "eps": eps_label, "widest": widest}
    if eps_values is not None:
        row["eps_kernel"] = eps_values
    if widest > RANK_LIMIT:
        row["skipped"] = "widest=%d > %d" % (widest, RANK_LIMIT)
        return row
    record = eps_blocks(levels, gens, eps, orbit_records)
    row["live_counts"] = record["live_counts"]
    row["dead_counts"] = record["dead_counts"]
    row["all_counts"] = record["all_counts"]
    started = time.time()
    try:
        complexes, meta = D.diamond(record, sub_order)
    except (D.BoundaryOutsideCycles, ValueError) as error:
        row["raised"] = "%s: %s" % (type(error).__name__, error)
        return row
    row["types"] = {cname: [D.type_string(value[k]) for k in sorted(value)]
                    for cname, value in complexes.items()}
    row["q_sizes"] = [list(orders) for orders in meta["q_orders"]]
    # A gate that raises must be recorded as a failed row, not abort the sweep: gate (4)
    # fires on a free summand in Q and gate (7) then multiplies by ``None``.
    try:
        gate = gates_eps(record, sub_order, complexes, meta, sub, eps)
    except (TypeError, ValueError, ZeroDivisionError) as error:
        row["gate_error"] = "%s: %s" % (type(error).__name__, error)
        row["failures"] = [["gate_raised", type(error).__name__]]
        return row
    row["failures"] = gate["failures"]
    row["scanned_orbits"] = gate["scanned_orbits"]
    row["scanned_dead"] = gate["scanned_dead"]
    row["torsion_euler"] = [gate["torsion_euler_homology"], gate["torsion_euler_chain"]]
    row["seconds"] = round(time.time() - started, 2)
    return row


def roster(order, elements, n):
    out = [("G", C82.generators_for(elements, n), elements, order)]
    for p in (2, 3, 5):
        if order % p:
            continue
        found = D.T.sylow_subgroup(elements, n, p)
        sub = found["elements"]
        out.append(("Sylow%d" % p, C82.generators_for(sub, n), sub, len(sub)))
    return out


def sweep(names=BOARDS, verbose=True):
    report = {"round": 108, "rank_limit": RANK_LIMIT, "rows": [], "characters": {}}
    for name in names:
        group = C82.board_group(name)
        elements, n = group["elements"], group["n"]
        order = len(elements)
        levels, m_levels = M65.board_complexes(name)
        global_gens = C82.generators_for(elements, n)
        whole = characters(elements, global_gens, n)
        report["characters"][name] = {
            "order": order, "count": len(whole),
            "kernels": [len([e for e, v in table.items() if v == 1])
                        for table in whole]}
        for side, lv in (("M", m_levels), ("delta", levels)):
            for label, gens, sub, sub_order in roster(order, elements, n):
                # The characters of the row's own group: restricting G's characters
                # would miss nothing but would report the same trivial row once per
                # global character, so each subgroup is enumerated directly.
                own = (whole if label == "G"
                       else characters(sub, C82.generators_for(sub, n), n))
                # The orbit partition does not depend on eps, so build it once and
                # use its widest degree to decide whether the row is affordable.
                orbit_records = [B.orbits(level, gens) for level in lv]
                widest = max(len(record["reps"]) for record in orbit_records)
                for index, table in enumerate(own):
                    eps = restriction(table, sub)
                    trivial = all(value == 1 for value in eps.values())
                    eps_label = "1" if trivial else "eps%d" % index
                    row = row_for(name, side, label, gens, sub, sub_order, lv, eps,
                                  eps_label, orbit_records, widest,
                                  len([e for e, v in eps.items() if v == 1]))
                    report["rows"].append(row)
                    with open(os.path.join(HERE, "output", "twist-partial.json"), "w") as h:
                        json.dump(report, h, indent=1, sort_keys=True)
                    if verbose:
                        if row.get("skipped"):
                            print("%-7s %-5s %-7s eps=%-5s |H|=%-6d SKIP %s"
                                  % (name, side, label, eps_label, sub_order,
                                     row["skipped"]))
                        else:
                            print("%-7s %-5s %-7s eps=%-5s |H|=%-6d live=%-2d dead=%-2d "
                                  "fail=%-2d %.1fs"
                                  % (name, side, label, eps_label, sub_order,
                                     max(row["live_counts"]), max(row["dead_counts"]),
                                     len(row["failures"]), row["seconds"]))
                        sys.stdout.flush()
    return report


def main():
    report = sweep()
    rows = report["rows"]
    computed = [row for row in rows if "types" in row]
    report["aggregate"] = {
        "rows": len(rows),
        "computed": len(computed),
        "skipped": sum(1 for row in rows if row.get("skipped")),
        "raised": sum(1 for row in rows if row.get("raised")),
        "failures": sum(len(row["failures"]) for row in computed),
        "torsion_euler_checked": sum(1 for row in computed if row["torsion_euler"][0] ==
                                     row["torsion_euler"][1]),
        "trivial_rows": sum(1 for row in computed if row["eps"] == "1"),
        "twisted_rows": sum(1 for row in computed if row["eps"] != "1"),
        "rows_with_dead": sum(1 for row in computed if any(row["dead_counts"])),
        "rows_only_dead_under_twist": sum(
            1 for row in computed if row["eps"] != "1" and any(row["dead_counts"])),
    }
    with open(os.path.join(HERE, "output", "twist.json"), "w") as h:
        json.dump(report, h, indent=1, sort_keys=True)
    print(json.dumps(report["aggregate"], indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
