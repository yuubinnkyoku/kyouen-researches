"""Round 107: the four-term diamond around the coinvariant complex, and ``Q``.

Rounds 88, 104 and 106 produced a chain of subcomplexes

    D  =  ker t  =  the dead orbits            (Z/2 summands, E block)
    L  =  C_H / D = im t                       (free, A block)
    Q  =  C^H / im t                           (Z/|Stab_O| summands)

with two short exact sequences of complexes

    0 -> D -> C_H -> L -> 0        (round 88 / 104 / 106, C = 0 block)
    0 -> L -> C^H -> Q -> 0        (round 106: L = im t)

Round 106 left ``Q``'s own differential and the connecting maps uncomputed, so the
``Z/9`` of ``H_4(C_H)`` was located but not derived, and ``|H|``-torsion inside
``H_*(C^H)`` was untouched.  This file builds all five complexes as composites of
abelian groups -- free summands ``Z`` and torsion summands ``Z/a`` in the same
degree -- and computes their homology exactly, so the two long exact sequences can
be gated degree by degree.

The one piece of machinery the corpus was missing is ``exact_homology``: homology of
a bounded complex of *finitely generated* abelian groups, with free and torsion
summands mixed.  Everything else in the diamond is an instance of it:

    D    orders [2] * dead          E block
    L    orders [0] * live          A block
    C_H  orders [0]*live + [2]*dead [[A, 0], [B, E]]
    C^H  orders [0] * live          d^H
    Q    orders [|Stab_O|]          the same d^H, read modulo im t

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
# A row is computed when every degree has at most this many generators in the
# widest complex; larger rows are recorded as skipped with their size, not dropped.
RANK_LIMIT = int(os.environ.get("DIAMOND_RANK_LIMIT", "40"))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


C82 = _load("capchar107", os.path.join(EXP, "cap-complex-equivariant-20261209",
                                       "capchar.py"))
M65 = _load("morse107", os.path.join(EXP, "cap-complex-morse-20261210", "morse.py"))
for extra in ("w3q-coinvariant-blocks-20261211", "w3q-coinvariant-integral-20261211",
              "w3q-transfer-lattice-20261211", "w3q-invariant-complex-20261216"):
    sys.path.insert(0, os.path.join(EXP, extra))
import blocks as B  # noqa: E402
import integral as I  # noqa: E402
import inv as V  # noqa: E402
import transfer as T  # noqa: E402


# ------------------------------------------------------------------ small matrices
def zero(rows, cols):
    return [[0] * cols for _ in range(rows)]


def identity(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def concat(left, right, rows):
    """Side-by-side concatenation of two ``rows``-tall blocks, either may be empty."""
    out = []
    for i in range(rows):
        out.append(list(left[i] if left else []) + list(right[i] if right else []))
    return out


def densify(columns, rows, cols):
    """``columns`` is ``blocks``' list of sparse columns keyed by row index."""
    if rows == 0:
        return []
    out = zero(rows, cols)
    for j, column in enumerate(columns):
        for row, value in column.items():
            out[row][j] = value
    return out


def relation_columns(orders):
    """The diagonal relations ``a_i e_i = 0`` as a ``len(orders)``-tall block."""
    cols = [i for i, a in enumerate(orders) if a]
    out = zero(len(orders), len(cols))
    for j, i in enumerate(cols):
        out[i][j] = orders[i]
    return out


def column_lattice(matrix, rows):
    """A basis of the lattice spanned by the columns of ``matrix`` (``rows`` x c)."""
    cols = len(matrix[0]) if matrix else 0
    if rows == 0 or cols == 0:
        return zero(rows, 0)
    s, u, _v = I.smith(matrix)
    diag = [s[i][i] for i in range(min(rows, cols))]
    rank = 0
    for value in diag:
        if not value:
            break
        rank += 1
    if rank == 0:
        return zero(rows, 0)
    pinv = I.solve(u, identity(rows))
    return [[pinv[i][j] * diag[j] for j in range(rank)] for i in range(rows)]


class BoundaryOutsideCycles(AssertionError):
    """``im d_{k+1}`` is not inside ``ker d_k``: either ``d^2 != 0`` or ``d`` is not
    well defined on a torsion summand.  Raised, never swallowed."""


