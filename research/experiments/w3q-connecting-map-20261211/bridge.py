"""Round 92: the connecting map of the cone sequence, integrally.

Round 91 read ``C_H`` as ``Cone(B)`` for a degree-``(-1)`` chain map ``B: L -> D``.
That gives a short exact sequence of complexes

    0 -> D[-1] -> C_H -> L -> 0

and hence a long exact sequence in homology.  This module computes its connecting
map ``delta_k: H_k(L) -> H_(k-1)(D)`` exactly and tests what the sequence predicts.

Why ``delta`` is computable without any Smith form on ``C_H``: ``D`` is carried by the
orbits whose stabiliser contains an odd permutation, so every chain module of ``D`` is
an elementary abelian 2-group.  ``delta_k`` therefore lands in an ``F_2``-vector space
and factors through reduction mod 2.  The two consequences used here:

    delta_k(2 x) = 0        for every x in H_k(L),
    coker(delta_k)          is elementary abelian 2,

so the *only* place a 2-power higher than 2 can appear in ``H_k(C_H)`` is the lattice
``ker(delta_k)``, which sits inside ``H_k(L)``.

The sequence splits degreewise into short exact sequences

    0 -> coker(delta_(k+1)) -> H_k(C_H) -> ker(delta_k) -> 0,

which is what the predictions below rest on.  No projectivity hypothesis is used
anywhere: this is the snake lemma, not a hyperhomology spectral sequence, which is the
line round 90 had to withdraw.
"""

from fractions import Fraction

# --------------------------------------------------------------- exact linear algebra


