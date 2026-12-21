"""Round 93: the cone sequence of round 91, with each arithmetic in its own place.

Round 91 proved ``C_H = Cone(B)`` for ``B: L -> D[-1]``, hence the short exact sequence

    0 -> D[-1] -> C_H -> L -> 0

and the snake lemma gives, degree by degree,

    0 -> coker(delta_(k+1)) -> H_k(C_H) -> ker(delta_k) -> 0.

``D`` is a complex of ``F_2``-vector spaces -- every chain module of it is elementary
abelian, because a dead orbit is one whose stabiliser contains an odd permutation.  That
single fact drives everything below, and it is why the *only* integer algebra in this
module is on the ``A`` blocks: ``A`` is live-to-live and its entries are honest integers,
while the ``B``, ``C`` and ``E`` entries are residues modulo 2 and an integer kernel of a
residue block is the kernel of nothing.  Round 92 mixed the two and its numbers are
withdrawn; see ``certify.py`` for the full account.

Four consequences follow from the sequence and are tested in ``run.py``:

    P1  rank          rank H_k(C_H) = rank H_k(L)
    P2  order         |Tor H_k(C_H)| = 2^c_(k+1) * |Tor ker(delta_k)|
    P3  odd part      the odd part of Tor H_k(C_H) is that of H_k(L)
    P4  exponent      exponent_2 H_k(C_H) <= 1 + exponent_2 H_k(L)

P2 needs ``|Tor ker(delta_k)|``, and that is not ``|Tor H_k(L)|``: the kernel of a map onto
an elementary abelian group can lose 2-torsion.  Since ``ker(delta_k)`` has index
``2^d_k`` in ``H_k(L)``, where ``d_k`` is the dimension of the image of the torsion of
``H_k(L)``, the loss is exactly ``2^d_k``:

    |Tor ker(delta_k)| = |Tor H_k(L)| / 2^d_k.

Two consequences are new here and sharper than P4.

    P5  no 4-torsion without 2-torsion in the kernel
        If ``H_k(L)`` has no 2-torsion then ``H_k(C_H)`` has no element of order 4.  It can
        still have 2-torsion: the coker summand is elementary abelian, so it contributes
        ``Z/2``s freely.

    P6  splitting
        If ``H_k(L)`` has no 2-torsion then ``H_k(C_H) = coker(delta_(k+1)) (+) ker(delta_k)``
        exactly, so the extension is trivial in that degree.

Both are proofs, not fits: ``ker(delta_k)`` is then free modulo odd torsion, and
``Ext^1(Z, F_2) = Ext^1(Z/n, F_2) = 0`` for odd ``n``, so the extension splits.  P6 turns
P4's "the exponent can rise by one" into "the exponent can rise only where ``H_k(L)``
already has 2-torsion", which is a statement about which degrees can see a ``Z/4`` at all.
"""

import certify as C

DEFAULT_CHECK_LIMIT = 60


# ------------------------------------------------------------------------ L, honestly

def live_matrix(record, degree):
    """``A_degree`` as a dense integer matrix.  Honest entries, so integer algebra is legal."""
    above = record["live_counts"][degree - 1]
    return C.dense(record["A"][degree], above)


