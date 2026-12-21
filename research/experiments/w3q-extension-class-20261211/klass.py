"""Round 98: the extension class of the snake sequence, computed.

Round 93 recorded the short exact sequence

    0 -> coker delta_(k+1) -> H_k(C_H) -> ker delta_k -> 0,

round 94 proved that its class lives in ``Ext^1`` of the *2-primary* parts, and round 97
recorded that the class itself was never computed.  This module computes it.

**Both ends are elementary 2-groups** (round 94, Theorem A): ``coker delta_(k+1)`` is a
quotient of ``H_k(D)``, and ``D`` is a complex of elementary abelian 2-groups, while the
2-part of ``ker delta_k`` is a subgroup of that of ``H_k(L)``.  When the 2-part of
``H_k(L)`` is itself elementary -- the hypothesis below -- both ends are ``F_2``-vector
spaces, and then

    Ext^1_Z(K, C) = Hom_Z(K, C) = Hom_(F_2)(K, C)

for elementary 2-groups ``K, C``.  The extension is classified by a *linear map*.

**The map.**  Let ``x`` be a 2-torsion class of ``ker delta_k``, represented by a cycle
``z`` of ``L_k``.  Since ``x`` has order 2, ``2 z = A_(k+1) x'`` for some ``x'``, and

    kappa(x)  =  [ B_(k+1) x' ]  in  coker delta_(k+1) = H_k(D) / im delta_(k+1).

*Well defined.*  ``x'`` exists because ``2z`` is a boundary.  Another choice ``x' + w``
with ``A_(k+1) w = 0`` changes ``B_(k+1) x'`` by ``B_(k+1) w``, whose class is
``delta_(k+1)[w]``, i.e. zero in the cokernel.

*Why it is the extension class.*  ``(z, y)`` is a cycle of ``C_H`` exactly when
``E_k y = B_k z``, and such a ``y`` exists because ``[B_k z] = delta_k(x) = 0``.  Then

    2 (z, y) = (2z, 0) = (A_(k+1) x', 0) = d_(k+1)(x', 0) - (0, B_(k+1) x'),

and ``(0, B_(k+1) x')`` is a cycle of ``C_H`` sitting in the dead summand, whose class in
``H_k(C_H)`` is the image of ``[B_(k+1) x']`` under ``coker delta_(k+1) -> H_k``.  So
``kappa(x)`` obstructs halving the class of ``(z, y)``.  If ``kappa = 0`` the middle is
trapped between two elementary groups; a short exact sequence of ``F_2``-vector spaces
splits, so the middle is elementary.  Conversely, a split middle gives ``kappa = 0``.

Hence, under the hypothesis,

    tor_2 H_k(C_H) is elementary   <=>   kappa_k = 0.

**What this buys.**  Round 94 decided splitting by solving for sections in the *large*
complex, and two rows went over its budget; the largest 2-part in the programme
(``H(3,4)/delta/Sylow2`` degree 4, ``2^17``) was out of reach that way.  ``kappa`` needs
only ``L`` and ``D``: one Smith form of ``A_(k+1)``, which is a few hundred wide at worst,
and mod-2 linear algebra in the dead coordinates.

**The hypothesis is not automatic**, and the module refuses to guess.  When ``H_k(L)`` has
an invariant factor ``>= 4`` the 2-part of ``ker delta_k`` is not elementary, order 4 is
present in the middle for that reason alone, and ``kappa`` -- defined on 2-torsion classes
-- does not decide the type.  Those degrees are reported as ``beyond`` with the reason.
"""

import importlib.util
import os
import sys


def load(name, path):
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


HERE = os.path.dirname(os.path.abspath(__file__))
EXPERIMENTS = os.path.dirname(HERE)
ORDER = load("orders98", os.path.join(EXPERIMENTS, "w3q-small-complex-order-20261211",
                                      "orders.py"))
CERTIFY = ORDER.CERTIFY


# ---------------------------------------------------------------- F_2 linear algebra
#
# Vectors are Python integers used as bitmasks.  Every dead complex here has at most a few
# hundred coordinates per degree, so this is exact, fast, and needs no library.

