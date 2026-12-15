"""Round 105: the invariant complex ``C^H``, built and computed.

Round 104 compared three candidate differentials on ``H(3,4)/M/G`` and reported that
the published invariant value ``Z/6`` matched none of them.  That conclusion is wrong,
and the error sits in one line of round 104's own probe.

``probe.py:86-105`` defines the invariant entry as

    ``Ah[i][j] = sum_{c in orbit j} coeff_j(c) * sum_{f in bd(c), f in orbit i}
                 face_sign(f) * coeff_i(f)``

-- the inner sum runs over the whole **target** orbit, weighting each face by the
coefficient of the *target's* invariant chain there.  But ``d(x_O)`` is invariant, so
on a target orbit ``W`` it is a multiple of the invariant chain ``x_W``, and that
multiple is the coefficient at **one** cell of ``W`` (``blocks.py:312-315`` and
``invariant.py:227-236`` both say so).  Since every invariant-chain coefficient is
``+-1``, the weighted sum over the orbit multiplies the entry by ``|W|``:

    ``Ah_wrong = diag(|orbit i|) . Ah_right``,

a row scaling.  Verified entrywise, every degree, on ``doily``/``Sylow2`` by
``test_inv.py``, and it reproduces round 104's own artifact to the digit: its
``rows/M/det/Ah = -223948800`` is ``2880 * 12960 * det(d^H) = 2880 * 12960 * (-6)``,
and its ``rows/delta/det/Ah = -5804752896000`` is ``2880 * 12960 * 5184 * (-30)``.
Its ``snf_ah5 = [8640, 25920]`` is the Smith form of the scaled matrix, not of ``d^H``.

The invariant complex is rebuilt here from the definition:

    ``C^H_k``   basis = one invariant chain ``x_O`` per **live** orbit ``O``.
    ``d_k[i][j]`` = coefficient of ``d x_O_j`` at the reference cell of ``W_i``.

Why a dead orbit contributes nothing: the action preserves the summand ``Z.O``, so
``C_k^H = (direct sum over orbits) (Z.O)^H``, and a dead orbit is one where a
stabiliser element acts with odd sign, forcing ``x_c = -x_c`` and hence ``x = 0``.  A
sum over several orbits cannot help, because the summands are independent.  Deadness is
not a size effect: ``test_inv.py`` builds a ``C_2`` action on the triangle whose edge
``(0,1)`` is fixed setwise, one orbit long, and dead.

What agreement with the published table does and does not show.  The published table
was produced by the same reading (``invariant.py:303`` reads the reference cell), so it
is **not** independent evidence for the reading; the reading is justified by the
algebra above and by ``test_inv.py``'s brute-force fixed-lattice dimensions.  Agreement
shows that this implementation reproduces it, and the exact reproduction of round 104's
own determinants is what pins the diagnosis.

Honest limits, recorded per row: ``d^2 = 0`` is necessary, not sufficient, and it is
vacuous on ``H(3,4)`` -- no degree there has live neighbours on both sides, so every
``d_k d_{k+1}`` vanishes by shape.  ``d2_nonvacuous_degrees`` marks the rows where the
gate has content.  ``blocks.invariant_columns`` is the same expression as
``invariant_matrix`` here, so ``reference_agrees`` is an implementation check, not
corroboration.  Large Sylow rows are skipped above ``RANK_LIMIT`` and recorded as
skipped with their size.

A separate caution: reading ``d`` on the *representative cell* and summing over target
orbits is generally not a chain map.  That is not why round 104's ``det/Aq`` is
meaningless, though -- ``Aq`` is simply not the coinvariant differential, which is the
``A/B/C/E`` block model with ``Z/2`` summands on dead orbits.
"""

import importlib.util
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
PRIMES = (2, 3, 5)
LIMIT = int(os.environ.get("RANK_LIMIT", "64"))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


C82 = _load("capchar105", os.path.join(EXP, "cap-complex-equivariant-20261209",
                                       "capchar.py"))
M65 = _load("morse105", os.path.join(EXP, "cap-complex-morse-20261210", "morse.py"))
for extra in ("w3q-coinvariant-blocks-20261211", "w3q-coinvariant-integral-20261211",
              "w3q-transfer-lattice-20261211", "w3q-effective-homology-20261211"):
    sys.path.insert(0, os.path.join(EXP, extra))