def identity(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def smith_full(matrix, n_cols=None):
    """Integer Smith form with both transforms.

    Returns ``(diagonal, U, Uinv, V)`` with ``U * matrix * V = diagonal``, ``U`` and
    ``V`` unimodular, ``Uinv`` the inverse of ``U``.  ``diagonal`` is a list of length
    ``min(rows, cols)``; entries beyond the rank are zero.
    """
    A = [list(row) for row in matrix]
    m = len(A)
    n = len(A[0]) if m else (n_cols or 0)
    if any(len(row) != n for row in A):
        raise ValueError("ragged matrix")
    U, Uinv, V = identity(m), identity(m), identity(n)

    def swap_rows(i, j):
        if i == j:
            return
        A[i], A[j] = A[j], A[i]
        U[i], U[j] = U[j], U[i]
        for r in range(m):
            Uinv[r][i], Uinv[r][j] = Uinv[r][j], Uinv[r][i]

    def swap_cols(i, j):
        if i == j:
            return
        for r in range(m):
            A[r][i], A[r][j] = A[r][j], A[r][i]
        for r in range(n):
            V[r][i], V[r][j] = V[r][j], V[r][i]

    def add_row(r, i, q):
        """row_r += q * row_i;  the inverse column operation on Uinv is col_i -= q col_r."""
        if not q:
            return
        for c in range(n):
            A[r][c] += q * A[i][c]
        for c in range(m):
            U[r][c] += q * U[i][c]
        for rr in range(m):
            Uinv[rr][i] -= q * Uinv[rr][r]

    def add_col(c, j, q):
        """col_c += q * col_j."""
        if not q:
            return
        for r in range(m):
            A[r][c] += q * A[r][j]
        for r in range(n):
            V[r][c] += q * V[r][j]

    def neg_row(r):
        for c in range(n):
            A[r][c] = -A[r][c]
        for c in range(m):
            U[r][c] = -U[r][c]
        for rr in range(m):
            Uinv[rr][r] = -Uinv[rr][r]

    limit = 200 * (m + n) ** 2 + 10000
    t = 0
    while t < m and t < n:
        best = None
        for r in range(t, m):
            for c in range(t, n):
                if A[r][c] and (best is None or abs(A[r][c]) < abs(A[best[0]][best[1]])):
                    best = (r, c)
        if best is None:
            break
        swap_rows(t, best[0])
        swap_cols(t, best[1])
        while True:
            limit -= 1
            if limit < 0:
                raise RuntimeError("Smith form did not converge")
            pivot = A[t][t]
            if pivot == 0:
                raise RuntimeError("lost the pivot")
            moved = False
            for r in range(t + 1, m):
                if A[r][t]:
                    add_row(r, t, -(A[r][t] // pivot))
                    if A[r][t]:
                        swap_rows(t, r)
                        moved = True
                        break
            if moved:
                continue
            for c in range(t + 1, n):
                if A[t][c]:
                    add_col(c, t, -(A[t][c] // pivot))
                    if A[t][c]:
                        swap_cols(t, c)
                        moved = True
                        break
            if moved:
                continue
            offender = None
            for r in range(t + 1, m):
                for c in range(t + 1, n):
                    if A[r][c] % pivot:
                        offender = r
                        break
                if offender is not None:
                    break
            if offender is not None:
                add_row(t, offender, 1)
                continue
            break
        if A[t][t] < 0:
            neg_row(t)
        t += 1
    diagonal = [A[i][i] for i in range(min(m, n))]
    return diagonal, U, Uinv, V


def smith_invariants(matrix):
    """Nonzero invariant factors, ascending.  Thin wrapper over :func:`smith_full`."""
    return sorted(value for value in smith_full(matrix)[0] if value)


def kernel_basis(matrix, n_cols=None):
    """A ``Z``-basis of ``ker(matrix)``, as a list of columns of length ``cols``."""
    diagonal, _, _, V = smith_full(matrix, n_cols)
    n = len(V)
    rank = sum(1 for value in diagonal if value)
    return [[V[r][j] for r in range(n)] for j in range(rank, n)]


def apply(matrix, vector):
    return [sum(row[c] * vector[c] for c in range(len(vector))) for row in matrix]


def solve(matrix, target):
    """An integer ``x`` with ``matrix x = target``, or ``None`` if there is none."""
    if not matrix:
        return [] if not any(target) else None
    diagonal, U, _, V = smith_full(matrix)
    n = len(V)
    rotated = apply(U, list(target))
    y = [0] * n
    for i, value in enumerate(diagonal):
        if value == 0:
            if rotated[i]:
                return None
            continue
        if rotated[i] % value:
            return None
        y[i] = rotated[i] // value
    for i in range(len(diagonal), len(rotated)):
        if rotated[i]:
            return None
    return [sum(V[r][j] * y[j] for j in range(n)) for r in range(n)]


def columns_to_dense(columns, n_rows):
    out = [[0] * len(columns) for _ in range(n_rows)]
    for c, column in enumerate(columns):
        for row, value in column.items():
            out[row][c] = value
    return out


def transpose(matrix):
    return [list(row) for row in zip(*matrix)] if matrix else []


# ------------------------------------------------------------------ F_2 linear algebra


def row_echelon(vectors, n_cols):
    """Row-echelon basis of the span of ``vectors`` over ``F_2``, as ``(pivot, row)``."""
    basis = []
    for vector in vectors:
        row = [value & 1 for value in vector]
        for pivot, existing in basis:
            if row[pivot]:
                row = [(a ^ b) for a, b in zip(row, existing)]
        pivot = next((i for i, value in enumerate(row) if value), None)
        if pivot is None:
            continue
        basis.append((pivot, row))
        basis.sort()
    return basis


def f2_rank(vectors, n_cols):
    return len(row_echelon(vectors, n_cols))


def f2_solve(generators, target, n_cols):
    """Coefficients ``c`` over ``F_2`` with ``sum c_i generators_i = target``, or None."""
    augmented = []
    for index, vector in enumerate(generators):
        row = [value & 1 for value in vector] + [1 if i == index else 0
                                                 for i in range(len(generators))]
        augmented.append(row)
    size = n_cols
    pivots = {}
    for row in augmented:
        for c in range(size):
            if row[c]:
                if c in pivots:
                    row = [(x ^ y) for x, y in zip(row, pivots[c])]
                else:
                    pivots[c] = row
                    break
    want = [value & 1 for value in target] + [0] * len(generators)
    for c in range(size):
        if want[c] and c in pivots:
            want = [(x ^ y) for x, y in zip(want, pivots[c])]
    if any(want[:size]):
        return None
    return want[size:]


# ------------------------------------------------------------------- board data access


def live_matrix(record, degree):
    return columns_to_dense(record["A"][degree], record["live_counts"][degree - 1])


def dead_matrix(record, degree):
    return [[value & 1 for value in row]
            for row in columns_to_dense(record["E"][degree],
                                        record["dead_counts"][degree - 1])]


def bridge_matrix(record, degree):
    return [[value & 1 for value in row]
            for row in columns_to_dense(record["B"][degree],
                                        record["dead_counts"][degree - 1])]


# ------------------------------------------------------------- the homology lattice


def live_lattice(record):
    """``(cycles_k, relations_k, invariants_k)`` for ``H_k(L)`` over ``Z``.

    ``cycles_k`` is a matrix whose columns are a ``Z``-basis of ``Z_k(L)``, and
    ``relations_k`` expresses ``im d_(k+1)`` in that basis.  ``invariants_k`` is the
    Smith list, so ``H_k(L) = Z^rank (+) (+) Z/invariant``.
    """
    degrees = len(record["live_counts"])
    kernels, relations, invariants = {}, {}, {}
    for degree in range(degrees):
        if degree == 0:
            size = record["live_counts"][0]
            kernels[degree] = identity(size)
        else:
            kernels[degree] = kernel_basis(live_matrix(record, degree),
                                           record["live_counts"][degree])
    for degree in range(degrees):
        base = kernels[degree]
        n_rows = len(base)
        generators = []
        if degree + 1 < degrees:
            above = live_matrix(record, degree + 1)
            for column in transpose(above):
                coordinates = (solve(transpose(base), column) if base
                               else ([] if not any(column) else None))
                if coordinates is None:
                    raise RuntimeError(
                        "d^2 != 0 on L: a boundary of degree %d is not a cycle" % (degree + 1))
                generators.append(coordinates)
        relations[degree] = transpose(generators) if generators else [[] for _ in range(n_rows)]
        invariants[degree] = (smith_invariants(relations[degree])
                              if generators else [])
    return kernels, relations, invariants


def dead_homology_basis(record, degree):
    """``(basis, quotient_basis)`` for ``H_degree(D)`` over ``F_2``.

    ``basis`` generates ``ker E_degree``; ``quotient_basis`` is a set of cycles whose
    images span ``H_degree(D)``.
    """
    size = record["dead_counts"][degree]
    if degree == 0:
        cycle_basis = identity(size)
    else:
        cycle_basis = kernel_basis(dead_matrix(record, degree),
                                   record["dead_counts"][degree])
    # boundaries of degree `degree` are the images of E_(degree+1)
    boundaries = (transpose(dead_matrix(record, degree + 1))
                  if degree + 1 < len(record["dead_counts"]) else [])
    # quotient: extend the boundary span to the cycle span, keep the new vectors
    echelon = row_echelon(boundaries, size)
    quotient = []
    for vector in cycle_basis:
        row = list(vector)
        for pivot, existing in echelon:
            if row[pivot]:
                row = [(a ^ b) for a, b in zip(row, existing)]
        pivot = next((i for i, value in enumerate(row) if value & 1), None)
        if pivot is None:
            continue
        quotient.append(vector)
        echelon = row_echelon(boundaries + quotient, size)
    return cycle_basis, quotient


def connecting_map(record, degree):
    """``delta_degree: H_degree(L) -> H_(degree-1)(D)`` as a matrix over ``F_2``.

    Columns are the images of the chosen ``Z``-basis of ``Z_degree(L)``; rows are the
    quotient basis of ``H_(degree-1)(D)``.  Returns ``(matrix, relation_matrix,
    quotient_dim)``.
    """
    kernels, relations, _ = live_lattice(record)
    cycles = kernels[degree]
    _, quotient = dead_homology_basis(record, degree - 1)
    target_dim = record["dead_counts"][degree - 1]
    boundaries = transpose(dead_matrix(record, degree))
    bridge = bridge_matrix(record, degree)
    image_columns = [[bridge[r][c] & 1 for r in range(target_dim)]
                     for c in range(len(record["B"][degree]))]
    columns = []
    for z in range(len(cycles)):
        image = [0] * target_dim
        for r, coefficient in enumerate([row[z] for row in cycles]):
            if coefficient & 1:
                image = [(a ^ b) for a, b in zip(image, image_columns[r])]
        coordinates = f2_solve(quotient + boundaries, image, target_dim)
        if coordinates is None:
            raise RuntimeError("the bridge does not carry a cycle to a cycle")
        columns.append(coordinates[:len(quotient)])
    matrix = transpose(columns) if columns else [[0] * 0 for _ in range(len(quotient))]
    return matrix, relations[degree], len(quotient)


# ------------------------------------------------------------------------ predictions


def torsion_of(invariants):
    return sorted(value for value in invariants if value > 1)


def prime_parts(values):
    out = {}
    for value in values:
        rest = value
        divisor = 2
        while divisor * divisor <= rest:
            while rest % divisor == 0:
                out[divisor] = out.get(divisor, 0) + 1
                rest //= divisor
            divisor += 1
        if rest > 1:
            out[rest] = out.get(rest, 0) + 1
    return out


def order(values):
    product = 1
    for value in values:
        product *= value
    return product


def exponent(values):
    out = 1
    for value in values:
        if value % out:
            out = out * (value // gcd(value, out))
    return out


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def torsion_generators(relations):
    """``(order, class)`` for every torsion summand of ``coker(relations)`` over ``Z``.

    ``class`` is the representative in the cycle basis; its image in the mod-2 reduction
    is what the connecting map sees.
    """
    if not relations:
        return []
    diagonal, _, Uinv, _ = smith_full(relations)
    out = []
    for index, value in enumerate(diagonal):
        if value > 1:
            out.append((value, [Uinv[r][index] for r in range(len(Uinv))]))
    return out


def predicted_torsion(matrix, relations, target_dim, n_cycles):
    """``(coker_dimension, kernel_order, kernel_exponent)`` of the connecting map.

    ``coker`` is elementary abelian 2: ``Z^target / (im(matrix) + 2 Z^target)``.
    ``kernel`` sits in ``coker(relations)``; it contains ``2 H`` because ``delta = 0`` on
    ``2H``, so the odd part of ``Tor(kernel)`` is the odd part of ``Tor(H)`` and only the
    2-part moves, by the index ``2^rank`` over the torsion that ``delta`` actually hits.
    """
    two_times = [[2 if i == j else 0 for j in range(target_dim)] for i in range(target_dim)]
    coker_matrix = [list(row) + two_times[i] for i, row in enumerate(matrix)]
    coker = [value for value in smith_invariants(coker_matrix) if value > 1]
    generators = torsion_generators(relations)
    images = []
    for _, vector in generators:
        reduced = [value & 1 for value in vector]
        image = [sum(row[i] * reduced[i] for i in range(len(reduced))) & 1 for row in matrix]
        images.append(image)
    hit = f2_rank(images, target_dim) if images else 0
    order_total = 1
    for value, _ in generators:
        order_total *= value
    exponent_total = exponent([value for value, _ in generators])
    return coker, order_total, exponent_total, hit


def predict(record):
    """The cone sequence's prediction for ``H_*(C_H)``, degree by degree.

    The exact sequence gives, for each ``k``,

        0 -> coker(delta_(k+1)) -> H_k(C_H) -> ker(delta_k) -> 0,

    with ``coker(delta_(k+1))`` elementary abelian 2.  Hence

        rank H_k(C_H) = rank H_k(L),
        |Tor H_k(C_H)| = 2^dim coker(delta_(k+1)) * |Tor ker(delta_k)|,
        odd part of Tor H_k(C_H) = odd part of Tor H_k(L),
        exponent_2(H_k(C_H)) <= 1 + exponent_2(H_k(L)).
    """
    degrees = len(record["live_counts"])
    if len(record["dead_counts"]) < degrees:
        record = dict(record)
        record["dead_counts"] = (list(record["dead_counts"]) +
                                 [0] * (degrees - len(record["dead_counts"])))
    kernels, relations, invariants = live_lattice(record)
    deltas = {}
    for degree in range(1, degrees):
        matrix, relation_columns, target_dim = connecting_map(record, degree)
        coker, total, total_exponent, hit = predicted_torsion(
            matrix, relation_columns, target_dim, len(kernels[degree]))
        deltas[degree] = {"coker": coker,
                          "kernel_order": total // (2 ** hit) if hit else total,
                          "kernel_exponent": total_exponent}
    dead_dims = {}
    for degree in range(degrees):
        _, quotient = dead_homology_basis(record, degree)
        dead_dims[degree] = len(quotient)
    out = []
    for degree in range(degrees):
        rank = len(kernels[degree]) - len(invariants[degree])
        live_torsion = torsion_of(invariants[degree])
        live_exponent = exponent(live_torsion)
        if degree in deltas:
            item = deltas[degree]
            coker = item["coker"]
            kernel_order = item["kernel_order"]
            kernel_exponent = item["kernel_exponent"]
        else:
            coker, kernel_order, kernel_exponent = [], order(live_torsion), live_exponent
        extra_dimension = (len(deltas[degree + 1]["coker"]) if degree + 1 in deltas
                           else dead_dims[degree])
        torsion_order = (2 ** extra_dimension) * kernel_order
        out.append({
            "degree": degree,
            "rank": rank,
            "coker_dimension": extra_dimension,
            "kernel_order": kernel_order,
            "kernel_exponent": kernel_exponent,
            "torsion_order": torsion_order,
            "live_torsion": live_torsion,
            "exponent_bound": kernel_exponent + 1 if extra_dimension else kernel_exponent,
            "coker_torsion": coker,
        })
    return out