def rref(vectors):
    """Echelon basis ``{pivot: vector}`` of the span, pivots by highest set bit."""
    basis = {}
    for vector in vectors:
        while vector:
            pivot = vector.bit_length() - 1
            hit = basis.get(pivot)
            if hit is None:
                basis[pivot] = vector
                break
            vector ^= hit
    return basis


def reduce_against(basis, vector):
    """Residue of ``vector`` modulo the span recorded in ``basis``."""
    while vector:
        hit = basis.get(vector.bit_length() - 1)
        if hit is None:
            break
        vector ^= hit
    return vector


def span_rank(vectors):
    return len(rref(vectors))


def kernel_basis(columns):
    """Basis of the kernel of the map whose ``j``-th column is ``columns[j]``.

    Each vector is a bitmask over the *source*: bit ``j`` is the coefficient of the ``j``-th
    column.  Elimination records, with each pivot, the combination of columns that produced
    it; a column reducing to zero yields its combination.  There are
    ``len(columns) - rank`` of them.
    """
    basis = {}
    kernel = []
    for index, column in enumerate(columns):
        vector, combination = column, 1 << index
        while vector:
            pivot = vector.bit_length() - 1
            hit = basis.get(pivot)
            if hit is None:
                basis[pivot] = (vector, combination)
                break
            vector ^= hit[0]
            combination ^= hit[1]
        if not vector:
            kernel.append(combination)
    return kernel


def quotient_basis(cycles, boundaries):
    """``{pivot: representative}`` for ``(span cycles + span boundaries)/span boundaries``.

    The representatives form an echelon basis, so ``coordinates`` inverts the reduction and
    the count is the dimension of the quotient.  Each representative is the residue of a
    cycle modulo the boundary span.
    """
    basis = rref(boundaries)
    out = {}
    for cycle in cycles:
        residue = reduce_against(basis, cycle)
        if not residue:
            continue
        pivot = residue.bit_length() - 1
        basis[pivot] = residue
        out[pivot] = residue
    return out


def coordinates(basis, vector):
    """Coefficients of ``vector`` in an echelon ``basis``, as a bitmask, or ``None``."""
    combination = 0
    while vector:
        pivot = vector.bit_length() - 1
        hit = basis.get(pivot)
        if hit is None:
            return None
        vector ^= hit
        combination |= 1 << pivot
    return combination


# ------------------------------------------------------------------------- the class

def column_masks(matrix, width, height):
    """Column bitmasks of an integer matrix, reduced mod 2, height ``height``."""
    out = [0] * width
    if not matrix:
        return out
    for column_index in range(width):
        mask = 0
        for row_index in range(min(height, len(matrix))):
            if matrix[row_index][column_index] % 2:
                mask |= 1 << row_index
        out[column_index] = mask
    return out


def vector_mask(vector, limit=None):
    mask = 0
    for index, value in enumerate(vector):
        if limit is not None and index >= limit:
            break
        if value % 2:
            mask |= 1 << index
    return mask


def dot_mod2(row, vector):
    total = 0
    for coefficient, value in zip(vector, row):
        if coefficient % 2:
            total ^= value & 1
    return total


def two_part_factors(factors):
    out = []
    for value in factors:
        power = 1
        while value % 2 == 0:
            value //= 2
            power *= 2
        if power > 1:
            out.append(power)
    return out