def live_lattice(record, check_limit=DEFAULT_CHECK_LIMIT):
    """``(kernels, relations, invariants, generators)`` for ``H_*(L)`` over ``Z``.

    ``kernels[k]`` is a dense integer matrix whose columns are a ``Z``-basis of the cycles
    ``Z_k(L)``; ``relations[k]`` expresses ``im d_(k+1)`` in that basis, so
    ``H_k(L) = Z^d / im(relations[k])`` with ``d`` the number of columns.  ``generators[k]``
    lists ``(order, class)`` for the torsion summands, the class being a vector in the cycle
    basis.

    One Smith form per degree: the coordinates of the boundaries come from the inverse
    column transform of the Smith form of ``A_k``, not from a fresh solve per column.  Round
    92 solved each column separately, which is why its cell budget was so small.

    Degree zero is not a special case for the *relations*: ``H_0(L) = Z^(l_0) / im d_1``,
    and forgetting that reports the number of live orbits as the rank of ``H_0``.
    """
    live = list(record["live_counts"])
    degrees = len(live)
    kernels, relations, invariants, generators = {}, {}, {}, {}
    for degree in range(degrees):
        checked = None
        width = live[degree]
        rank_of = 0
        if degree == 0:
            kernels[degree] = C.identity(live[0])
        else:
            checked = C.smith_checked(live_matrix(record, degree), n_cols=live[degree],
                                      check_limit=check_limit)
            rank_of = checked["rank"]
            width = len(checked["V"])
            kernels[degree] = [[checked["V"][row][j] for row in range(width)]
                               for j in range(rank_of, width)]
        columns = []
        if degree + 1 < degrees:
            above = live_matrix(record, degree + 1)
            for column in C.columns_of(above):
                if checked is None:
                    columns.append(list(column))
                    continue
                rotated = [sum(checked["Vinv"][i][j] * column[j] for j in range(len(column)))
                           for i in range(width)]
                if any(rotated[i] for i in range(rank_of)):
                    raise ArithmeticError(
                        "a boundary of L is not a cycle in degree %d" % (degree + 1))
                columns.append(rotated[rank_of:])
        relations[degree] = (C.transpose(columns) if columns
                             else [[] for _ in range(len(kernels[degree]))])
        if columns:
            checked_rel = C.smith_checked(relations[degree],
                                          n_cols=len(kernels[degree]),
                                          check_limit=check_limit)
            invariants[degree] = checked_rel["diag"]
            generators[degree] = [
                (value, [checked_rel["Uinv"][row][index]
                         for row in range(len(checked_rel["U"]))])
                for index, value in enumerate(checked_rel["diag"]) if value > 1]
        else:
            invariants[degree] = [0] * len(kernels[degree])
            generators[degree] = []
    return kernels, relations, invariants, generators


# ------------------------------------------------------------------ D, over F_2 only

def dead_columns(record, degree):
    """Columns of ``E_degree`` as bitsets.  Residues, so ``F_2`` is the only arithmetic."""
    if degree <= 0:
        return []
    return C.masks(record["E"].get(degree, []), record["dead_counts"][degree - 1])


def dead_homology(record, degree):
    """``(cycle_basis, quotient_basis)`` for ``H_degree(D)`` over ``F_2``.

    ``cycles`` span ``ker E_degree``; ``quotient`` spans ``ker E_degree / im E_(degree+1)``
    and its length is ``dim H_degree(D)``.  Everything here is a bitset: round 92's
    integer kernel of this block was the defect.
    """
    size = record["dead_counts"][degree]
    # a kernel vector is a *coordinate* vector in D_degree.  Asking for its image instead --
    # which is zero by definition -- makes every dead homology group vanish; that was this
    # round's own bug, caught on the doily.
    cycles = C.kernel_masks(dead_columns(record, degree)) if degree > 0 \
        else [1 << i for i in range(size)]
    boundaries = C.masks(record["E"].get(degree + 1, []), size) \
        if degree + 1 < len(record["dead_counts"]) else []
    return cycles, C.quotient_vectors(cycles, boundaries)


def dead_dimensions(record):
    """``dim H_k(D; F_2)`` for every degree."""
    return [len(dead_homology(record, degree)[1])
            for degree in range(len(record["dead_counts"]))]


def bridge_masks(record, degree):
    """Columns of ``B_degree`` as bitsets: live source to dead target, residues.

    A record without a ``B`` entry has no bridge at all, which is all-zero columns rather
    than an error; a record whose entry has the wrong length is a real defect and raises.
    """
    height = record["dead_counts"][degree - 1]
    if degree in record["B"]:
        columns = C.masks(record["B"][degree], height)
        if len(columns) != record["live_counts"][degree]:
            raise IndexError("bridge has %d columns, live degree has %d"
                             % (len(columns), record["live_counts"][degree]))
        return columns
    return [0] * record["live_counts"][degree]


# ------------------------------------------------------------------------ the map itself