import blocks as B  # noqa: E402
import integral as I  # noqa: E402
import transfer as T  # noqa: E402


# ------------------------------------------------------- the invariant differential
def invariant_matrix(per, deg):
    """``d^H`` in the live-orbit bases, entry read at the target's reference cell.

    Written out independently of ``blocks.invariant_columns`` so the two can disagree.
    """
    above, below = per[deg], per[deg - 1]
    live_below = {orbit: i for i, orbit in enumerate(below["live"])}
    matrix = [[0] * len(above["live"]) for _ in range(len(below["live"]))]
    for j, orbit in enumerate(above["live"]):
        chain = {}
        for cell, weight in above["coeffs"][orbit].items():
            for face, face_sign in B.boundary(cell).items():
                chain[face] = chain.get(face, 0) + weight * face_sign
        for target in below["live"]:
            value = chain.get(below["reps"][target], 0)
            if value:
                matrix[live_below[target]][j] = value
        for face, value in chain.items():
            if value and below["dead"][below["index"][face]]:
                raise RuntimeError("d(x_O) met a dead orbit, contradicting invariance")
    return matrix


def blocks_invariant(levels, gens, record):
    """The validated reference object, kept over ``Z``: one matrix per degree."""
    per = record["per"]
    columns = B.invariant_columns(levels, gens, record)
    out = {}
    for deg in range(1, len(levels)):
        matrix = [[0] * len(per[deg]["live"]) for _ in range(len(per[deg - 1]["live"]))]
        for j, column in enumerate(columns[deg]):
            for row, value in column.items():
                matrix[row][j] += value
        out[deg] = matrix
    return out


def plain_boundary(per, deg):
    """``d`` of the representative cell, summed over each target orbit.

    With a one-element orbit this is the plain boundary; that is the trivial-subgroup
    control.
    """
    above, below = per[deg], per[deg - 1]
    live_below = {orbit: i for i, orbit in enumerate(below["live"])}
    matrix = [[0] * len(above["live"]) for _ in range(len(below["live"]))]
    for j, orbit in enumerate(above["live"]):
        for face, face_sign in B.boundary(above["reps"][orbit]).items():
            target = below["index"][face]
            if below["dead"][target]:
                raise AssertionError("plain boundary met a dead orbit")
            matrix[live_below[target]][j] += face_sign
    return matrix


def quotient_matrix(per, deg):
    """``d`` of the representative cell, summed over each target orbit.

    This is round 104's ``Aq``: a genuine chain map only when the dead-to-live block
    vanishes, so the number of dead faces silently dropped is reported with it.
    """
    above, below = per[deg], per[deg - 1]
    live_below = {orbit: i for i, orbit in enumerate(below["live"])}
    matrix = [[0] * len(above["live"]) for _ in range(len(below["live"]))]
    dropped = 0
    for j, orbit in enumerate(above["live"]):
        for face, face_sign in B.boundary(above["reps"][orbit]).items():
            target = below["index"][face]
            if below["dead"][target]:
                dropped += 1
                continue
            matrix[live_below[target]][j] += face_sign
    return matrix, dropped


# ------------------------------------------------------------------- linear algebra
def multiply(a, b):
    if not a or not b or not a[0] or not b[0]:
        return []
    out = [[0] * len(b[0]) for _ in range(len(a))]
    for i, row in enumerate(a):
        for k, value in enumerate(row):
            if not value:
                continue
            for j, other in enumerate(b[k]):
                if other:
                    out[i][j] += value * other
    return out


def d_squared_defect(matrices, ranks):
    """Every nonzero entry of ``d_{k-1} d_k`` -- empty means the data is a complex."""
    bad = []
    for k in range(1, len(ranks) - 1):
        for row, line in enumerate(multiply(matrices.get(k, []),
                                           matrices.get(k + 1, []))):
            for col, value in enumerate(line):
                if value:
                    bad.append([k, row, col, value])
    return bad


