"""Round 113: the gauge factor is what blocks equivariant Morse compression.

Objects are the ones rounds 106--108 built: the cap complex of a board with a subgroup
``H`` acting, its live orbits per degree with sizes ``|O|``, and the coinvariant
differential ``A[W][O]`` read on representatives.

Three functions carry the round.

``unit_scan``
    Counts positions where ``A`` is a unit, and how many of those sit on a pair of
    orbits of equal size.  By ``K2467``'s gauge identity the invariant differential is
    ``dH[W][O] = |O|/|W| * A[W][O]``, so ``|O| == |W|`` is exactly when a unit of ``A``
    is also a unit of ``dH`` -- and there the two matrices agree entrywise.

``max_matching``
    Largest set of equal-size unit pairs in one degree.  A ``G``-invariant matching of
    cells is a bijection on the orbits it uses and can only pair equal pointwise
    stabilisers (``Lemma`` in ``README.md``), so this bounds every equivariant
    compression of the row from above.

``d2_zero``
    Gate on the orbit matrix: the live block of the coinvariant differential must
    square to zero, and a test pins that the gate actually fires on a broken complex.

``naive_cancel`` / ``collapse``
    The one-pair Schur step on a complex of free ``Z``-modules: subtract the pivot
    column from the others, then delete the two cells.  This is the step the round
    validates, because the round needs to know whether the *non-equivariant* half is
    available once the equivariant half is obstructed.  It is not assumed: the tests
    check random complexes, known synthetic answers and real rows.
"""

import importlib.util
import os
import sys
from functools import lru_cache

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
BOARDS = ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)")
SIDES = ("M", "delta")
PRIMES = (2, 3, 5)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


C82 = _load("capchar113", os.path.join(EXP, "cap-complex-equivariant-20261209",
                                      "capchar.py"))
M65 = _load("morse113", os.path.join(EXP, "cap-complex-morse-20261210", "morse.py"))
for _extra in ("w3q-coinvariant-blocks-20261211", "w3q-coinvariant-integral-20261211",
               "w3q-transfer-lattice-20261211", "w3q-effective-homology-20261211",
               "w3q-invariant-complex-20261216"):
    sys.path.insert(0, os.path.join(EXP, _extra))
import blocks as B      # noqa: E402
import integral as I    # noqa: E402
import inv as V         # noqa: E402
import transfer as T    # noqa: E402


# ------------------------------------------------------------------- rows
@lru_cache(maxsize=None)
def _complexes(name):
    return M65.board_complexes(name)


def levels_for(name, side):
    levels, m_levels = _complexes(name)
    return m_levels if side == "M" else levels


def roster(order, elements, n):
    out = [("G", C82.generators_for(elements, n), elements, order)]
    for p in PRIMES:
        if order % p:
            continue
        found = T.sylow_subgroup(elements, n, p)
        sub = found["elements"]
        out.append(("Sylow%d" % p, T.generators_for(sub, n), sub, len(sub)))
    return out


def build(name, side, label):
    """``(record, levels, |H|)`` for one row, or ``None`` when the label is absent."""
    group = C82.board_group(name)
    elements, n = group["elements"], group["n"]
    for got, gens, _sub, sub_order in roster(len(elements), elements, n):
        if got == label:
            lv = levels_for(name, side)
            return B.blocks(lv, gens), lv, sub_order
    return None


# ------------------------------------------------------------------- the predicate
def unit_scan(record, deg):
    """Units of ``A[deg]``, split by whether the two orbit sizes agree."""
    per = record["per"]
    above, below = per[deg], per[deg - 1]
    size_above, size_below = above["sizes"], below["sizes"]
    live_above, live_below = above["live"], below["live"]
    units = equal_units = nonzero = equal_nonzero = 0
    edges = []
    for j, column in enumerate(record["A"][deg]):
        size_o = size_above[live_above[j]]
        for i, value in column.items():
            if not value:
                continue
            nonzero += 1
            equal = size_below[live_below[i]] == size_o
            if equal:
                equal_nonzero += 1
            if value in (1, -1):
                units += 1
                if equal:
                    equal_units += 1
                    edges.append((i, j))
    return {"shape": [len(live_below), len(live_above)],
            "units": units, "equal_units": equal_units,
            "nonzero": nonzero, "equal_nonzero": equal_nonzero,
            "edges": edges}


def size_strata(record, deg):
    """``{orbit size: number of orbits}`` on one side of one degree."""
    per = record["per"][deg]
    out = {}
    for orbit in per["live"]:
        size = per["sizes"][orbit]
        out[size] = out.get(size, 0) + 1
    return {size: out[size] for size in sorted(out)}


def max_matching(edges, left_n, right_n):
    """Kuhn's augmenting-path matching, iterative so deep paths cannot recurse.

    The recursive form overflows at a few thousand frames on the Sylow5 rows, which is
    why this is written with an explicit stack and parent pointers.
    """
    adj = [[] for _ in range(left_n)]
    for i, j in edges:
        adj[i].append(j)
    match_left = [-1] * left_n
    match_right = [-1] * right_n
    size = 0
    for root in range(left_n):
        if not adj[root] or match_left[root] >= 0:
            continue
        parent = {}
        seen = [False] * right_n
        stack = [root]
        found = -1
        while stack and found < 0:
            i = stack.pop()
            for j in adj[i]:
                if seen[j]:
                    continue
                seen[j] = True
                parent[j] = i
                if match_right[j] < 0:
                    found = j
                    break
                stack.append(match_right[j])
        if found < 0:
            continue
        j = found
        while True:
            i = parent[j]
            previous = match_left[i]
            match_right[j] = i
            match_left[i] = j
            if i == root:
                break
            j = previous
        size += 1
    return size