def connecting(record, degree, lattice=None, check_limit=DEFAULT_CHECK_LIMIT):
    """The connecting map, twice: on integral cycles, and on all mod-2 cycles.

    Returns ``(integral, mod2, relations_degree, quotient_dimension)``.

    ``integral`` has one column per vector of the chosen ``Z``-basis of ``Z_degree(L)``.
    That is the map ``delta_degree: H_degree(L) -> H_(degree-1)(D)`` of the long exact
    sequence of abelian groups, and it is what the torsion-order formula needs.

    ``mod2`` has one column per vector of a basis of ``ker(A_degree mod 2)``, which is
    larger.  The mod-2 connecting map is defined on *all* of ``H_degree(L; F_2)``, and
    ``H_degree(L; F_2)`` has two kinds of class: reductions of integral cycles, and the
    ``Tor`` classes coming from the 2-torsion of ``H_(degree-1)(L)``.  Those ``Tor``
    classes are not reductions of anything integral, so a matrix built only on integral
    cycles computes a strictly smaller image.  Round 92 built only that one, and the
    dimension count of the exact sequence then disagreed with a direct computation on
    eight degrees -- the ones where ``H_(degree-1)(L)`` has 2-torsion.

    Well definedness on ``H_degree(L; F_2)``: for a boundary ``b = A_(degree+1) w`` the
    relation ``B A + E B = 0`` gives ``B_degree b = -E_(degree-1) B_(degree+1) w``,
    a boundary of ``D``, so the class in ``H_(degree-1)(D)`` is zero.
    """
    kernels, relations, _invariants, _generators = lattice or live_lattice(record, check_limit)
    target_dim = record["dead_counts"][degree - 1]
    _cycles_of_target, quotient = dead_homology(record, degree - 1)
    boundaries = dead_columns(record, degree)
    bridge = bridge_masks(record, degree)

    def column_of(vector):
        image = 0
        for source, coefficient in enumerate(vector):
            if coefficient % 2:
                if source >= len(bridge):
                    raise IndexError("bridge column %d missing in degree %d" % (source, degree))
                image ^= bridge[source]
        coordinates = C.coordinates(quotient + boundaries, image)
        if coordinates is None:
            raise ArithmeticError("the bridge does not carry a cycle to a cycle")
        return C.coefficients_of(coordinates, len(quotient))

    integral = [column_of(vector) for vector in kernels[degree]]
    kernel_mod2 = C.kernel_masks(C.masks(record["A"][degree], record["live_counts"][degree - 1]))         if degree > 0 else [1 << i for i in range(record["live_counts"][degree])]
    mod2 = [column_of(C.coefficients_of(mask, record["live_counts"][degree]))
            for mask in kernel_mod2]
    return (C.transpose(integral) if integral else [[] for _ in range(len(quotient))],
            C.transpose(mod2) if mod2 else [[] for _ in range(len(quotient))],
            relations[degree], len(quotient))


# ------------------------------------------------------------------------- predictions

def two_part_exponent(values):
    """Largest ``e`` with ``2^e`` dividing some entry; ``0`` when nothing is divisible by 2."""
    best = 0
    for value in values:
        value = abs(int(value))
        exponent = 0
        while value and value % 2 == 0:
            value //= 2
            exponent += 1
        best = max(best, exponent)
    return best


def four_torsion_count(values):
    """How many summands have order divisible by 4."""
    return sum(1 for value in values if value % 4 == 0)


def order_of(values):
    product = 1
    for value in values:
        product *= value
    return product


def map_rank(matrix):
    """Rank of an ``F_2`` matrix given as a list of rows of ``0/1``."""
    return C.span_rank([sum(bit << j for j, bit in enumerate(row)) for row in matrix])


def coker_dimension(matrix, target):
    """``dim Z^target / (im matrix + 2 Z^target)``, i.e. the dimension of the cokernel.

    The image lands in an elementary abelian group, so the quotient is
    ``F_2^target / im(matrix mod 2)`` and the dimension is ``target - rank``.  Writing the
    identity in as well would span everything and report zero, which is the trap here.
    """
    rows = [sum(bit << j for j, bit in enumerate(row)) for row in matrix]
    return target - C.span_rank(rows)


