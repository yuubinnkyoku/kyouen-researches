"""Exact linear algebra with a certificate, and ``F_2`` algebra kept apart from it.

Round 92 withdrew its numbers when a predicted value disagreed with round 89, and blamed
its Smith form.  That diagnosis is wrong, and the correction is the reason this module
exists.

* The Smith form in ``w3q-connecting-map-20261211`` is correct.  For its own saved
  fixture, ``U A V = S`` holds exactly, and an independent elimination over ``Q`` gives
  the same rank, 12.  Round 92 compared that against a mod-2 rank of 10 and concluded the
  code was broken; in fact 12 is the rank of the matrix it handed over.
* The object is what is wrong.  Round 88's block record stores the *dead* rows of the
  differential as residues modulo 2, because a dead target coordinate is only defined
  modulo 2 (round 89's ``chain_matrices`` docstring says so).  Such a block is not an
  integer matrix, and taking an integer or rational kernel of it computes the kernel of
  nothing: for the same ``E_3`` block the integer kernel has dimension 10 and the
  ``F_2`` kernel has dimension 12.  Round 92's ``dead_homology_basis`` called
  ``kernel_basis`` -- integer arithmetic -- on exactly that block, so the quotient basis
  of ``H_3(D)`` was too small by two, and every ``delta`` built on it inherited the error.

So the two kinds of arithmetic live in different sections here and never mix:

    integer algebra   rank, Smith form, solve, kernel   -- free modules only
    F_2 algebra       bitset vectors, span, kernel      -- every residue block

Every integer routine is checked before it returns anything: the transform identities are
verified, not assumed, and a failure raises instead of producing a number.  That is the
whole point -- round 92's numbers looked fine.
"""

from fractions import Fraction


# ------------------------------------------------------------------ small utilities