def extension_class(record, k):
    """``kappa_k`` and its rank, from the blocks of degrees ``k`` and ``k+1``.

    ``status`` is ``ok``, ``trivial`` (no 2-torsion in ``ker delta_k``, so ``kappa = 0``) or
    ``beyond`` (round 94's hypothesis fails; a reason is recorded, no verdict).
    """
    live, dead = record["live_counts"], record["dead_counts"]
    degrees = len(live)
    data = ORDER.lattice_data(record, k)
    out = {"degree": k, "live": live[k], "dead": dead[k],
           "live_torsion": list(data["factors"]),
           "live_two_part": two_part_factors(data["factors"]),
           "kappa_rank": 0, "kernel_dim": 0, "coker_dim": 0, "nonzero": [],
           "status": "ok", "reason": ""}

    _a, _b, e = ORDER.blocks(record, k)
    above = dead[k - 1] if k else 0
    e_columns = column_masks(e, dead[k], above)      # E_k : D_k -> D_(k-1)
    image_e = rref(e_columns)

    delta_here = [vector_mask(vector, above) for vector in data["delta_vectors"]]
    # ``ker delta_k[2]`` is *not* spanned by the generators of order 2.  ``delta_k`` kills
    # ``2 H_k(L)`` because ``H_(k-1)(D)`` has exponent 2, so an order-4 generator that maps
    # non-trivially still contributes its double, of order 2, to the kernel.  Each 2-primary
    # cyclic summand contributes exactly one dimension, whichever way it maps; a summand of
    # order at least 4 that is *killed* contributes a Z/4, which is the case the module
    # refuses.
    candidates = []
    beyond_reason = ""
    for index, order_value in enumerate(data["diag"]):
        if order_value == 0:
            continue                                 # free summand: no 2-torsion
        value, power = order_value, 1
        while value % 2 == 0:
            value //= 2
            power *= 2
        if power == 1:
            continue                                 # odd order: no 2-torsion
        vanished = not reduce_against(image_e, delta_here[index])
        if vanished and power > 2:
            beyond_reason = ("ker delta_%d contains the whole Z/%d summand of H_%d(L), so "
                             "its 2-part is not elementary" % (k, power, k))
            break
        if not vanished and power == 2:
            continue
        # The unique order-2 element of the cyclic summand generated by ``x`` of order
        # ``order_value`` is ``(order_value / 2) x`` -- not ``(2 ** (power - 1)) x`` when the
        # order has an odd part, which is where the first version of this loop went wrong.
        element = [(order_value // 2) * coefficient
                   for coefficient in data["generators"][index]]
        candidates.append((index, element))
    out["kernel_dim"] = len(candidates)
    if beyond_reason:
        out["kernel_dim"] = 0
        out["status"] = "beyond"
        out["reason"] = beyond_reason
        return out

    if k + 1 < degrees:
        a_next, b_next, e_next = ORDER.blocks(record, k + 1)
        e_next_columns = column_masks(e_next, dead[k + 1], dead[k])
        delta_next = [vector_mask(vector, dead[k])
                      for vector in ORDER.lattice_data(record, k + 1)["delta_vectors"]]
    else:
        a_next, b_next, e_next_columns, delta_next = [], [], [], []

    # Both dimensions are recorded in every degree, including those with no 2-torsion in
    # ker delta_k: the type formula needs dim coker delta_(k+1) there too, and the answer is
    # not zero (a degree with no 2-torsion still has a dead summand).
    cycles_k = kernel_basis(e_columns)                  # vectors over D_k
    coker_mod = rref(e_next_columns + delta_next)
    coker_basis = quotient_basis(cycles_k, e_next_columns + delta_next)
    out["coker_dim"] = len(coker_basis)

    if not candidates:
        out["status"] = "trivial"
        out["reason"] = "no 2-torsion class of H_k(L) lies in ker delta_k"
        return out

    if not a_next or live[k + 1] == 0:
        out["status"] = "trivial"
        out["reason"] = "no A_(k+1); a 2-torsion lift is already a cycle"
        return out

    targets = [[2 * value for value in element] for _index, element in candidates]
    solutions = CERTIFY.solve_many(a_next, targets, n_cols=live[k + 1])
    rows = []
    for (index, _element), solution in zip(candidates, solutions):
        if solution is None:
            raise ArithmeticError("2-torsion class %d is not twice a boundary" % index)
        mask = vector_mask([dot_mod2(row, solution) for row in b_next], dead[k])
        residue = reduce_against(coker_mod, mask)
        if not residue:
            rows.append(0)
            out["nonzero"].append(False)
            continue
        combination = coordinates(coker_basis, residue)
        if combination is None:
            raise ArithmeticError("kappa value is not in the coker basis span")
        rows.append(combination)
        out["nonzero"].append(True)
    out["kappa_rank"] = span_rank(rows)
    out["kappa_rows"] = rows
    return out


def splits(record, k):
    """``True`` / ``False`` / ``None``: whether order 4 is absent in this degree."""
    data = extension_class(record, k)
    if data["status"] == "beyond":
        return None
    return data["kappa_rank"] == 0