def predict(record, check_limit=DEFAULT_CHECK_LIMIT):
    """Degree-by-degree predictions for ``H_*(C_H)`` from the cone sequence."""
    live = list(record["live_counts"])
    degrees = len(live)
    if len(record["dead_counts"]) < degrees:
        record = dict(record)
        record["dead_counts"] = list(record["dead_counts"]) + [0] * (degrees - len(record["dead_counts"]))
    lattice = live_lattice(record, check_limit)
    kernels, _relations, invariants, generators = lattice
    dead_dims = dead_dimensions(record)

    deltas = {}
    for degree in range(1, degrees):
        matrix, matrix_mod2, _rel, target = connecting(record, degree, lattice, check_limit)
        images = []
        for value, vector in generators[degree]:
            del value
            reduced = [entry & 1 for entry in vector]
            images.append([sum(row[i] * reduced[i] for i in range(len(reduced))) & 1
                           for row in matrix])
        hit = C.span_rank([sum(bit << j for j, bit in enumerate(row))
                           for row in images]) if images else 0
        torsion_order = order_of([value for value, _ in generators[degree]])
        coker = coker_dimension(matrix, target)
        coker_mod2 = coker_dimension(matrix_mod2, target)
        deltas[degree] = {"coker": coker,
                          "coker_mod2": coker_mod2,
                          "hit": hit,
                          "kernel_order": torsion_order // (2 ** hit),
                          "target": target,
                          "delta_rank": map_rank(matrix),
                          "delta_rank_mod2": map_rank(matrix_mod2)}

    rows = []
    for degree in range(degrees):
        live_torsion = [value for value in invariants[degree] if value > 1]
        free = len(kernels[degree]) - len([value for value in invariants[degree] if value])
        if degree in deltas:
            coker = deltas[degree]["coker"]
            kernel_order = deltas[degree]["kernel_order"]
            hit = deltas[degree]["hit"]
            delta_rank = deltas[degree]["delta_rank"]
        else:
            coker, kernel_order, hit = dead_dims[degree], order_of(live_torsion), 0
            delta_rank = 0
        extra = deltas[degree + 1]["coker"] if degree + 1 in deltas else dead_dims[degree]
        extra_mod2 = (deltas[degree + 1]["coker_mod2"] if degree + 1 in deltas
                      else dead_dims[degree])
        delta_rank_mod2 = (deltas[degree]["delta_rank_mod2"] if degree in deltas else 0)
        live_two = two_part_exponent(live_torsion)
        even_here = sum(1 for value in live_torsion if value % 2 == 0)
        even_below = (sum(1 for value in invariants[degree - 1] if value > 1 and value % 2 == 0)
                      if degree else 0)
        rows.append({
            "degree": degree,
            "rank": free,
            "coker_dimension": extra,
            "kernel_order": kernel_order,
            "torsion_order": (2 ** extra) * kernel_order,
            "live_torsion": live_torsion,
            "live_two_exponent": live_two,
            "hit": hit,
            "delta_rank": delta_rank,
            # dim H_k(L; F_2) for a free complex is rank plus the even summands here plus
            # those one degree below: the universal coefficient Tor term.  Leaving the
            # second out undercounts every degree whose predecessor has 2-torsion.
            "live_f2_dimension": free + even_here + even_below,
            # the long exact sequence in mod-2 homology needs the *mod-2* connecting map,
            # whose image is larger than the integral one wherever H_(k-1)(L) has 2-torsion
            "coker_dimension_mod2": extra_mod2,
            "delta_rank_mod2": delta_rank_mod2,
            "predicted_f2": (extra_mod2 + free + even_here + even_below - delta_rank_mod2),
            "dead_dimension": dead_dims[degree],
            "exponent_bound": live_two + (1 if extra else 0),
            "live_splits": live_two == 0,
            "four_torsion_forbidden": live_two == 0,
        })
    return rows
