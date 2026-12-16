"""Round 115 driver: the geometric fixed sets of the four cap complexes.

Rows are (board, subgroup).  Four families:

* ``identity`` -- the gate that the machinery reproduces ``Delta`` itself;
* ``full``     -- the whole collineation group, which is transitive on every board;
* ``element``  -- one row per *type* (orbit-size multiset) of element of prime-power
  order, together with a uniformity check that every element of the type gives the
  same fixed complex Euler characteristic;
* ``sylow``    -- a Sylow ``p``-subgroup, the subgroups the invariant side used.

No long-running search is started: every board is one of the four the corpus
already owns, and everything is an exhaustive enumeration over them.
"""

import json
import os
import sys
import time

import fixedpoint as F

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
PRIMES = (2, 3, 5)
BOARDS = tuple(os.environ.get("FIXED_BOARDS", "doily|GQ(2,4)|W(3,3)|H(3,4)").split("|"))
CHAR_PRIME = {"doily": 2, "GQ(2,4)": 2, "W(3,3)": 3, "H(3,4):": 2, "H(3,4)": 2}
UNIFORM_ALL = 200      # test every member of a type up to this size
UNIFORM_SAMPLE = 25    # otherwise this many, evenly spaced
EXACT_LIMIT = F.HOMOLOGY_FACE_LIMIT


def chi_of(adj, n, subgroup):
    levels, _caps = F.fixed_complex(F.subgroup_orbits(subgroup, n), adj)
    return F.euler(F.fvector(levels))


def class_uniformity(adj, n, members):
    """Do all elements of one type give the same chi?  Every one, or an even sample."""
    if len(members) <= UNIFORM_ALL:
        picked = members
    else:
        step = len(members) / UNIFORM_SAMPLE
        picked = [members[int(i * step)] for i in range(UNIFORM_SAMPLE)]
    per = [(g, chi_of(adj, n, [g])) for g in picked]
    values = sorted({value for _g, value in per})
    return {"tested": len(picked), "values": values, "uniform": len(values) == 1,
            "pairs": per}


def conjugacy_class(g, gens, n):
    """The class of ``g`` under conjugation, by BFS with the given generators."""
    start = tuple(g)
    seen = {start}
    stack = [start]
    while stack:
        x = stack.pop()
        for s in gens:
            inv = F.inverse(s)
            y = F.compose(F.compose(s, x), inv)
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return seen


def measure(name, adj, n, alpha, label, subgroup, prime, order, kind):
    """One row: the fixed complex of ``<subgroup>`` and every gate attached to it."""
    orbits = F.subgroup_orbits(subgroup, n)
    sizes = sorted((len(orb) for orb in orbits), reverse=True)
    levels, caps = F.fixed_complex(orbits, adj)
    fv = F.fvector(levels)
    chi = F.euler(fv)
    faces = sum(fv)
    delta_chi = F.PUBLISHED_CHI[name]
    row = {
        "board": name,
        "kind": kind,
        "group": label,
        "prime": prime,
        "subgroup_order": len(subgroup),
        "element_order": order,
        "fixed_points": sizes.count(1),
        "type_sizes": sizes,
        "orbit_sizes": sizes,
        "orbits": len(orbits),
        "cap_orbits": len(caps),
        "f_vector": fv,
        "dimension": F.dimension(fv),
        "faces": faces,
        "chi_fixed": chi,
        "chi_delta": delta_chi,
        "congruence_ok": bool(prime is None or (chi - delta_chi) % prime == 0),
        "dimension_bound_ok": bool(F.dimension(fv) <= alpha - 1),
        "orbit_sizes_p_power": bool(
            prime is None or all(len(orb) == 1 or len(orb) % prime == 0 for orb in orbits)),
    }
    if kind == "element":
        g = subgroup[0]
        row["psi_corpus"] = F.psi_corpus(g, adj, n)
        row["psi_plus_one_ok"] = bool(row["psi_corpus"] + 1 == chi)
        row["lefschetz"] = F.lefschetz_bruteforce(g, adj, n)
        row["lefschetz_ok"] = bool(row["lefschetz"] == chi)
    if faces and faces <= EXACT_LIMIT and levels:
        row["betti_exact"] = F.betti_exact(levels)
        if prime:
            row["betti_mod_p"] = F.betti_mod_p(levels, prime)
    return row