# ------------------------------------------------------------------- sanity
def sparse_from_record(record):
    """``mats[k]``: columns of the live block of ``C_k -> C_{k-1}``."""
    mats = {}
    for deg in range(1, len(record["per"])):
        mats[deg] = {j: dict(column) for j, column in enumerate(record["A"][deg])
                     if column}
    return mats


def counts_from_record(record):
    return [len(record["per"][k]["live"]) for k in range(len(record["per"]))]


def equal_block_mismatch(record, deg, inv_columns):
    """Positions where ``|O| == |W|`` and ``dH`` disagrees with ``A``.

    Both directions are counted, so a dropped entry and a wrong entry are the same
    failure.  The gauge identity says this must be zero on every degree.
    """
    above, below = record["per"][deg], record["per"][deg - 1]
    size_above, size_below = above["sizes"], below["sizes"]
    live_above, live_below = above["live"], below["live"]
    mismatch = 0
    for j, column in enumerate(inv_columns):
        size_o = size_above[live_above[j]]
        a_column = record["A"][deg][j]
        for i, value in column.items():
            if size_below[live_below[i]] == size_o and a_column.get(i, 0) != value:
                mismatch += 1
        for i in a_column:
            if i not in column and size_below[live_below[i]] == size_o:
                mismatch += 1
    return mismatch


def d2_zero(mats, counts):
    """First degree at which ``d^2 != 0``, or ``None``."""
    for deg in sorted(mats):
        upper = mats[deg]
        if not upper:
            continue
        lower = mats.get(deg - 1, {})
        for column in upper.values():
            acc = {}
            for row, value in column.items():
                for sub_row, sub_value in lower.get(row, {}).items():
                    acc[sub_row] = acc.get(sub_row, 0) + value * sub_value
            if any(acc.values()):
                return deg
    return None


def naive_cancel(mats, deg, tau, sig):
    """Cancel the unit ``mats[deg][tau][sig]``: clear the pivot row, delete both cells.

    The pivot column is ``d tau = eps*sig + rest``.  Subtracting ``value*eps*pivot`` from
    the other columns of the same matrix both clears ``sig`` and installs ``rest`` in its
    place, which is what keeps ``d^2 = 0`` after ``tau``'s row is dropped.  The fourth
    cleanup -- dropping ``tau`` as a *row* of the matrix above -- is done by ``collapse``.
    """
    mats = {d: {j: dict(c) for j, c in cols.items()} for d, cols in mats.items()}
    pivot = dict(mats[deg][tau])
    eps = pivot[sig]
    for other, column in mats[deg].items():
        if other == tau:
            continue
        value = column.get(sig, 0)
        if not value:
            continue
        for row, entry in pivot.items():
            new = column.get(row, 0) - value * eps * entry
            if new:
                column[row] = new
            else:
                column.pop(row, None)
    del mats[deg][tau]
    for column in mats[deg].values():
        column.pop(sig, None)
    for column in mats.get(deg + 1, {}).values():
        column.pop(tau, None)
    mats.get(deg - 1, {}).pop(sig, None)
    return mats


def collapse(mats, counts, rounds=None):
    """Apply ``naive_cancel`` until no unit entry is left; returns ``(mats, alive, steps)``.

    ``alive[deg]`` is the set of surviving labels, so the caller can compact.  Whether the
    result has the right homology is not assumed: ``test_morse.py`` checks every synthetic
    complex with a known answer and every real row against round 106's stored table.
    """
    mats = {d: {j: dict(c) for j, c in cols.items()} for d, cols in mats.items()}
    alive = {deg: set(range(counts[deg])) for deg in range(len(counts))}
    steps = []
    limit = 10 ** 9 if rounds is None else rounds
    for _ in range(limit):
        best = None
        for deg in sorted(mats):
            for tau, column in mats[deg].items():
                for sig, value in column.items():
                    if value in (1, -1):
                        score = len(column)
                        if best is None or score < best[0]:
                            best = (score, deg, tau, sig)
        if best is None:
            break
        _score, deg, tau, sig = best
        mats = naive_cancel(mats, deg, tau, sig)
        alive[deg - 1].discard(sig)
        alive[deg].discard(tau)
        steps.append([deg, sig, tau])
    return mats, alive, steps


def compact(mats, alive):
    """Reindex surviving cells to ``0..n-1`` per degree; rows-major dense plus ``ranks``."""
    order = {deg: sorted(alive[deg]) for deg in alive}
    where = {deg: {label: i for i, label in enumerate(order[deg])} for deg in order}
    dense = {}
    for deg in sorted(order):
        if deg == 0:
            continue
        columns = mats.get(deg, {})
        height = len(order.get(deg - 1, []))
        width = len(order.get(deg, []))
        matrix = [[0] * width for _ in range(height)]
        for tau, column in columns.items():
            if tau not in where.get(deg, {}):
                continue
            j = where[deg][tau]
            for sig, value in column.items():
                if sig in where.get(deg - 1, {}):
                    matrix[where[deg - 1][sig]][j] = value
        dense[deg] = matrix
    return dense, [len(order[deg]) for deg in sorted(order)]


def reduced_homology(mats, alive):
    dense, ranks = compact(mats, alive)
    return V.homology(dense, ranks), ranks


def discriminant_homology(record):
    """``L``'s homology from ``A`` alone, ``[[degree, rank, factors>1]]``."""
    counts = counts_from_record(record)
    mats = {deg: dense_columns(record["A"][deg], counts[deg - 1])
            for deg in range(1, len(counts))}
    return V.homology(mats, counts)


def dense_columns(columns, height):
    out = [[0] * len(columns) for _ in range(height)]
    for j, column in enumerate(columns):
        for row, value in column.items():
            out[row][j] = value
    return out