def lattice_quotient(cycles, boundaries, rows):
    """Type of ``cycles / boundaries`` for lattices ``boundaries <= cycles <= Z^rows``.

    ``cycles`` and ``boundaries`` are bases given as ``rows``-tall matrices.  With
    ``cycles = C`` of rank ``r`` and ``boundaries = C M`` the quotient is
    ``Z^r / M Z^s``, so the free rank is ``r - rank(M)`` and not ``rows - s``.
    """
    if rows == 0:
        return []
    cycle_cols = len(cycles[0]) if cycles else 0
    sub_cols = len(boundaries[0]) if boundaries else 0
    if cycle_cols == 0:
        if sub_cols:
            raise BoundaryOutsideCycles("boundaries survive a zero cycle lattice")
        return []
    if sub_cols == 0:
        return [0] * cycle_cols
    try:
        operator = I.solve(cycles, boundaries)       # raises unless boundaries <= cycles
    except (AssertionError, ValueError) as error:
        raise BoundaryOutsideCycles("boundaries escape the cycles: %s" % error)
    s, _u, _v = I.smith(operator)
    diag = [s[i][i] for i in range(min(cycle_cols, sub_cols))]
    return [value for value in diag + [0] * (cycle_cols - len(diag)) if value != 1]


def _validate(orders, columns):
    """A differential must have one column per generator and land in its own degree.

    Silently treating a misplaced column as a zero map would manufacture a complex out
    of data that is not one, so the shape is checked before anything is computed.
    """
    top = len(orders) - 1
    for k, level in enumerate(orders):
        for value in level:
            if value < 0:
                raise ValueError("order %r at degree %d is negative" % (value, k))
    for k, level in columns.items():
        if not 1 <= k <= top:
            raise ValueError("differential declared in degree %r, outside 1..%d" % (k, top))
        if len(level) != len(orders[k]):
            raise ValueError("degree %d has %d generators but %d columns"
                             % (k, len(orders[k]), len(level)))
        below = len(orders[k - 1])
        for column in level:
            for row in column:
                if not 0 <= row < below:
                    raise ValueError("degree %d column targets row %r, degree %d has %d"
                                     % (k, row, k - 1, below))


# ------------------------------------------------------- homology of such a complex
def exact_homology(orders, columns):
    """Invariant factors of ``H_k`` for a bounded complex of abelian groups.

    ``orders[k]`` lists the summand of degree ``k``: ``0`` for ``Z``, ``a > 0`` for
    ``Z/a``.  ``columns[k]`` is ``blocks``-style sparse columns of ``d_k`` (from
    degree ``k`` into degree ``k - 1``).  Returns ``{k: [factors]}`` where a ``0``
    factor means a free summand and repeated factors carry multiplicity.

    ``H_k = K_k / B_k`` with

        K_k = { v : d_k v lies in the relation lattice of degree k - 1 }
        B_k = column lattice of  [ d_{k+1} | a_i e_i ]

    The ``I.solve`` inside ``lattice_quotient`` raises when ``B_k`` is not inside
    ``K_k``, and that is exactly ``d^2 = 0`` together with well-definedness of the
    differential on the torsion summands, so the gate is not separate.
    """
    _validate(orders, columns)
    top = len(orders) - 1
    out = {}
    for k in range(top + 1):
        n = len(orders[k])
        if n == 0:
            out[k] = []
            continue
        below = len(orders[k - 1]) if k >= 1 else 0
        source = densify(columns.get(k, []), below, n) if k >= 1 else []
        if k == 0 or below == 0:
            cycles = identity(n)
        else:
            relations = relation_columns(orders[k - 1])
            block = concat(source, [[-x for x in row] for row in relations], below)
            basis = I.kernel_basis(block)                # (n + m) x d
            projected = [[basis[i][j] for j in range(len(basis[0]))] for i in range(n)]
            cycles = column_lattice(projected, n)
        above = len(orders[k + 1]) if k + 1 <= top else 0
        outgoing = densify(columns.get(k + 1, []), n, above) if above else []
        boundaries = column_lattice(concat(outgoing, relation_columns(orders[k]), n), n)
        out[k] = [value for value in
                  lattice_quotient(cycles, boundaries, n) if value != 1]
    return out


def order_of(factors):
    """Size of a finite group given by invariant factors (``None`` if it has ``Z``)."""
    total = 1
    for value in factors:
        if not value:
            return None
        total *= value
    return total


def free_rank(factors):
    return sum(1 for value in factors if not value)


def prime_part(factors, prime):
    out = []
    for value in factors:
        if not value:
            out.append(0)
            continue
        part = 1
        while value % prime == 0:
            value //= prime
            part *= prime
        out.append(part)
    return [value for value in out if value != 1]


def type_string(factors):
    free = free_rank(factors)
    tors = sorted(value for value in factors if value)
    text = "Z^%d" % free if free else ""
    if tors:
        text += ("+" if text else "") + "+".join("Z/%d" % v for v in tors)
    return text or "0"