def board_rows(name, log):
    board = F.board(name)
    n, adj, alpha, elements = board["n"], board["adj"], board["alpha"], board["elements"]
    label = board["label"]
    total = len(elements)
    rows, notes = [], []
    log("== %s n=%d |G|=%d alpha=%d %s" % (name, n, total, alpha, label))

    rows.append(measure(name, adj, n, alpha, label, [F.identity(n)], None, 1, "identity"))
    rows.append(measure(name, adj, n, alpha, label, elements, None, total, "full"))

    gens = F.T.generators_for(elements, n)
    kinds = {}
    for g in elements:
        sizes, _fixed = F.signature(g, n)
        order = F.order_from_cycle_type(g, n)
        kind = None
        for p in PRIMES:
            if total % p or order == 1:
                continue
            probe = p
            while order % probe == 0:
                probe *= p
            if probe // p != order:
                continue
            kind = (p, 1 if order == p else 2)
            break
        if kind:
            kinds.setdefault(kind, []).append(g)

    for p in PRIMES:
        if total % p:
            continue
        for tier, label_text in ((1, "order p"), (2, "order p^k, k>=2")):
            pool = kinds.get((p, tier))
            if not pool:
                continue
            classes = F.conjugacy_classes(pool, gens, n)
            for cls in sorted(classes, key=lambda c: (len(c), c[0])):
                g = cls[0]
                order = F.order_from_cycle_type(g, n)
                row = measure(name, adj, n, alpha, label, [g], p, order, "element")
                values = sorted({chi_of(adj, n, [h]) for h in cls})
                row["class_size"] = len(cls)
                row["class_chi_values"] = values
                row["class_uniform"] = len(values) == 1
                row["tier"] = tier
                rows.append(row)
                log("   p=%d order=%d fixed=%d chi=%d caps=%d class=%d %s"
                    % (p, order, row["fixed_points"], row["chi_fixed"],
                       row["cap_orbits"], len(cls), "uniform" if row["class_uniform"]
                       else "NONUNIFORM"))
        found = F.sylow(elements, n, p)
        row = measure(name, adj, n, alpha, label, sorted(found["elements"]), p,
                      found["order"], "sylow")
        rows.append(row)
        log("   sylow p=%d |P|=%d fixed=%d caps=%d chi=%d"
            % (p, found["order"], row["fixed_points"], row["cap_orbits"], row["chi_fixed"]))

    # where the orbit-size type is strictly coarser than the class
    by_type = {}
    for row in rows:
        if row["kind"] == "element":
            key = (row["prime"], row["element_order"], tuple(row["type_sizes"]))
            by_type.setdefault(key, set()).add(row["chi_fixed"])
    for key, values in sorted(by_type.items()):
        if len(values) > 1:
            notes.append({"prime": key[0], "element_order": key[1],
                          "orbit_sizes": list(key[2]), "chi_values": sorted(values)})
    return rows, notes


def baer_check(log):
    """Is the 15-point fixed complex of an H(3,4) involution a doily?  Compare the graphs."""
    h = F.board("H(3,4)")
    n, adj = h["n"], h["adj"]
    target = None
    for g in h["elements"]:
        if F.power(g, 2) != F.identity(n):
            continue
        orbs = F.subgroup_orbits([g], n)
        fixed = [orb[0] for orb in orbs if len(orb) == 1]
        if len(fixed) == 15:
            target = fixed
            break
    if target is None:
        return {"found": False}
    noncol = F.LK.noncollinear(adj, n)
    sub = [0] * 15
    for a, u in enumerate(target):
        for b, v in enumerate(target):
            if a != b and (noncol[u] >> v) & 1:
                sub[a] |= 1 << b
    d = F.board("doily")
    degrees = sorted({bin(sub[i]).count("1") for i in range(15)})
    adjacent = [(a, b) for a in range(15) for b in range(a + 1, 15) if (sub[a] >> b) & 1]
    apart = [(a, b) for a in range(15) for b in range(a + 1, 15) if not (sub[a] >> b) & 1]
    result = {
        "found": True,
        "fixed_points": len(target),
        "degree": degrees,
        "lambda": sorted({bin(sub[a] & sub[b]).count("1") for a, b in adjacent}),
        "mu": sorted({bin(sub[a] & sub[b]).count("1") for a, b in apart}),
        "isomorphic_to_doily": F.graph_isomorphic(sub, F.LK.noncollinear(d["adj"], d["n"])),
    }
    log("   Baer check: %s" % result)
    return result


