"""Round 106: in the orbit bases the transfer between ``C_H`` and ``C^H`` is diagonal.

Theorem (gauge).  Let a finite group ``H`` act on a chain complex that carries an
``H``-invariant ``Z``-basis permuted up to sign (the simplicial chains of an ``H``-complex
are the case at hand).  In degree ``k`` let ``O`` range over the live orbits, write ``A``
for the live-to-live block of the differential of ``C_H`` read on representatives -- the
*whole* coinvariant differential is ``[[A, 0], [B, E]]`` with ``Z/2`` summands on dead
orbits -- and ``d^H`` for the invariant differential in the invariant-chain bases.
Then

    |O| * A[W][O] == |W| * dH[W][O]        for every live ``W`` and ``O``,

equivalently the norm ``t_k = diag(|H|/|O|)`` is a chain map ``C_H -> C^H`` and
``s_k = diag(|O|)`` is a chain map back with ``s t = t s = |H|``.

This file only measures.  The proofs and the consequences are in ``README.md``.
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
PRIMES = (2, 3, 5)
LIMIT = int(os.environ.get("HOMOLOGY_LIMIT", "48"))
DET_LIMIT = int(os.environ.get("DET_LIMIT", "64"))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


C82 = _load("capchar106", os.path.join(EXP, "cap-complex-equivariant-20261209",
                                       "capchar.py"))
M65 = _load("morse106", os.path.join(EXP, "cap-complex-morse-20261210", "morse.py"))
for extra in ("w3q-coinvariant-blocks-20261211", "w3q-coinvariant-integral-20261211",
              "w3q-transfer-lattice-20261211", "w3q-effective-homology-20261211",
              "w3q-invariant-complex-20261216"):
    sys.path.insert(0, os.path.join(EXP, extra))
import blocks as B  # noqa: E402
import integral as I  # noqa: E402
import inv as V  # noqa: E402
import transfer as T  # noqa: E402


# ------------------------------------------------------------------- the two sides
def dense(columns, height):
    """``blocks.A``/``C`` are lists of sparse columns keyed by live row index."""
    out = [[0] * len(columns) for _ in range(height)]
    for j, column in enumerate(columns):
        for row, value in column.items():
            out[row][j] = value
    return out


def sparse_invariant(per, deg):
    """``d^H`` as sparse columns keyed by live row index, no dense allocation.

    ``d^H[i][j]`` is the coefficient at the reference cell of target orbit ``i`` in
    ``d(x_O_j)``.  Written from the definition, not from ``blocks.invariant_columns``.
    """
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


def stabiliser_scan(elements, rep):
    """``(number of stabiliser elements, sum of their action signs)``, whole group."""
    count, total = 0, 0
    for perm in elements:
        if B.shuffle(perm, rep) == rep:
            count += 1
            total += B.sign_of(perm, rep)
    return count, total


# --------------------------------------------------------------------- the predicate
def gauge_scan(a_cols, d_cols, sizes_above, sizes_below, live_above, live_below):
    """``(violations, checked, unequal)`` over every position at which either side is
    nonzero.

    Both sides of ``|O|*A[W][O] == |W|*dH[W][O]`` vanish wherever one does, so the union
    of the two sparse supports decides every entry of the dense matrices; positions
    outside it are ``0 == 0`` by construction and are not counted.
    """
    violations = []
    checked = unequal = 0
    for j, orbit in enumerate(live_above):
        size_above = sizes_above[orbit]
        for i in sorted(set(a_cols[j]) | set(d_cols[j])):
            a_value = a_cols[j].get(i, 0)
            d_value = d_cols[j].get(i, 0)
            if not (a_value or d_value):
                continue
            size_below = sizes_below[live_below[i]]
            checked += 1
            if size_above != size_below:
                unequal += 1
            if a_value * size_above != d_value * size_below:
                violations.append([i, j, a_value, d_value, size_below, size_above])
    return violations, checked, unequal


# ------------------------------------------------------------------------ linear alg
def bareiss(matrix):
    """Determinant of a square integer matrix; ``None`` when not square."""
    n = len(matrix)
    if not n or any(len(row) != n for row in matrix):
        return None
    work = [row[:] for row in matrix]
    sign, previous = 1, 1
    for k in range(n - 1):
        if work[k][k] == 0:
            swap = next((r for r in range(k + 1, n) if work[r][k]), None)
            if swap is None:
                return 0
            work[k], work[swap] = work[swap], work[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                work[i][j] = (work[i][j] * work[k][k]
                              - work[i][k] * work[k][j]) // previous
        previous = work[k][k]
        for i in range(k + 1, n):
            work[i][k] = 0
    return sign * work[n - 1][n - 1]


# ---------------------------------------------------------------------- the sweep
def gauge_row(name, side, label, sub_elements, sub_order, gens, lv):
    record = B.blocks(lv, gens)
    per = record["per"]
    row = {"board": name, "side": side, "subgroup": label, "order": sub_order,
           "live_counts": record["live_counts"],
           "dead_counts": record["dead_counts"],
           "all_counts": record["all_counts"],
           "degrees": 0, "pairs": 0, "entries": 0, "unequal_sizes": 0,
           "gauge_failures": [], "c_block_failures": [], "b_block_failures": [],
           "transfer_failures": [], "divisibility_failures": [],
           "det_failures": [], "skipped_degrees": [], "per_degree": {}}
    for deg in range(1, len(lv)):
        above, below = per[deg], per[deg - 1]
        if not above["live"] or not below["live"]:
            # no live orbit on one side: there is no gauge entry to check here
            row["skipped_degrees"].append(deg)
            continue
        row["degrees"] += 1
        a_cols = record["A"][deg]
        d_cols = sparse_invariant(per, deg)
        if any(record["C"][deg]):
            row["c_block_failures"].append(deg)
        if any(record["B"][deg]):
            row["b_block_failures"].append(deg)
        height = len(below["live"])
        row["pairs"] += height * len(above["live"])
        violations, checked, unequal = gauge_scan(
            a_cols, d_cols, above["sizes"], below["sizes"], above["live"],
            below["live"])
        row["entries"] += checked
        row["unequal_sizes"] += unequal
        row["per_degree"][deg] = {"pairs": height * len(above["live"]),
                                  "checked": checked, "unequal_sizes": unequal,
                                  "b_block_nonzero": bool(any(record["B"][deg]))}
        for entry in violations:
            row["gauge_failures"].append([deg] + entry)
        for j, orbit in enumerate(above["live"]):
            size_above = above["sizes"][orbit]
            # the transfer column is |H|/|O| on live orbits, zero on dead ones
            count, total = stabiliser_scan(sub_elements, above["reps"][orbit])
            if total != sub_order // size_above:
                row["transfer_failures"].append([deg, orbit, total,
                                                 sub_order // size_above])
            if count * size_above != sub_order:
                row["divisibility_failures"].append([deg, orbit, count, size_above])
        for orbit, dead in enumerate(above["dead"]):
            if not dead:
                continue
            _count, total = stabiliser_scan(sub_elements, above["reps"][orbit])
            if total:
                row["transfer_failures"].append([deg, "dead", orbit, total])
        # multiplicative form of the same identity, where both matrices are square
        det_a = det_d = None
        row["det_skipped"] = row.get("det_skipped", 0)
        if height == len(above["live"]) and height <= DET_LIMIT:
            det_a = bareiss(dense(a_cols, height))
            det_d = bareiss(dense(d_cols, height))
        elif height == len(above["live"]):
            row["det_skipped"] += 1
        if det_a is not None:
            product_a = 1
            for orbit in above["live"]:
                product_a *= above["sizes"][orbit]
            product_w = 1
            for orbit in below["live"]:
                product_w *= below["sizes"][orbit]
            if det_d * product_w != det_a * product_a:
                row["det_failures"].append([deg, det_a, det_d, product_a, product_w])
    if max(record["live_counts"] or [0]) <= LIMIT:
        inv = {deg: dense(sparse_invariant(per, deg), len(per[deg - 1]["live"]))
               for deg in range(1, len(lv))}
        counts = record["live_counts"]
        row["homology_invariant"] = V.homology(inv, counts)
        coinv = {deg: dense(record["A"][deg], len(per[deg - 1]["live"]))
                 for deg in range(1, len(lv))}
        row["homology_live_quotient"] = V.homology(coinv, counts)
    return row


def roster(order, elements, n):
    out = [("G", C82.generators_for(elements, n), elements, order)]
    for p in PRIMES:
        if order % p:
            continue
        found = T.sylow_subgroup(elements, n, p)
        sub = found["elements"]
        out.append(("Sylow%d" % p, T.generators_for(sub, n), sub, len(sub)))
    return out


def sweep(names, verbose=True):
    report = {"round": 106, "boards": {}, "rows": []}
    for name in names:
        group = C82.board_group(name)
        elements, n = group["elements"], group["n"]
        order = len(elements)
        levels, m_levels = M65.board_complexes(name)
        for side, lv in (("M", m_levels), ("delta", levels)):
            started = time.time()
            for label, gens, sub, sub_order in roster(order, elements, n):
                row = gauge_row(name, side, label, sub, sub_order, gens, lv)
                report["rows"].append(row)
                with open(os.path.join(HERE, "output", "gauge-partial.json"),
                          "w") as handle:
                    json.dump(report, handle, indent=1, sort_keys=True)
                if verbose:
                    print("%-7s %-5s %-7s |H|=%-6d live=%-2d checked=%-6d "
                          "unequal=%-5d B_nonzero=%-2d fail=%d skipped=%d"
                          % (name, side, label, sub_order, max(row["live_counts"]),
                             row["entries"], row["unequal_sizes"],
                             len(row["b_block_failures"]),
                             len(row["gauge_failures"]) + len(row["transfer_failures"])
                             + len(row["c_block_failures"])
                             + len(row["divisibility_failures"])
                             + len(row["det_failures"]),
                             len(row["skipped_degrees"])))
            report["boards"].setdefault(name, {}).setdefault("sides", {})[side] = {
                "seconds": round(time.time() - started, 1)}
    rows = report["rows"]
    report["aggregate"] = {
        "rows": len(rows),
        "degrees": sum(row["degrees"] for row in rows),
        "pairs": sum(row["pairs"] for row in rows),
        "entries": sum(row["entries"] for row in rows),
        "unequal_sizes": sum(row["unequal_sizes"] for row in rows),
        "skipped_degrees": sum(len(row["skipped_degrees"]) for row in rows),
        "gauge_failures": sum(len(row["gauge_failures"]) for row in rows),
        "transfer_failures": sum(len(row["transfer_failures"]) for row in rows),
        "c_block_failures": sum(len(row["c_block_failures"]) for row in rows),
        "b_block_failures": sum(len(row["b_block_failures"]) for row in rows),
        "divisibility_failures": sum(len(row["divisibility_failures"]) for row in rows),
        "det_failures": sum(len(row["det_failures"]) for row in rows),
        "det_skipped_rows": sum(1 for row in rows if row.get("det_skipped")),
        "homology_rows": sum(1 for row in rows if "homology_invariant" in row),
    }
    return report


# ------------------------------------------------------- the abstract examples
def trivial_action_unitary(n, k):
    """``C_n`` acting trivially on ``(Z --k--> Z)``, placed in degrees 1 and 0.

    ``H_0(C_H) = Z/k``, the transfer is ``x n`` in both degrees and the section is the
    identity, so ``t_* : Z/k -> Z/k`` is multiplication by ``n``: its image has order
    ``k / gcd(k, n)``, so ``ord(x) / ord(t_* x) == gcd(k, n)``.
    """
    from math import gcd
    image = k // gcd(k, n)
    return {"order": n, "differential": k, "homology_order_0": k,
            "transfer_image_order": image,
            "ratio": k // image,
            "ratio_equals_group_order": k // image == n,
            "exponent_divides_group_order": n % k == 0}


def free_module_unitary():
    """``C_2 = {1, t}`` on ``(Z[C_2] --(2 + t)--> Z[C_2])``: a free module, ``Z/3``.

    In the basis ``(1, t)`` the differential is ``[[2, 1], [1, 2]]``.  Coinvariants give
    ``(Z --3--> Z)``, and the fixed chains are ``Z.(1 + t)`` with ``(1+t)(2+t) = 3(1+t)``,
    so ``C_H`` and ``C^H`` are the same two-term complex and the transfer is the
    identity: ``ord(x) = ord(t_* x) = 3`` while ``|H| = 2``.
    """
    return {"order": 2, "differential": [[2, 1], [1, 2]],
            "coinvariant_matrix": [[3]], "invariant_matrix": [[3]],
            "homology_order_0": 3, "transfer_image_order": 3,
            "ratio": 1,
            "exponent_divides_group_order": 3 % 2 == 0,
            "transfer_bound_holds": (2 * 3) % 3 == 0}


def triangle_dead_orbit():
    """``C_2`` on a triangle, swapping two vertices: the fixed edge is dead.

    The edge ``{0,1}`` is fixed setwise and its orientation is reversed, so the
    stabiliser character is ``-1``: the invariant module on that orbit is zero and the
    transfer sends the class to zero.
    """
    perm = (1, 0, 2)
    levels = [[1, 2, 4], [3, 5, 6], [7]]
    record = B.blocks(levels, [perm])
    dead_edge = [orbit for orbit, dead in enumerate(record["per"][1]["dead"]) if dead]
    return {"dead_orbits_degree_1": dead_edge,
            "live_counts": record["live_counts"],
            "stabiliser_sign": B.sign_of(perm, 3),
            "stabiliser_sum": stabiliser_scan([perm, (0, 1, 2)], 3)[1]}


def main():
    started = time.time()
    names = sys.argv[1:] or list(BOARDS)
    report = sweep(names)
    report["abstract"] = {
        "trivial_action_n2k4": trivial_action_unitary(2, 4),
        "trivial_action_n2k8": trivial_action_unitary(2, 8),
        "trivial_action_n3k9": trivial_action_unitary(3, 9),
        "free_module_c2": free_module_unitary(),
        "triangle_dead_orbit": triangle_dead_orbit(),
    }
    path = os.path.join(HERE, "output", "gauge.json")
    with open(path, "w") as handle:
        json.dump(report, handle, indent=1, sort_keys=True)
    print(json.dumps(report["aggregate"], indent=1, sort_keys=True))
    print("wrote %s in %.1fs" % (path, time.time() - started))


if __name__ == "__main__":
    main()
