"""Round 104 probe: which complex is ``L``?

Round 88 stored two homology tables side by side on every row --
``live_homology`` and ``invariant_homology`` -- and gated only their **ranks**
(``run.py`` line 194: ``live_betas == invariant_betas``).  The torsions were never
compared, and they disagree: ``H(3,4)/M/G`` degree 4 is ``Z/9`` on one side and
``Z/6`` on the other.  Round 99 read that as a defect, then withdrew on the ground
that one table is invariants and the other coinvariants.

``L`` is neither.  ``blocks.py`` builds ``A`` from the boundary of the *representative*
of each orbit, weighted by the invariant-chain coefficients of the target -- not from
the invariant chain of the source.  This module decides the question the only way it
can be decided: by rebuilding the row and computing all three candidate differentials
side by side.

    ``A``   as ``blocks.py`` builds it (what round 89 calls ``L``),
    ``Ah``  the invariant complex ``C^H`` (basis: one invariant chain per live orbit),
    ``Aq``  the coinvariant quotient differential ``Aq[row][col] = sum face_sign``.

``H(3,4)/M/G`` is a five-cell complex -- ``live_counts [1,0,0,0,2,2,0,0,0]`` -- so
degree 4 is ``Z^2 / im A_5`` and its torsion is ``|det A_5|``.  One 2x2 determinant
settles ``Z/6`` against ``Z/9``.
"""

import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


C82 = _load("capchar104", os.path.join(EXP, "cap-complex-equivariant-20261209",
                                       "capchar.py"))
M65 = _load("morse104", os.path.join(EXP, "cap-complex-morse-20261210", "morse.py"))
for extra in ("w3q-coinvariant-blocks-20261211", "w3q-coinvariant-integral-20261211",
              "w3q-transfer-lattice-20261211", "w3q-effective-homology-20261211"):
    sys.path.insert(0, os.path.join(EXP, extra))
import blocks as B  # noqa: E402
import integral as I  # noqa: E402


def dense(columns, rows):
    matrix = [[0] * len(columns) for _ in range(rows)]
    for j, column in enumerate(columns):
        for row, value in column.items():
            matrix[row][j] += value
    return matrix


def det(matrix):
    """Integer determinant by fraction-free (Bareiss) elimination."""
    n = len(matrix)
    if n == 0:
        return 1
    m = [row[:] for row in matrix]
    sign, prev = 1, 1
    for k in range(n - 1):
        if m[k][k] == 0:
            swap = next((r for r in range(k + 1, n) if m[r][k]), None)
            if swap is None:
                return 0
            m[k], m[swap] = m[swap], m[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                m[i][j] = (m[i][j] * m[k][k] - m[i][k] * m[k][j]) // prev
        prev = m[k][k]
    return sign * m[n - 1][n - 1]


def invariant_differential(per, levels, deg):
    """``Ah``: ``d`` on the invariant chains, in the invariant-chain basis.

    ``Ah[i][j] = sum_{c in orbit j} coeff_j(c) * sum_{f in bd(c), f in orbit i}
                 face_sign(f) * coeff_i(f)``.

    The extra sum over the orbit and the weight ``coeff_j(c)`` are exactly what
    ``blocks.blocks`` leaves out; without them the source is a single cell, not an
    invariant chain.
    """
    above, below = per[deg], per[deg - 1]
    live_above = above["live"]
    live_below = below["live"]
    if not live_below:
        return []
    matrix = [[0] * len(live_above) for _ in range(len(live_below))]
    for jj, orbit in enumerate(live_above):
        coeff_j = above["coeffs"][orbit]
        for cell, weight in coeff_j.items():
            for face, face_sign in B.boundary(cell).items():
                target = below["index"][face]
                if below["dead"][target]:
                    continue
                row = live_below.index(target)
                matrix[row][jj] += weight * face_sign * below["coeffs"][target][face]
    return matrix


def coinvariant_differential(per, deg):
    """``Aq``: the plain coinvariant quotient, ``[gc] = [c]`` with no sign."""
    above, below = per[deg], per[deg - 1]
    live_above = above["live"]
    live_below = below["live"]
    if not live_below:
        return []
    matrix = [[0] * len(live_above) for _ in range(len(live_below))]
    for jj, orbit in enumerate(live_above):
        for face, face_sign in B.boundary(above["reps"][orbit]).items():
            target = below["index"][face]
            if below["dead"][target]:
                continue
            matrix[live_below.index(target)][jj] += face_sign
    return matrix


def code_differential(record, levels, deg):
    live = record["live_counts"]
    if not live[deg - 1]:
        return []
    rows = live[deg - 1]
    return [[record["A"][deg][j].get(i, 0) for j in range(live[deg])]
            for i in range(rows)]


def homology_free(matrices, live):
    """``[[degree, rank, invariant factors > 1]]`` of a free complex."""
    out = []
    for k in range(len(live)):
        cols = live[k]
        if not cols:
            out.append([k, 0, []])
            continue
        rows = live[k - 1] if k else 0
        kernel = I.identity(cols) if rows == 0 else I.kernel_basis(matrices[k])
        krank = len(kernel[0]) if kernel and kernel[0] else 0
        bounds = matrices[k + 1] if k + 1 < len(live) else []
        if not bounds or not bounds[0]:
            out.append([k, krank, []])
            continue
        solution = I.solve(kernel, bounds)
        s, _u, _v = I.smith(solution)
        out.append([k, krank - I.rank_from_smith(s),
                    [v for v in I.diagonal(s) if v > 1]])
    return out


def main():
    published = json.load(open(os.path.join(EXP, "w3q-coinvariant-blocks-20261211",
                                            "output", "blocks.json")))
    transfer = json.load(open(os.path.join(EXP, "w3q-transfer-lattice-20261211",
                                           "output", "transfer.json")))
    group = C82.board_group("H(3,4)")
    elements, n = group["elements"], group["n"]
    gens = C82.generators_for(elements, n)
    levels, m_levels = M65.board_complexes("H(3,4)")
    report = {}
    for side, lv in (("M", m_levels), ("delta", levels)):
        record = B.blocks(lv, gens)
        stored = published["boards"]["H(3,4)"]["sides"][side]["rows"][0]
        kept = transfer["boards"]["H(3,4)"]["sides"][side]["rows"]["G"]
        code, inv, coi = {}, {}, {}
        for deg in range(1, len(lv)):
            code[deg] = code_differential(record, lv, deg)
            inv[deg] = invariant_differential(record["per"], lv, deg)
            coi[deg] = coinvariant_differential(record["per"], deg)
        live = record["live_counts"]
        dets = {}
        for deg in range(1, len(lv)):
            if code[deg] and len(code[deg]) == len(code[deg][0]):
                dets[deg] = {"code": det(code[deg]), "invariant": det(inv[deg]),
                             "coinvariant": det(coi[deg])}
        report[side] = {
            "live_counts": live,
            "dead_counts": record["dead_counts"],
            "dets": dets,
            "code_vs_invariant_equal": [deg for deg in code if code[deg] == inv[deg]],
            "code_vs_coinvariant_equal": [deg for deg in code if code[deg] == coi[deg]],
            "homology_code": homology_free(code, live),
            "homology_invariant": homology_free(inv, live),
            "homology_coinvariant": homology_free(coi, live),
            "stored_live": stored["live_homology"],
            "stored_invariant": kept["homology"],
        }
    print(json.dumps(report, indent=1))
    return report


if __name__ == "__main__":
    main()