def char_prime_note(rows):
    out = {}
    for name in F.BOARDS:
        best = None
        for row in rows:
            if row["board"] != name or row["kind"] != "element":
                continue
            if best is None or row["fixed_points"] > best["fixed_points"]:
                best = row
        if best:
            out[name] = {"prime": best["prime"], "element_order": best["element_order"],
                         "fixed_points": best["fixed_points"],
                         "chi_fixed": best["chi_fixed"]}
    return out


def main():
    started = time.time()
    os.makedirs(OUT, exist_ok=True)
    lines = []

    def log(text):
        lines.append(text)
        print(text)
        sys.stdout.flush()

    rows, notes = [], []
    for name in BOARDS:
        new_rows, new_notes = board_rows(name, log)
        rows.extend(new_rows)
        notes.extend([dict(item, board=name) for item in new_notes])
    baer = baer_check(log)
    charprime = char_prime_note(rows)

    element_rows = [row for row in rows if row["kind"] == "element"]
    gates = {
        "identity_chi_matches_published": all(
            row["chi_fixed"] == row["chi_delta"]
            for row in rows if row["kind"] == "identity"),
        "identity_dimension_is_alpha_minus_one": all(
            row["dimension"] == F.PUBLISHED_ALPHA[row["board"]] - 1
            for row in rows if row["kind"] == "identity"),
        "psi_plus_one_equals_chi": all(
            row["psi_plus_one_ok"] for row in element_rows),
        "lefschetz_equals_chi": all(row["lefschetz_ok"] for row in element_rows),
        "congruence_mod_p": all(row["congruence_ok"] for row in rows
                                if row["kind"] != "identity"),
        "dimension_bound": all(row["dimension_bound_ok"] for row in rows),
        "orbit_sizes_are_p_powers": all(row["orbit_sizes_p_power"] for row in rows),
        "full_group_fixed_complex_empty": all(
            row["cap_orbits"] == 0 for row in rows if row["kind"] == "full"),
        "congruence_on_every_class_member": all(
            (value - F.PUBLISHED_CHI[row["board"]]) % row["prime"] == 0
            for row in element_rows for value in row["class_chi_values"]),
        "class_uniform": all(row["class_uniform"] for row in element_rows),
        "no_fixed_points_yet_nonempty": any(
            row["fixed_points"] == 0 and row["cap_orbits"] > 0 for row in element_rows),
        "sylow_fixed_points_at_most_two": all(
            row["fixed_points"] <= 2 for row in rows if row["kind"] == "sylow"),
        "char_prime_has_most_fixed_points": all(
            charprime[name]["prime"] == CHAR_PRIME[name] for name in charprime),
    }

    payload = {
        "round": 115,
        "boards": list(BOARDS),
        "rows": rows,
        "gates": gates,
        "baer": baer,
        "char_prime": charprime,
        "type_coarser_than_class": notes,
        "published_chi": F.PUBLISHED_CHI,
    }
    text = json.dumps(payload, indent=1, sort_keys=True)
    with open(os.path.join(OUT, "fixed.json"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    with open(os.path.join(OUT, "run.log"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(lines) + "\n")

    print("rows=%d" % len(rows))
    print(json.dumps(gates, indent=1, sort_keys=True))
    print("elapsed %.1fs" % (time.time() - started))
    failed = [key for key, value in gates.items() if value is False]
    if failed:
        print("FAILED GATES: %s" % failed)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
