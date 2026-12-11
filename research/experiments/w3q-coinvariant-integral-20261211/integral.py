"""Exact integral homology of the coinvariant complex ``C_H``.

Round 87 built ``C_H = C (x)_{ZH} Z`` and round 88 split it as

    C_H,k = L_k (+) D_k,      L_k = Z^(#live orbits),   D_k = (Z/2)^(#dead orbits),

showing that the dead summands form a subcomplex ``D`` and that ``L = C_H / D`` is a
free quotient complex.  Round 88 then computed ``H_*(L)`` and ``H_*(C_H (x) F_2)`` but
never ``H_*(C_H)`` itself, because ``C_H`` is not degreewise free and the universal
coefficient recurrence does not apply to it.

This module computes ``H_*(C_H)`` integrally.  The only extra tool a non-free chain
group needs is a modulus.  Model

    C_H,k = Z^(n_k) / K_k,     K_k = 0^(l_k) (+) 2 Z^(d_k),      n_k = l_k + d_k,

i.e. the free module is on *all* the orbits, live and dead, and the relations are
``2 [s] = 0`` on the dead ones only.  ``K_k`` must not be confused with
``diag(1,...,1,2,...,2)``: the latter quotients out the live summands as well and makes
every differential ill-defined.  With ``K`` chosen this way the well-definedness of
``d_k`` on ``C_H,k`` is *exactly* the vanishing of the dead -> live block, which round 88
proved, so the model is consistent with it.

A cycle is then an ``f`` in the free module with ``d_k f`` in the image of ``K_{k-1}``,
that is, with every *dead* coordinate of ``d_k f`` even.  Hence

    H_k(C_H) = A / ( K_k + im d_{k+1} ),
    A = { f : (live block of d_k) f = 0  and  (dead block of d_k) f = 0 mod 2 }.

Both conditions are needed and only the second is a congruence.  Taking ``A`` to be the
congruence alone leaves a spurious free class -- on ``Z --3--> Z`` it returns
``H_2 = Z`` instead of 0 -- so the kernel of the live block is taken first and the
congruence then applies inside it.  ``A`` has rank ``n_k - rank(live block)``.

Inside the kernel of the live block the congruence is the preimage of ``2 Z^D`` under
``B_k``, and a basis falls straight out of a Smith form ``U B_k V = S``: the condition is
``S (V^-1 f) = 0 mod 2``, so the ``i``-th basis vector is ``V e_i`` when ``S_ii`` is even
and ``2 V e_i`` when ``S_ii`` is odd.

Everything below is integer arithmetic.  Each Smith form is verified by recomputing
``U M V`` and comparing with ``S``, and each integer solve by recomputing ``GA X`` and
comparing with ``GB``, so a bookkeeping slip raises instead of returning a wrong group.
"""


# ------------------------------------------------------------------ small matrices
def zero(rows, cols):
    return [[0] * cols for _ in range(rows)]