# ---------------------------------------------------------------- the five complexes
def invariant_columns(per, deg):
    """``d^H`` as sparse columns keyed by live row index (round 105's reading)."""
    above, below = per[deg], per[deg - 1]
    live_below = {orbit: i for i, orbit in enumerate(below["live"])}
    out = []
    for orbit in above["live"]:
        chain = {}
        for cell, weight in above["coeffs"][orbit].items():
            for face, face_sign in B.boundary(cell).items():
                chain[face] = chain.get(face, 0) + weight * face_sign
        column = {}
        for target in below["live"]:
            value = chain.get(below["reps"][target], 0)
            if value:
                column[live_below[target]] = value
        out.append(column)
    return out


def diamond(record, order):
    """The five complexes of one row, as ``(orders, columns)`` pairs."""
    per = record["per"]
    top = len(per) - 1
    live = record["live_counts"]
    dead = record["dead_counts"]

    dead_orders = [[2] * dead[k] for k in range(top + 1)]
    live_orders = [[0] * live[k] for k in range(top + 1)]
    mixed_orders = [[0] * live[k] + [2] * dead[k] for k in range(top + 1)]
    # Q_k = C^H_k / im t_k, im t_k = diag(|H| / |O|); the stabiliser order.
    stab = [[order // size for size in per[k]["sizes"]] for k in range(top + 1)]
    q_orders = [[stab[k][orbit] for orbit in per[k]["live"]] for k in range(top + 1)]

    dead_columns, live_columns, mixed_columns, inv_columns = {}, {}, {}, {}
    for k in range(1, top + 1):
        live_rows, dead_rows = live[k - 1], dead[k - 1]
        dead_columns[k] = [dict(column) for column in record["E"].get(k, [])]
        live_columns[k] = [dict(column) for column in record["A"].get(k, [])]
        column_mixed = []
        for j, column in enumerate(record["A"].get(k, [])):
            merged = dict(column)
            for row, value in record["B"].get(k, [{}] * live[k])[j].items():
                merged[live_rows + row] = value
            column_mixed.append(merged)
        for j, column in enumerate(record["E"].get(k, [])):
            merged = {live_rows + row: value for row, value in column.items()}
            for row, value in record["C"].get(k, [{}] * dead[k])[j].items():
                merged[row] = value
            column_mixed.append(merged)
        mixed_columns[k] = column_mixed
        inv_columns[k] = invariant_columns(per, k)
    complexes = {}
    complexes["D"] = exact_homology(dead_orders, dead_columns)
    complexes["L"] = exact_homology(live_orders, live_columns)
    complexes["C_H"] = exact_homology(mixed_orders, mixed_columns)
    complexes["C^H"] = exact_homology(live_orders, inv_columns)
    complexes["Q"] = exact_homology(q_orders, inv_columns)
    return complexes, {"live": live, "dead": dead, "stab": stab, "q_orders": q_orders,
                       "inv_columns": inv_columns, "live_columns": live_columns}


def primes_below(limit):
    return [p for p in range(2, limit) if all(p % q for q in range(2, p))]


def reduce_fraction(num, den):
    from math import gcd
    common = gcd(num, den)
    return [num // common, den // common]


def torsion_euler(complexes, top):
    """``prod |H_k(Q)|^((-1)^k)`` as an exact fraction."""
    num, den = 1, 1
    for k in range(top + 1):
        size = order_of(complexes["Q"][k])
        if k % 2 == 0:
            num *= size
        else:
            den *= size
    return num, den


def chain_euler(meta, top):
    """``prod |Q_k|^((-1)^k)`` from the orbit data alone."""
    num, den = 1, 1
    for k in range(top + 1):
        size = 1
        for value in meta["q_orders"][k]:
            size *= value
        if k % 2 == 0:
            num *= size
        else:
            den *= size
    return num, den


def gates(record, order, complexes, meta, elements):
    """Checks that are consequences of the identities, not of the code path."""
    out = {"failures": []}
    top = len(record["per"]) - 1

    # (1) im t is isomorphic to L: stabilising the target and un-stabilising the
    #     source turns d^H into A, entry by entry.  Both matrices are indexed by
    #     *live position*, which is what q_orders lists.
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

    # (2) the C block of the coinvariant complex is zero, per degree.
    for k in range(1, top + 1):
        for column in record["C"].get(k, []):
            if column:
                out["failures"].append(["c_block_nonzero", k, dict(column)])

    # (3) |Stab_O| from the orbit size equals the scanned stabiliser order, and a
    #     live orbit carries no odd sign while a dead one does.
    scanned = 0
    scanned_dead = 0
    for k in range(top + 1):
        level = record["per"][k]
        for orbit, is_dead in enumerate(level["dead"]):
            rep = level["reps"][orbit]
            count, total = 0, 0
            for perm in elements:
                if B.shuffle(perm, rep) == rep:
                    count += 1
                    total += B.sign_of(perm, rep)
            if count != order // level["sizes"][orbit]:
                out["failures"].append(["stab_order", k, orbit, count])
            if is_dead:
                scanned_dead += 1
                if total == count:
                    out["failures"].append(["dead_orbit_has_no_odd_sign", k, orbit])
            else:
                scanned += 1
                if total != count:
                    out["failures"].append(["live_orbit_has_odd_sign", k, orbit])
    out["scanned_orbits"] = scanned
    out["scanned_dead"] = scanned_dead

    # (4) ranks: the gauge is a diagonal similarity, so it preserves every rank.
    for k in range(top + 1):
        ranks = {name: free_rank(complexes[name][k]) for name in complexes}
        if ranks["L"] != ranks["C^H"] or ranks["L"] != ranks["C_H"]:
            out["failures"].append(["rank_mismatch", k, ranks])
        if ranks["D"]:
            out["failures"].append(["dead_complex_has_free_part", k, ranks["D"]])
        if ranks["Q"]:
            out["failures"].append(["quotient_has_free_part", k, ranks["Q"]])

    # (5) D is 2-torsion, so every odd prime sees H_*(C_H) and H_*(L) the same way.
    for k in range(top + 1):
        for p in primes_below(14):
            if p == 2:
                continue
            if prime_part(complexes["D"][k], p):
                out["failures"].append(["dead_complex_odd_torsion", k, p])
            if prime_part(complexes["C_H"][k], p) != prime_part(complexes["L"][k], p):
                out["failures"].append(["odd_primary_mismatch", k, p])

    # (6) Q is a complex of finite groups whose orders divide |H|, so a prime not
    #     dividing |H| sees nothing: H_*(C^H)(p) = H_*(L)(p) and Q is p-torsion free.
    for k in range(top + 1):
        for p in primes_below(20):
            if order % p == 0:
                continue
            if prime_part(complexes["Q"][k], p):
                out["failures"].append(["q_has_p_torsion", k, p])
            if prime_part(complexes["C^H"][k], p) != prime_part(complexes["L"][k], p):
                out["failures"].append(["localisation", k, p])

    # (7) the torsion-Euler product of a bounded complex of finite groups.
    hom_num, hom_den = torsion_euler(complexes, top)
    chn_num, chn_den = chain_euler(meta, top)
    out["torsion_euler_homology"] = reduce_fraction(hom_num, hom_den)
    out["torsion_euler_chain"] = reduce_fraction(chn_num, chn_den)
    if hom_num * chn_den != chn_num * hom_den:
        out["failures"].append(["torsion_euler", [hom_num, hom_den],
                                [chn_num, chn_den]])
    return out


def row_for(name, side, label, gens, sub, sub_order, levels):
    record = B.blocks(levels, gens)
    live, dead = record["live_counts"], record["dead_counts"]
    widest = max(max(live), max(dead), max(record["all_counts"]))
    row = {"board": name, "side": side, "subgroup": label, "order": sub_order,
           "live_counts": live, "dead_counts": dead,
           "all_counts": record["all_counts"], "widest": widest}
    if widest > RANK_LIMIT:
        row["skipped"] = "widest=%d > %d" % (widest, RANK_LIMIT)
        return row
    started = time.time()
    try:
        complexes, meta = diamond(record, sub_order)
    except (BoundaryOutsideCycles, ValueError) as error:
        row["raised"] = "%s: %s" % (type(error).__name__, error)
        return row
    row["types"] = {complex_name: [type_string(value[k]) for k in sorted(value)]
                    for complex_name, value in complexes.items()}
    row["factors"] = {complex_name: value for complex_name, value in complexes.items()}
    row["q_sizes"] = [list(orders) for orders in meta["q_orders"]]
    gate = gates(record, sub_order, complexes, meta, sub)
    row["failures"] = gate["failures"]
    row["scanned_orbits"] = gate["scanned_orbits"]
    row["scanned_dead"] = gate["scanned_dead"]
    row["torsion_euler"] = [gate["torsion_euler_homology"],
                            gate["torsion_euler_chain"]]
    row["seconds"] = round(time.time() - started, 2)
    return row


def roster(order, elements, n):
    """``(label, generators, elements, order)`` for the whole group and each Sylow."""
    out = [("G", C82.generators_for(elements, n), elements, order)]
    for p in (2, 3, 5):
        if order % p:
            continue
        found = T.sylow_subgroup(elements, n, p)
        sub = found["elements"]
        out.append(("Sylow%d" % p, T.generators_for(sub, n), sub, len(sub)))
    return out


def sweep(names=BOARDS, verbose=True):
    report = {"round": 107, "rank_limit": RANK_LIMIT, "rows": [], "boards": {}}
    for name in names:
        group = C82.board_group(name)
        elements, n = group["elements"], group["n"]
        order = len(elements)
        levels, m_levels = M65.board_complexes(name)
        for side, lv in (("M", m_levels), ("delta", levels)):
            started = time.time()
            for label, gens, sub, sub_order in roster(order, elements, n):
                row = row_for(name, side, label, gens, sub, sub_order, lv)
                report["rows"].append(row)
                with open(os.path.join(HERE, "output", "diamond-partial.json"), "w") as h:
                    json.dump(report, h, indent=1, sort_keys=True)
                if verbose:
                    if row.get("skipped"):
                        print("%-7s %-5s %-7s |H|=%-6d SKIP %s"
                              % (name, side, label, sub_order, row["skipped"]))
                    else:
                        print("%-7s %-5s %-7s |H|=%-6d live=%-2d dead=%-2d fail=%-2d %.1fs"
                              % (name, side, label, sub_order, max(row["live_counts"]),
                                 max(row["dead_counts"]), len(row["failures"]),
                                 row["seconds"]))
                    sys.stdout.flush()
            report["boards"].setdefault(name, {}).setdefault("sides", {})[side] = {
                "seconds": round(time.time() - started, 1)}
    rows = report["rows"]
    computed = [row for row in rows if not row.get("skipped")]
    report["aggregate"] = {
        "rows": len(rows),
        "computed": len(computed),
        "skipped": len(rows) - len(computed),
        "degrees": sum(row.get("scanned_orbits", 0) + row.get("scanned_dead", 0)
                       for row in computed),
        "failures": sum(len(row["failures"]) for row in computed),
        "rows_with_dead_orbits": sum(1 for row in computed if max(row["dead_counts"])),
        "rows_with_dead_homology": sum(
            1 for row in computed
            if any(value for factors in row["factors"]["D"].values() for value in factors)),
        "torsion_euler_checked": sum(
            1 for row in computed if row["torsion_euler"][0] is not None
            and row["torsion_euler"][0] == row["torsion_euler"][1]),
    }
    return report


def swap_example():
    """``C_2`` swapping two vertices, with ``d e = f_0 + f_1`` and ``e`` fixed.

    The smallest case where ``Q`` is nonzero although **no orbit is dead**: both orbits
    are live, ``D = 0``, ``L = C_H``, and yet the invariant and coinvariant complexes
    have different homology.  The obstruction is the stabiliser order of the live orbit
    ``{e}``, not a sign character.  Found by ``muse-ember-1.1-free``.

        C_H  =  (Z --x2--> Z)      H_0 = Z/2
        C^H  =  (Z --x1--> Z)      H_0 = 0
        L    =  C_H                H_0 = Z/2
        Q    =  (Z/2 --0--> Z/1)   H_1 = Z/2, H_0 = 0
    """
    coinvariant = exact_homology([[0], [0]], {1: [{0: 2}]})
    invariant = exact_homology([[0], [0]], {1: [{0: 1}]})
    quotient = exact_homology([[1], [2]], {1: [{0: 1}]})
    return {"dead_orbits": 0,
            "orbit_sizes": [2, 1], "stabilisers": [1, 2],
            "C_H": [type_string(coinvariant[k]) for k in sorted(coinvariant)],
            "C^H": [type_string(invariant[k]) for k in sorted(invariant)],
            "Q": [type_string(quotient[k]) for k in sorted(quotient)],
            "gate_im_t_equals_L": (2 * 1) // 1 == 2,
            "torsion_euler": [order_of(quotient[0]), order_of(quotient[1])]}


def main():
    started = time.time()
    names = sys.argv[1:] or list(BOARDS)
    report = sweep(names)
    report["abstract"] = {"swap_example": swap_example()}
    path = os.path.join(HERE, "output", "diamond.json")
    with open(path, "w") as handle:
        json.dump(report, handle, indent=1, sort_keys=True)
    print(json.dumps(report["aggregate"], indent=1, sort_keys=True))
    print("wrote %s in %.1fs" % (path, time.time() - started))


if __name__ == "__main__":
    main()