def express(basis, image):
    """``X`` with ``basis @ X == image``; demands an integral solution.

    ``integral.solve`` raises a spurious "reconstruction mismatch" when the kernel
    basis has zero columns and ``image`` is nonempty, because a product with an empty
    middle dimension loses its row count.  The case is handled explicitly here; the
    algebra is otherwise the same Smith-form substitution.
    """
    rows = len(basis)
    width = len(basis[0]) if basis and basis[0] else 0
    count = len(image[0]) if image and image[0] else 0
    if width == 0 or count == 0:
        if any(value for row in image for value in row):
            raise AssertionError("image inside a zero lattice")
        return [[0] * count for _ in range(width)]
    s, u, v = I.smith(basis)
    target = I.matmul(u, image)
    diag = I.diagonal(s)
    y = [[0] * count for _ in range(width)]
    for i in range(width):
        pivot = diag[i]
        for j in range(count):
            value = target[i][j]
            if pivot == 0:
                if value:
                    raise AssertionError("not in the column lattice at %r" % ((i, j),))
            elif value % pivot:
                raise AssertionError("not integral at %r" % ((i, j),))
            else:
                y[i][j] = value // pivot
    for i in range(width, rows):
        for j in range(count):
            if target[i][j]:
                raise AssertionError("not in the column lattice (tail)")
    out = I.matmul(v, y)
    if I.matmul(basis, out) != image:
        raise AssertionError("reconstruction failed")
    return out


def homology(matrices, ranks):
    """``[[degree, rank, invariant factors > 1]]`` of a free complex."""
    out = []
    for k in range(len(ranks)):
        cols = ranks[k]
        if not cols:
            out.append([k, 0, []])
            continue
        rows = ranks[k - 1] if k else 0
        kernel = I.identity(cols) if rows == 0 else I.kernel_basis(matrices[k])
        krank = len(kernel[0]) if kernel and kernel[0] else 0
        bounds = matrices.get(k + 1, [])
        if not bounds or not bounds[0]:
            out.append([k, krank, []])
            continue
        solution = express(kernel, bounds)
        s, _u, _v = I.smith(solution)
        out.append([k, krank - I.rank_from_smith(s),
                    [v for v in I.diagonal(s) if v > 1]])
    return out


def prime_part(factors, prime):
    """The ``prime``-primary exponent of a list of invariant factors."""
    total = 1
    for value in factors:
        while value % prime == 0:
            value //= prime
            total *= prime
    return total


def type_of(factors):
    """``[Z/2, Z/9]``-style type from invariant factors."""
    return ["Z/%d" % value for value in factors]


# ------------------------------------------------------------------------- the board
def roster(order, elements, n):
    out = [("G", C82.generators_for(elements, n), order)]
    for p in PRIMES:
        if order % p:
            continue
        found = T.sylow_subgroup(elements, n, p)
        out.append(("Sylow%d" % p, T.generators_for(found["elements"], n),
                    found["order"]))
    return out