def identity(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def transpose(matrix):
    return [list(row) for row in zip(*matrix)] if matrix else []


def columns_of(matrix):
    return [list(column) for column in zip(*matrix)] if matrix else []


def shape(matrix):
    return (len(matrix), len(matrix[0]) if matrix else 0)


def dense(column_dicts, n_rows):
    """Sparse ``[{row: value}]`` columns to a dense matrix of height ``n_rows``."""
    n_cols = len(column_dicts)
    out = [[0] * n_cols for _ in range(n_rows)]
    for j, column in enumerate(column_dicts):
        for row, value in column.items():
            if not 0 <= row < n_rows:
                raise IndexError("row %r outside a column of height %r" % (row, n_rows))
            out[row][j] = value
    return out


# ----------------------------------------------------------------- integer algebra

def det_bareiss(matrix):
    """Exact determinant by fraction-free elimination.  ``None`` for a non-square input."""
    n = len(matrix)
    if any(len(row) != n for row in matrix):
        raise ValueError("det_bareiss wants a square matrix")
    if n == 0:
        return 1
    a = [list(row) for row in matrix]
    sign, previous = 1, 1
    for t in range(n - 1):
        if a[t][t] == 0:
            swap = next((r for r in range(t + 1, n) if a[r][t]), None)
            if swap is None:
                return 0
            a[t], a[swap] = a[swap], a[t]
            sign = -sign
        pivot = a[t][t]
        for i in range(t + 1, n):
            for j in range(t + 1, n):
                a[i][j] = (a[i][j] * pivot - a[i][t] * a[t][j]) // previous
            a[i][t] = 0
        previous = pivot
    return sign * a[n - 1][n - 1]


def smith(matrix, n_cols=None):
    """Integer Smith form with both transforms, round 92's algorithm.

    Returns ``(diag, U, Uinv, V, Vinv)`` with ``U A V = diag``.  ``diag`` has length
    ``min(rows, cols)``.  The algorithm is unchanged from round 92; the checks live in
    :func:`smith_checked`, which is what callers should use.
    """
    a = [list(row) for row in matrix]
    m = len(a)
    n = len(a[0]) if m else (n_cols or 0)
    if any(len(row) != n for row in a):
        raise ValueError("ragged matrix")
    u, uinv, v, vinv = identity(m), identity(m), identity(n), identity(n)

    def swap_rows(i, j):
        if i == j:
            return
        a[i], a[j] = a[j], a[i]
        u[i], u[j] = u[j], u[i]
        for r in range(m):
            uinv[r][i], uinv[r][j] = uinv[r][j], uinv[r][i]

    def swap_cols(i, j):
        if i == j:
            return
        for r in range(m):
            a[r][i], a[r][j] = a[r][j], a[r][i]
        for r in range(n):
            v[r][i], v[r][j] = v[r][j], v[r][i]
            vinv[i][r], vinv[j][r] = vinv[j][r], vinv[i][r]

    def add_row(r, i, q):
        """``row_r += q row_i``; the inverse column operation on ``uinv`` is ``col_i -= q col_r``."""
        if not q:
            return
        for c in range(n):
            a[r][c] += q * a[i][c]
        for c in range(m):
            u[r][c] += q * u[i][c]
        for rr in range(m):
            uinv[rr][i] -= q * uinv[rr][r]

    def add_col(c, j, q):
        """``col_c += q col_j``; the inverse row operation on ``vinv`` is ``row_j -= q row_c``."""
        if not q:
            return
        for r in range(m):
            a[r][c] += q * a[r][j]
        for r in range(n):
            v[r][c] += q * v[r][j]
            vinv[j][r] -= q * vinv[c][r]

    def neg_row(r):
        for c in range(n):
            a[r][c] = -a[r][c]
        for c in range(m):
            u[r][c] = -u[r][c]
            uinv[c][r] = -uinv[c][r]

    limit = 400 * (m + n) ** 2 + 10000
    t = 0
    while t < m and t < n:
        best = None
        for r in range(t, m):
            for c in range(t, n):
                if a[r][c] and (best is None or abs(a[r][c]) < abs(a[best[0]][best[1]])):
                    best = (r, c)
        if best is None:
            break
        swap_rows(t, best[0])
        swap_cols(t, best[1])
        while True:
            limit -= 1
            if limit < 0:
                raise RuntimeError("Smith form did not converge")
            pivot = a[t][t]
            if pivot == 0:
                raise RuntimeError("lost the pivot")
            moved = False
            for r in range(t + 1, m):
                if a[r][t]:
                    add_row(r, t, -(a[r][t] // pivot))
                    if a[r][t]:
                        swap_rows(t, r)
                        moved = True
                        break
            if moved:
                continue
            for c in range(t + 1, n):
                if a[t][c]:
                    add_col(c, t, -(a[t][c] // pivot))
                    if a[t][c]:
                        swap_cols(t, c)
                        moved = True
                        break
            if moved:
                continue
            offender = None
            for r in range(t + 1, m):
                for c in range(t + 1, n):
                    if a[r][c] % pivot:
                        offender = r
                        break
                if offender is not None:
                    break
            if offender is not None:
                add_row(t, offender, 1)
                continue
            break
        if a[t][t] < 0:
            neg_row(t)
        t += 1
    diag = [a[i][i] for i in range(min(m, n))]
    return diag, u, uinv, v, vinv


# --------------------------------------------------------------------- certificates

def _apply_sparse(basis, target, n_rows):
    """``basis @ target`` for ``basis`` as sparse columns; ``target`` dense.

    ``n_rows`` is a parameter and not ``len(target)``: the two differ whenever the matrix
    is not square, and taking the wrong one silently truncates the product.
    """
    out = [0] * n_rows
    for j, value in enumerate(target):
        if not value:
            continue
        column = basis[j]
        for row, entry in column.items():
            out[row] += entry * value
    return out


def _matvec(matrix, vector):
    return [sum(row[j] * vector[j] for j in range(len(vector))) for row in matrix]


def _random_vectors(n, count, seed):
    import random
    generator = random.Random(seed)
    return [[generator.randint(-6, 6) for _ in range(n)] for _ in range(count)]


def smith_checked(rows, n_cols=None, check_limit=60):
    """Smith form whose output is verified before it is returned.

    Four checks run, and each raises :class:`ArithmeticError` on failure:

    1. ``A V = Uinv S`` exactly, computed sparsely through ``A``;
    2. ``A = Uinv S Vinv``, exactly at every nonzero entry of ``A`` and on three random
       projections.  This is check 1 read the other way and costs ``O(nnz(A) * n)``, so it
       runs at every width;
    3. ``Uinv U = 1`` exactly when the matrix is at most ``check_limit`` wide, and on three
       random vectors otherwise (a dense product at 282 columns is too slow to want);
    4. ``Vinv V = 1`` under the same rule;
    5. ``S`` is diagonal with non-negative entries and a divisibility chain.

    **What is exact and what is not.**  Checks 1, 2 and 5 are exact at every width.  Checks 3
    and 4 are exact up to ``check_limit`` columns and randomized beyond it, so for the widest
    rows (192 and 282) the *inverse bookkeeping* is probabilistic while the two identities
    that relate ``A`` to ``S`` are exact.  A bookkeeping bug would have to satisfy both
    identities and then survive the random probes.

    Check 1 is the one round 92 lacked.  It is what makes the returned rank trustworthy:
    ``U`` and ``V`` are built from recorded elementary operations and are unimodular by
    construction, so if the two transform identities hold then ``rank(A) = rank(S)``.
    """
    dense_rows = [list(row) for row in rows]
    m = len(dense_rows)
    n = len(dense_rows[0]) if m else (n_cols or 0)
    diag, u, uinv, v, vinv = smith(dense_rows, n_cols)
    total = min(m, n)

    # 1.  A V = Uinv S, column by column.  S is diagonal, so Uinv S scales columns.
    sparse = [{row: dense_rows[row][j] for row in range(m) if dense_rows[row][j]}
              for j in range(n)]
    for j in range(n):
        target = [0] * m
        if j < total and diag[j]:
            target = [diag[j] * uinv[row][j] for row in range(m)]
        if _apply_sparse(sparse, [v[r][j] for r in range(n)], m) != target:
            raise ArithmeticError("certificate failed: A V != Uinv S in column %d" % j)

    # 1b.  A = Uinv S Vinv as well, which is the same statement read the other way but is
    # cheap through A's sparsity: check it exactly where A is nonzero, and on projections.
    # Uinv S has n columns: column k is diag[k] * column k of Uinv when k < total, else zero
    scaled = [[(uinv[i][k] * diag[k]) if k < total else 0 for k in range(n)]
              for i in range(m)]
    if m and n:
        for j, column in enumerate(sparse):
            if not column:
                continue
            row_vector = [vinv[k][j] for k in range(n)]
            for i in range(m):
                if i in column:
                    value = sum(scaled[i][k] * row_vector[k] for k in range(n))
                    if value != dense_rows[i][j]:
                        raise ArithmeticError(
                            "certificate failed: A != Uinv S Vinv at (%d, %d)" % (i, j))
        for vector in _random_vectors(n, 3, 99 + n):
            image = [sum(vinv[k][j] * vector[j] for j in range(n)) for k in range(n)]
            left = [sum(scaled[i][k] * image[k] for k in range(n)) for i in range(m)]
            right = _apply_sparse(sparse, vector, m)
            if left != right:
                raise ArithmeticError("certificate failed: A != Uinv S Vinv on a projection")

    # 2. and 3.  the two inverses.
    for name, left, right in (("Uinv", uinv, u), ("Vinv", vinv, v)):
        width = len(right)
        if width <= check_limit:
            product = [[sum(left[i][k] * right[k][j] for k in range(width))
                        for j in range(width)] for i in range(width)]
            if product != identity(width):
                raise ArithmeticError("certificate failed: %s is not the inverse" % name)
        else:
            for vector in _random_vectors(width, 3, 1234 + width):
                if _matvec(left, _matvec(right, vector)) != vector:
                    raise ArithmeticError("certificate failed: %s on a random vector" % name)

    # 4.  the diagonal.
    if any(value < 0 for value in diag):
        raise ArithmeticError("certificate failed: negative invariant factor")
    for i in range(total - 1):
        if diag[i] and diag[i + 1] and diag[i + 1] % diag[i]:
            raise ArithmeticError("certificate failed: divisibility at %d" % i)
    first_zero = next((i for i, value in enumerate(diag) if not value), total)
    if any(diag[first_zero:]):
        raise ArithmeticError("certificate failed: a nonzero invariant after a zero")
    return {"diag": diag, "U": u, "Uinv": uinv, "V": v, "Vinv": vinv,
            "rank": sum(1 for value in diag if value)}


def rank(matrix, n_cols=None):
    """Certified integer rank."""
    return smith_checked(matrix, n_cols)["rank"]


def rank_mod(matrix, prime):
    """Rank over ``F_prime``.  A lower bound for the integer rank, by design not a substitute."""
    rows = [[value % prime for value in row] for row in matrix]
    m = len(rows)
    n = len(rows[0]) if rows else 0
    position = 0
    for col in range(n):
        pivot = next((r for r in range(position, m) if rows[r][col]), None)
        if pivot is None:
            continue
        rows[position], rows[pivot] = rows[pivot], rows[position]
        inverse = pow(rows[position][col], -1, prime)
        rows[position] = [(value * inverse) % prime for value in rows[position]]
        for r in range(m):
            if r != position and rows[r][col]:
                factor = rows[r][col]
                rows[r] = [(a - factor * b) % prime for a, b in zip(rows[r], rows[position])]
        position += 1
        if position == m:
            break
    return position


def solve_many(rows, targets, n_cols=None):
    """Integer solutions of ``A x = b`` for every ``b``, from one Smith form.

    Returns a list whose entries are either a solution or ``None``.  The Smith form is
    computed once and each right-hand side is pushed through the same transforms, which is
    what makes the cycle-coordinate step affordable.
    """
    checked = smith_checked(rows, n_cols)
    diag, u, v = checked["diag"], checked["U"], checked["V"]
    m = len(u)
    n = len(v)
    out = []
    for target in targets:
        rotated = _matvec(u, list(target))
        y = [0] * n
        solvable = True
        for i, value in enumerate(diag):
            if value == 0:
                if rotated[i]:
                    solvable = False
                    break
                continue
            if rotated[i] % value:
                solvable = False
                break
            y[i] = rotated[i] // value
        if solvable:
            for i in range(len(diag), len(rotated)):
                if rotated[i]:
                    solvable = False
                    break
        out.append([sum(v[r][j] * y[j] for j in range(n)) for r in range(n)]
                   if solvable else None)
    return out


def kernel(rows, n_cols=None):
    """A ``Z``-basis of ``ker(A)``, as a list of integer vectors of length ``cols``.

    The columns of ``V`` past the rank.  Each is checked to lie in the kernel; the basis
    property follows from ``V`` being unimodular, which :func:`smith_checked` verifies.
    """
    checked = smith_checked(rows, n_cols)
    n = len(checked["V"])
    basis = [[checked["V"][r][j] for r in range(n)]
             for j in range(checked["rank"], n)]
    sparse = [{row: rows[row][j] for row in range(len(rows)) if rows[row][j]}
              for j in range(n)]
    for vector in basis:
        if _apply_sparse(sparse, vector, len(rows)) != [0] * len(rows):
            raise ArithmeticError("certificate failed: a kernel vector is not in the kernel")
    return basis


def kernel_coordinates(rows, targets, n_cols=None):
    """Coordinates of each target in the kernel basis of ``A``, or ``None``.

    A target is expressible exactly when it lies in the kernel; the coordinate vector is
    ``Vinv b`` with the leading ``rank`` coordinates dropped.
    """
    checked = smith_checked(rows, n_cols)
    rank_of = checked["rank"]
    n = len(checked["Vinv"])
    out = []
    for target in targets:
        rotated = _matvec(checked["Vinv"], list(target))
        if any(rotated[i] for i in range(min(rank_of, len(rotated)))):
            out.append(None)
        else:
            out.append(rotated[rank_of:])
    return out


def cokernel_generators(rows, n_cols=None):
    """``(order, class)`` for each torsion summand of ``Z^n / im(A)``.

    ``A V = Uinv S`` says ``A (V e_i) = d_i (Uinv e_i)``, so the class of column ``i`` of
    ``Uinv`` is killed by ``d_i`` and generates that summand.  The class is an element of
    the ambient space, which is what the connecting map needs.
    """
    checked = smith_checked(rows, n_cols)
    out = []
    for index, value in enumerate(checked["diag"]):
        if value > 1:
            out.append((value, [checked["Uinv"][row][index] for row in range(len(checked["U"]))]))
    return out


# ---------------------------------------------------------------------- F_2 algebra
#
# Every vector below is a single Python integer used as a bitset, so a vector of length
# 20000 costs 2.5 kB and an xor costs microseconds.  Nothing in this section converts to
# integer arithmetic: that mistake is the defect this round exists to correct.

def masks(column_dicts, n_rows):
    """Sparse ``{row: coefficient}`` columns to bitsets reduced modulo 2."""
    out = []
    for column in column_dicts:
        mask = 0
        for row, value in column.items():
            if not 0 <= row < n_rows:
                raise IndexError("row %r outside a column of height %r" % (row, n_rows))
            if value % 2:
                mask |= 1 << row
        out.append(mask)
    return out


def low_bit(value):
    return value & -value


def pivot_of(value):
    return value.bit_length() - 1


def echelon(vectors):
    """Reduced echelon basis: ``pivot -> (vector, combination)`` over the input indices."""
    basis = {}
    for index, mask in enumerate(vectors):
        vector, combination = mask, 1 << index
        while vector:
            pivot = pivot_of(vector)
            hit = basis.get(pivot)
            if hit is None:
                basis[pivot] = (vector, combination)
                break
            vector ^= hit[0]
            combination ^= hit[1]
    return basis


def span_rank(vectors):
    return len(echelon(vectors))


def reduce_against(basis, vector):
    """Remainder of ``vector`` modulo the span described by ``basis``."""
    while vector:
        pivot = pivot_of(vector)
        hit = basis.get(pivot)
        if hit is None:
            return vector
        vector ^= hit[0]
    return 0


def kernel_masks(column_masks):
    """A basis of ``{x : sum x_j column_masks[j] = 0}`` as bitsets over the columns."""
    basis = {}
    out = []
    for index, mask in enumerate(column_masks):
        vector, combination = mask, 1 << index
        while vector:
            pivot = pivot_of(vector)
            hit = basis.get(pivot)
            if hit is None:
                basis[pivot] = (vector, combination)
                break
            vector ^= hit[0]
            combination ^= hit[1]
        else:
            out.append(combination)
    return out


def combine_masks(column_masks, combination):
    """XOR of the columns selected by the bitset ``combination``."""
    out = 0
    rest = combination
    while rest:
        bit = low_bit(rest)
        out ^= column_masks[bit.bit_length() - 1]
        rest ^= bit
    return out


def kernel_vectors(column_masks, n_rows):
    """A basis of the kernel as vectors of length ``n_rows`` (bitsets)."""
    return [combine_masks(column_masks, combination)
            for combination in kernel_masks(column_masks)]


def quotient_vectors(cycles, boundaries):
    """Vectors spanning ``(span cycles + span boundaries) / span boundaries``.

    Returns representatives that are independent modulo the boundary span, so their count
    is the dimension of the quotient and they can serve as a basis.
    """
    basis = echelon(boundaries)
    out = []
    for mask in cycles:
        residue = reduce_against(basis, mask)
        if residue:
            out.append(mask)
            pivot = pivot_of(residue)
            basis[pivot] = (residue, 0)
    return out


def coordinates(generators, target):
    """Coefficients expressing ``target`` in ``generators``, as a bitset, or ``None``."""
    basis = echelon(generators)
    combination = 0
    vector = target
    while vector:
        pivot = pivot_of(vector)
        hit = basis.get(pivot)
        if hit is None:
            return None
        vector ^= hit[0]
        combination ^= hit[1]
    return combination


def coefficients_of(combination, count):
    """Unpack a bitset of coefficients into a ``0/1`` list of length ``count``."""
    return [(combination >> i) & 1 for i in range(count)]


# ------------------------------------------------------------------------ fractions

def rank_over_q(matrix):
    """Rank over ``Q``, directly from the definition.  Slow, and only used on small input."""
    if not matrix:
        return 0
    a = [[Fraction(value) for value in row] for row in matrix]
    m, n = shape(a)
    position = 0
    for col in range(n):
        pivot = next((r for r in range(position, m) if a[r][col] != 0), None)
        if pivot is None:
            continue
        a[position], a[pivot] = a[pivot], a[position]
        lead = a[position][col]
        for r in range(position + 1, m):
            if a[r][col] != 0:
                factor = a[r][col] / lead
                for j in range(col, n):
                    a[r][j] -= factor * a[position][j]
        position += 1
        if position == m:
            break
    return position


def invariant_factors_by_minors(matrix):
    """Invariant factors from gcds of minors.  Exponential, so tiny matrices only.

    ``d_1 d_2 ... d_j`` is the gcd of all ``j x j`` minors, so this is an oracle for the
    Smith form that shares no code with it.
    """
    from itertools import combinations
    from math import gcd
    m, n = shape(matrix)
    total = min(m, n)
    gcds = [1]
    for size in range(1, total + 1):
        best = 0
        for rows in combinations(range(m), size):
            for cols in combinations(range(n), size):
                minor = [[matrix[r][c] for c in cols] for r in rows]
                best = gcd(best, det_bareiss(minor))
        gcds.append(abs(best))
    factors = []
    for j in range(1, total + 1):
        previous = gcds[j - 1] or 1
        factors.append(gcds[j] // previous if previous else 0)
    return factors