def identity(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def shape(matrix):
    return (len(matrix), len(matrix[0]) if matrix else 0)


def matmul(left, right):
    n, m = shape(left)
    m2, p = shape(right)
    if m != m2:
        raise ValueError("matmul: %r x %r" % (m, m2))
    out = zero(n, p)
    for i in range(n):
        row = left[i]
        for k in range(m):
            value = row[k]
            if value:
                target = out[i]
                source = right[k]
                for j in range(p):
                    if source[j]:
                        target[j] += value * source[j]
    return out


def transpose(matrix):
    n, m = shape(matrix)
    return [[matrix[i][j] for i in range(n)] for j in range(m)]


def columns(matrix):
    return transpose(matrix)


# ------------------------------------------------------- Smith form with transforms
def smith(matrix):
    """Return ``(S, U, V)`` with ``U``, ``V`` unimodular and ``U M V = S`` diagonal.

    ``S`` is ``rows x cols``, ``S_ii >= 0`` and ``S_ii | S_(i+1)(i+1)``.  The pair
    ``(U, V)`` is recomputed at the end and compared with ``S``; a mismatch raises.
    """
    rows, cols = shape(matrix)
    if rows == 0 or cols == 0:
        return ([[] for _ in range(rows)], identity(rows), identity(cols))
    a = [row[:] for row in matrix]
    u = identity(rows)
    v = identity(cols)

    def swap_rows(i, j):
        a[i], a[j] = a[j], a[i]
        u[i], u[j] = u[j], u[i]

    def swap_cols(i, j):
        for row in a:
            row[i], row[j] = row[j], row[i]
        for row in v:
            row[i], row[j] = row[j], row[i]

    def add_row(src, dst, multiple):
        if multiple:
            a[dst] = [x + multiple * y for x, y in zip(a[dst], a[src])]
            u[dst] = [x + multiple * y for x, y in zip(u[dst], u[src])]

    def add_col(src, dst, multiple):
        if multiple:
            for row in a:
                row[dst] += multiple * row[src]
            for row in v:
                row[dst] += multiple * row[src]

    def neg_row(i):
        a[i] = [-x for x in a[i]]
        u[i] = [-x for x in u[i]]

    limit = min(rows, cols)
    t = 0
    while t < limit:
        found = None
        for i in range(t, rows):
            for j in range(t, cols):
                if a[i][j]:
                    found = (i, j)
                    break
            if found:
                break
        if found is None:
            break
        if found[0] != t:
            swap_rows(t, found[0])
        if found[1] != t:
            swap_cols(t, found[1])
        while True:
            if a[t][t] < 0:
                neg_row(t)
            moved = False
            for i in range(t + 1, rows):
                if a[i][t]:
                    add_row(t, i, -(a[i][t] // a[t][t]))
                    if a[i][t]:
                        swap_rows(t, i)
                        moved = True
                        break
            if moved:
                continue
            for j in range(t + 1, cols):
                if a[t][j]:
                    add_col(t, j, -(a[t][j] // a[t][t]))
                    if a[t][j]:
                        swap_cols(t, j)
                        moved = True
                        break
            if moved:
                continue
            if a[t][t] < 0:
                neg_row(t)
            pivot = a[t][t]
            offender = None
            for i in range(t + 1, rows):
                for j in range(t + 1, cols):
                    if a[i][j] % pivot:
                        offender = i
                        break
                if offender is not None:
                    break
            if offender is None:
                break
            add_row(offender, t, 1)
        t += 1
    check = matmul(matmul(u, matrix), v)
    if check != a:
        raise AssertionError("smith: transform mismatch")
    return a, u, v


def diagonal(matrix):
    rows, cols = shape(matrix)
    return [matrix[i][i] for i in range(min(rows, cols))]


def rank_from_smith(matrix):
    return sum(1 for value in diagonal(matrix) if value)


# ------------------------------------------------------------- kernels and solves
def kernel_basis(matrix):
    """Columns of an integer basis of ``ker(matrix)``, saturated."""
    rows, cols = shape(matrix)
    s, _u, v = smith(matrix)
    diag = diagonal(s)
    rank = sum(1 for value in diag if value)
    out = zero(cols, cols - rank)
    for step, j in enumerate(range(rank, cols)):
        for i in range(cols):
            out[i][step] = v[i][j]
    return out


def solve(ga, gb):
    """Return ``X`` with ``ga @ X == gb``; raise when no integer solution exists."""
    n, a = shape(ga)
    n2, b = shape(gb)
    if n != n2:
        raise ValueError("solve: %r vs %r" % (n, n2))
    s, u, v = smith(ga)
    target = matmul(u, gb)
    diag = diagonal(s)
    y = zero(a, b)
    for i in range(min(a, n)):
        pivot = diag[i]
        if pivot:
            for j in range(b):
                if target[i][j] % pivot:
                    raise AssertionError("solve: not integral at %r" % ((i, j),))
                y[i][j] = target[i][j] // pivot
        else:
            for j in range(b):
                if target[i][j]:
                    raise AssertionError("solve: outside the column lattice at %r"
                                         % ((i, j),))
    for i in range(a, n):
        for j in range(b):
            if target[i][j]:
                raise AssertionError("solve: outside the column lattice (tail) at %r"
                                     % ((i, j),))
    x = matmul(v, y)
    check = matmul(ga, x)
    if check != gb:
        raise AssertionError("solve: reconstruction mismatch")
    return x


# ------------------------------------------------------------------ F_2 linear algebra
def f2_kernel(rows, cols):
    """Basis of the kernel of a matrix over ``F_2``, as 0/1 vectors of length ``cols``."""
    mat = [[value & 1 for value in row] for row in rows if any(value & 1 for value in row)]
    pivots = []
    position = 0
    for col in range(cols):
        chosen = None
        for i in range(position, len(mat)):
            if mat[i][col]:
                chosen = i
                break
        if chosen is None:
            continue
        mat[position], mat[chosen] = mat[chosen], mat[position]
        for i in range(len(mat)):
            if i != position and mat[i][col]:
                mat[i] = [x ^ y for x, y in zip(mat[i], mat[position])]
        pivots.append(col)
        position += 1
        if position == len(mat):
            break
    taken = set(pivots)
    out = []
    for col in range(cols):
        if col in taken:
            continue
        vector = [0] * cols
        vector[col] = 1
        for i, pivot in enumerate(pivots):
            if mat[i][col]:
                vector[pivot] = 1
        out.append(vector)
    return out


def f2_rank(rows, cols):
    return cols - len(f2_kernel(rows, cols))


# -------------------------------------------------------- the coinvariant complex
def chain_matrices(record):
    """Full integer differentials of ``C_H``; rows and columns are live-then-dead.

    The dead rows of ``d_k`` are the *parity* of the honest coefficients, which is all
    the block decomposition keeps; that is enough, because a dead target coordinate is
    only defined modulo 2.
    """
    live = record["live_counts"]
    dead = record["dead_counts"]
    degrees = len(live)
    count = [live[k] + dead[k] for k in range(degrees)]
    diffs = [zero(0, count[0])] if count else []
    for k in range(1, degrees):
        matrix = zero(count[k - 1], count[k])
        for i in range(live[k]):
            for row, value in record["A"][k][i].items():
                matrix[row][i] += value
            for row, value in record["B"][k][i].items():
                matrix[live[k - 1] + row][i] += value
        for j in range(dead[k]):
            for row, value in record["E"][k][j].items():
                matrix[live[k - 1] + row][live[k] + j] += value
            for row, value in record["C"][k][j].items():
                matrix[row][live[k] + j] += value
        diffs.append(matrix)
    return count, diffs


def congruence_basis(bbar, cols):
    """Basis of ``{f in Z^cols : bbar f is even coordinatewise}``, as a square matrix.

    ``bbar`` is a block of the differential.  The condition is ``S (V^-1 f)`` even,
    where ``U bbar V = S``, so the ``i``-th basis vector is ``V e_i`` when ``S_ii`` is
    even and ``2 V e_i`` when ``S_ii`` is odd.
    """
    if not bbar:
        return identity(cols)
    s, _u, v = smith(bbar)
    diag = diagonal(s)
    rank = sum(1 for value in diag if value)
    basis = zero(cols, cols)
    for i in range(cols):
        scale = 2 if (i < rank and diag[i] % 2) else 1
        for row in range(cols):
            basis[row][i] = scale * v[row][i]
    return basis


def cycle_lattice(diffs_k, live_rows, cols):
    """Basis of ``{f : d_k f is zero on the live rows and even on the dead ones}``.

    ``d_k f`` must lie in ``K_(k-1) = 0^(live) (+) 2 Z^(dead)``, so both conditions
    matter.  Dropping the first is the mistake this function exists to prevent: it
    turns a complex like ``Z --3--> Z`` into one with a spurious free class.
    """
    live_part = [row[:] for row in diffs_k[:live_rows]]
    dead_part = [row[:] for row in diffs_k[live_rows:]]
    generators = kernel_basis(live_part) if live_part else identity(cols)
    if not dead_part:
        return generators
    inner = congruence_basis(matmul(dead_part, generators), len(generators[0]))
    return matmul(generators, inner)


def permuted_differentials(diffs, live, dead, reverse=False):
    """Conjugate the complex by a coordinate permutation that preserves both blocks.

    ``reverse`` reverses the order inside the live block and inside the dead block of
    every degree.  The homology of a chain complex cannot depend on the order of a
    basis, so comparing the answer for ``reverse=True`` against ``reverse=False``
    catches index-space mistakes -- the bug class this round already hit twice.
    """
    degrees = len(live)
    count = [live[k] + dead[k] for k in range(degrees)]
    maps = []
    for k in range(degrees):
        order = list(range(live[k]))
        if reverse:
            order.reverse()
        tail = list(range(live[k], count[k]))
        if reverse:
            tail.reverse()
        maps.append(order + tail)
    out = [zero(0, count[0])]
    for k in range(1, degrees):
        matrix = zero(count[k - 1], count[k])
        for i in range(count[k - 1]):
            for j in range(count[k]):
                matrix[i][j] = diffs[k][maps[k - 1][i]][maps[k][j]]
        out.append(matrix)
    return count, out, maps


def homology_from(count, diffs, live, dead):
    """Core computation of ``H_*(C_H)`` from full matrices in live-then-dead order."""
    degrees = len(count)
    rows = []
    for k in range(degrees):
        above = live[k - 1] if k else 0
        ga = cycle_lattice(diffs[k], above, count[k])
        generators = []
        for j in range(dead[k]):
            column = [0] * count[k]
            column[live[k] + j] = 2
            generators.append(column)
        if k + 1 < degrees:
            for column in columns(diffs[k + 1]):
                generators.append(list(column))
        gb = transpose(generators) if generators else zero(count[k], 0)
        x = solve(ga, gb)
        s, _u, _v = smith(x)
        factors = [value for value in diagonal(s) if value > 1]
        columns_of_a = len(ga[0]) if ga else 0
        free = columns_of_a - rank_from_smith(s)
        rows.append([k, free, factors])
    return rows


def homology_rows(record):
    """``[[degree, free rank, invariant factors > 1]]`` of ``H_*(C_H)`` over ``Z``."""
    live = record["live_counts"]
    dead = record["dead_counts"]
    count, diffs = chain_matrices(record)
    return homology_from(count, diffs, live, dead)


def betti_f2(record):
    """``dim H_k(C_H ; F_2)`` from the mod-2 complex, independently of the integral run."""
    count, diffs = chain_matrices(record)
    degrees = len(count)
    out = []
    for k in range(degrees):
        kernel = count[k] - f2_rank(diffs[k], count[k])
        boundary = f2_rank(diffs[k + 1], count[k + 1]) if k + 1 < degrees else 0
        out.append(kernel - boundary)
    return out


def uct_prediction(rows):
    """``dim H_k(; F_2) = rank + t_k + t_(k-1)`` from the integral answer."""
    two = [sum(1 for value in factors if value % 2 == 0) for _degree, _f, factors in rows]
    out = []
    for degree, free, _factors in rows:
        previous = two[degree - 1] if degree else 0
        out.append(free + two[degree] + previous)
    return out


def prime_parts(factors):
    """Split invariant factors into prime powers, e.g. ``[6] -> [2, 3]``.

    ``H_*(C_H)`` is reported by invariant factors, which merge coprime summands:
    ``Z/6`` and ``Z/2 (+) Z/3`` are the same group, and the engine returns the first.
    """
    out = []
    for value in factors:
        n = abs(int(value))
        divisor = 2
        while divisor * divisor <= n:
            if n % divisor == 0:
                power = 1
                while n % divisor == 0:
                    n //= divisor
                    power *= divisor
                out.append(power)
            divisor += 1 if divisor == 2 else 2
        if n > 1:
            out.append(n)
    return sorted(out)


def prime_primary(factors, prime):
    """The ``prime``-primary part as ``{exponent: count}``."""
    counts = {}
    for value in factors:
        n = abs(int(value))
        exponent = 0
        while n % prime == 0:
            n //= prime
            exponent += 1
        if exponent:
            counts[exponent] = counts.get(exponent, 0) + 1
    return counts


def differential_columns(record, degree):
    """Columns of ``d_degree`` from the block dictionaries, as row-index sets over ``F_2``.

    Sparse on purpose: the dense matrix of a Sylow-5 row of ``H(3,4)`` has forty million
    entries, and the mod-2 rank never needed them.
    """
    live = record["live_counts"]
    dead = record["dead_counts"]
    columns = []
    for i in range(live[degree]):
        # an even entry of a live block vanishes over F_2; forgetting that was a real
        # bug, caught by the doily under Sylow 5
        rows = {row for row, value in record["A"][degree][i].items() if value % 2}
        rows |= {live[degree - 1] + row for row in record["B"][degree][i]}
        columns.append(rows)
    for j in range(dead[degree]):
        rows = {row for row, value in record["C"][degree][j].items() if value % 2}
        rows |= {live[degree - 1] + row for row in record["E"][degree][j]}
        columns.append(rows)
    return columns


def f2_rank_sparse(columns):
    """Rank over ``F_2`` of a 0/1 matrix given as column row-sets, by elimination."""
    pivot_of = {}
    for column in columns:
        current = set(column)
        while current:
            pivot = max(current)
            if pivot not in pivot_of:
                pivot_of[pivot] = current
                break
            current ^= pivot_of[pivot]
    return len(pivot_of)


def betti_f2_sparse(record):
    """``dim H_k(C_H ; F_2)`` from the sparse mod-2 complex."""
    degrees = len(record["live_counts"])
    ranks = [0] * degrees
    for k in range(1, degrees):
        ranks[k] = f2_rank_sparse(differential_columns(record, k))
    out = []
    for k in range(degrees):
        total = record["live_counts"][k] + record["dead_counts"][k]
        boundary = ranks[k + 1] if k + 1 < degrees else 0
        out.append(total - ranks[k] - boundary)
    return out