def sweep(names, verbose=True):
    published = json.load(open(os.path.join(EXP, "w3q-coinvariant-blocks-20261211",
                                            "output", "blocks.json")))
    report = {"round": 105, "boards": {}, "rows": []}
    for name in names:
        group = C82.board_group(name)
        elements, n = group["elements"], group["n"]
        order = len(elements)
        levels, m_levels = M65.board_complexes(name)
        entry = {"board": name, "order": order, "sides": {}}
        for side, lv in (("M", m_levels), ("delta", levels)):
            started = time.time()
            stored_rows = published["boards"][name]["sides"][side]["rows"]
            side_entry = {"f_vector": [len(level) for level in lv], "rows": []}
            for label, gens, sub_order in roster(order, elements, n):
                try:
                    record = B.blocks(lv, gens)
                except Exception as error:  # noqa: BLE001 - recorded, not swallowed
                    side_entry["rows"].append({"subgroup": label,
                                               "error": "%s: %s" % (type(error).__name__,
                                                                    error)})
                    continue
                ranks = record["live_counts"]
                # Smith forms over thousands of orbits are outside this round's
                # budget; the row is recorded as skipped, with its size, instead of
                # silently omitted.
                if max(ranks) > LIMIT:
                    side_entry["rows"].append({
                        "board": name, "side": side, "subgroup": label,
                        "order": sub_order, "live_counts": ranks,
                        "dead_counts": record["dead_counts"],
                        "skipped": "max rank %d exceeds the %d limit"
                                   % (max(ranks), LIMIT),
                    })
                    report["rows"].append(side_entry["rows"][-1])
                    if verbose:
                        print("%-8s %-5s %-7s SKIPPED max rank %d"
                              % (name, side, label, max(ranks)))
                    continue
                inv = blocks_invariant(lv, gens, record)
                mine = {deg: invariant_matrix(record["per"], deg) for deg in inv}
                agree = sorted(deg for deg in inv if inv[deg] == mine[deg])
                quot, dropped = {}, 0
                for deg in inv:
                    quot[deg], gone = quotient_matrix(record["per"], deg)
                    dropped += gone
                # Reading d on the *representative* cell is not a chain map in
                # general -- the basis is not compatible across degrees -- so this is
                # a diagnostic, never a homology.
                quotient_d2 = d_squared_defect(quot, ranks)
                stored = next(row for row in stored_rows if row["subgroup"] == label)
                row = {
                    "board": name, "side": side, "subgroup": label,
                    "order": sub_order,
                    "live_counts": ranks, "dead_counts": record["dead_counts"],
                    "reference_agrees": agree == sorted(inv),
                    "d2_defects": d_squared_defect(inv, ranks),
                    "homology_invariant": homology(inv, ranks),
                    "quotient_d2_defects": len(quotient_d2),
                    "dropped_dead_faces": dropped,
                    "stored_invariant": stored["invariant_homology"],
                    "stored_live": stored["live_homology"],
                }
                # A d^2 gate only has content at a degree whose neighbours are all
                # nonempty; on H(3,4) no such degree exists, so the gate is vacuous
                # there and the row says so rather than passing silently.
                row["d2_nonvacuous_degrees"] = [
                    k for k in range(1, len(ranks) - 1)
                    if ranks[k - 1] and ranks[k] and ranks[k + 1]]
                row["express_modes"] = [
                    "trivial" if k == 0 or not ranks[k]
                    else ("empty-kernel" if not record["per"][k]["live"] else
                          ("lattice" if ranks[k - 1] else "identity"))
                    for k in range(len(ranks))]
                row["invariant_matches_stored"] = (
                    [[deg, parts] for deg, _rank, parts in row["homology_invariant"]]
                    == [[deg, parts] for deg, _rank, parts in stored["invariant_homology"]])
                side_entry["rows"].append(row)
                report["rows"].append(row)
                with open(os.path.join(HERE, "output", "invariant-partial.json"),
                          "w") as handle:
                    json.dump(report, handle, indent=1, sort_keys=True)
                if verbose:
                    print("%-8s %-5s %-7s live=%s inv=%s stored=%s match=%s"
                          % (name, side, label, ranks,
                             [parts for _d, _r, parts in row["homology_invariant"]],
                             [parts for _d, _r, parts in stored["invariant_homology"]],
                             row["invariant_matches_stored"]))
            side_entry["seconds"] = round(time.time() - started, 1)
            entry["sides"][side] = side_entry
            if verbose:
                print("-- %s/%s done %.1fs" % (name, side, side_entry["seconds"]))
        report["boards"][name] = entry
    rows = report["rows"]
    report["aggregate"] = {
        "rows": len(rows),
        "skipped": sum(1 for row in rows if "skipped" in row),
        "errors": sum(1 for row in rows if "error" in row),
        "reference_disagreements": sum(1 for row in rows
                                       if not row.get("reference_agrees", True)),
        "d2_failures": sum(1 for row in rows if row.get("d2_defects")),
        "matches_stored": sum(1 for row in rows if row.get("invariant_matches_stored")),
        "mismatches": [{"board": row["board"], "side": row["side"],
                        "subgroup": row["subgroup"],
                        "invariant": [parts for _d, _r, parts in row["homology_invariant"]],
                        "stored": [parts for _d, _r, parts in row["stored_invariant"]]}
                       for row in rows
                       if "error" not in row and "skipped" not in row
                       and not row.get("invariant_matches_stored")],
    }
    return report


def main():
    names = sys.argv[1:] or ["GQ(2,4)", "doily", "W(3,3)", "H(3,4)"]
    started = time.time()
    report = sweep(names)
    path = os.path.join(HERE, "output", "invariant.json")
    with open(path, "w") as handle:
        json.dump(report, handle, indent=1, sort_keys=True)
    print(json.dumps(report["aggregate"], indent=1)[:6000])
    print("wrote %s in %.1fs" % (path, time.time() - started))
    return report


if __name__ == "__main__":
    main()
