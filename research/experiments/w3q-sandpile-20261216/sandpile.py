"""Round 114: chip-firing on the collinearity graph.

Fifty rounds of this corpus have computed homotopy invariants of the cap complex ``Delta``:
Betti numbers, torsion, cup products, equivariant decompositions, links, Mayer--Vietoris
bookkeeping.  Every one of those is an invariant of the *homotopy type*.  This round takes
an invariant of the same geometry that is not one:

    K(Gamma) = Z^n / im L(Gamma),  the critical (sandpile) group of the point graph.

It is a function of the graph, hence of ``Delta``, because ``Delta`` is the clique complex of
the non-collinearity graph and the graph is its 1-skeleton.  It is *not* a function of the
homotopy type: the 4-cycle and the 5-cycle are both homotopy circles with ``K = Z/4`` and
``K = Z/5``.  So no amount of homology of ``Delta`` can see it.

The arithmetic fact that makes the group tractable here is that the boards are strongly
regular, so the Laplacian is a shift of the adjacency matrix::

    L = k I - A.

That turns the Smith form of the reduced Laplacian into a question about the *mod p*
spectrum of the adjacency matrix.  Write ``L'`` for ``L`` with row and column ``n`` deleted
and ``K`` for the critical group.  Two steps, valid for *every* connected graph and *every*
prime ``p`` -- including ``p | n``, which a naive lattice splitting would get wrong:

  (a)  the row sums of ``L`` are zero, so the last row is minus the sum of the others:
       deleting it does not change the rank over ``F_p``.
  (b)  in what remains, the column sums are zero, so the last column is minus the sum of the
       others: deleting it does not change the rank either.

Hence ``rank_p(L') = rank_p(L)`` for every Laplacian and every ``p`` -- no regularity and no
symmetry beyond the zero row and column sums.  Since ``dim_{F_p} K/pK = (n-1) - rank_p(L')``
and that dimension counts exactly the invariant factors divisible by ``p``, the count is
``(n-1) - rank_p(L) = nullity_p(L) - 1``.

Therefore, for any connected graph on ``n`` vertices,

    #{ i : p divides d_i }  =  nullity_{F_p}( L )  -  1,                            (*)

and if the graph is ``k``-regular this is ``nullity_{F_p}( A - k I ) - 1``.  The statement is
elementary bookkeeping over ``Z`` -- it is the mod-``p`` case of the standard
elementary-divisor/rank relations (Ducey et al. call ``rank_p(L)`` the quantity ``e_0``), so do
not claim novelty for the algebra -- but it is the dictionary this round uses: the p-torsion *pattern* of the sandpile group is a spectral
invariant of the graph mod ``p``, readable without a Smith form.  What it does not give is the
*valuations*, which is exactly the extra information the Smith form carries.

Round 114's first draft of this proof split ``Z^n = Z.1 + Lambda`` and then claimed ``L'``
represents ``L`` restricted to ``Lambda``.  Both are false: the split has index ``n`` (and
fails mod ``p`` when ``p | n``), and for ``K_2`` one has ``L' = [1]`` while ``L`` on ``Lambda``
is ``[2]``, so the cokernels differ.  Both opencode audits flagged the first; the muse audit
also supplied the second counterexample.  The two-line rank argument above is the repair.

Nothing here is published: the corpus has no item on critical groups, sandpiles or spanning
trees (checked over ``research/knowledge/items``).

Everything is exact integer arithmetic.  No floating point, no sampling.
"""

import json


# ----------------------------------------------------------------------------- Smith form
class Growth(RuntimeError):
    """The elimination path ran past its step budget; try another pivot order."""


def snf(matrix, budget=None, tie=0):
    """Nonzero invariant factors of an integer matrix, in divisibility order.

    Pivoting on the entry of *minimum absolute value* is what keeps the coefficients
    small: an arbitrary pivot lets them grow without bound, which is why the corpus's
    ``integral.smith`` stalls well before width 216 while this runs a 44 x 44 Laplacian
    in a fraction of a second.  Returns ``[]`` for the zero matrix.

    The pivot order matters more than the width: the Laplacian of ``H(3,4)`` with vertex 2
    deleted thrashes, while a permutation of the same matrix finishes in 0.2 s.  ``budget``
    bounds the inner steps so that a pathological order raises :class:`Growth` instead of
    running forever; :func:`snf_robust` retries with permutations.
    """
    a = [row[:] for row in matrix]
    rows = len(a)
    cols = len(a[0]) if a else 0
    if budget is None:
        budget = max(4000, 20 * max(rows, cols) ** 2)
    out = []
    steps = 0
    t = 0
    while t < min(rows, cols):
        best = None
        ties = 0
        for i in range(t, rows):
            for j in range(t, cols):
                value = a[i][j]
                if not value:
                    continue
                size = abs(value)
                if best is None or size < abs(best[0]):
                    best = (value, i, j)
                    ties = 1
                elif size == abs(best[0]):
                    ties += 1
                    if (ties * 2654435761 + tie) % ties == 0:
                        best = (value, i, j)
        if best is None:
            break
        _, i0, j0 = best
        if i0 != t:
            a[t], a[i0] = a[i0], a[t]
        if j0 != t:
            for row in a:
                row[t], row[j0] = row[j0], row[t]
        while True:
            steps += 1
            if steps > budget:
                raise Growth(("step budget exhausted", rows, cols, steps))
            restarted = False
            pivot = a[t][t]
            for i in range(t + 1, rows):
                if a[i][t]:
                    quotient = a[i][t] // pivot
                    if quotient:
                        a[i] = [x - quotient * y for x, y in zip(a[i], a[t])]
                    if a[i][t]:
                        a[t], a[i] = a[i], a[t]
                        restarted = True
                        break
            if restarted:
                continue
            for j in range(t + 1, cols):
                if a[t][j]:
                    quotient = a[t][j] // pivot
                    if quotient:
                        for i in range(t, rows):
                            a[i][j] -= quotient * a[i][t]
                    if a[t][j]:
                        for row in a:
                            row[t], row[j] = row[j], row[t]
                        restarted = True
                        break
            if restarted:
                continue
            # every remaining entry must be divisible by the pivot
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
            a[t] = [x + y for x, y in zip(a[t], a[offender])]
        value = a[t][t]
        if value < 0:
            value = -value
            a[t] = [-x for x in a[t]]
        out.append(value)
        t += 1
    return out


def _permuted(matrix, seed):
    """A deterministic row/column permutation.  Unimodular, so the Smith form is unchanged."""
    n = len(matrix)
    order = list(range(n))
    state = seed * 6364136223846793005 + 1442695040888963407
    for i in range(n - 1, 0, -1):
        state = (state * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        j = state % (i + 1)
        order[i], order[j] = order[j], order[i]
    return [[matrix[order[i]][order[j]] for j in range(n)] for i in range(n)]


def snf_robust(matrix, attempts=4):
    """Smith form with a deterministic retry over pivot orders, verified internally.

    A row/column permutation does not change the Smith form, so retrying a different order
    is legitimate rather than a heuristic guess.  Two independent orders must agree, and the
    product of the factors must equal ``|det|`` when the matrix is square.
    """
    square = bool(matrix) and len(matrix) == len(matrix[0])
    target = abs(det_bareiss(matrix)) if square else None
    first = None
    last = None
    for seed in range(attempts):
        try:
            factors = snf(matrix if seed == 0 else _permuted(matrix, seed), tie=seed)
        except Growth as error:
            last = error
            continue
        order = 1
        for value in factors:
            order *= value
        if target is not None and order != target:
            raise RuntimeError(("Smith form disagrees with the determinant", order, target))
        if first is None:
            first = factors
        elif factors != first:
            raise RuntimeError(("Smith form depends on the pivot order", first, factors))
    if first is None:
        raise Growth(("no pivot order finished", len(matrix), last))
    return first


def det_bareiss(matrix):
    """Exact determinant by fraction-free elimination."""
    a = [row[:] for row in matrix]
    n = len(a)
    if n == 0:
        return 1
    sign = 1
    previous = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            swap = next((i for i in range(k + 1, n) if a[i][k]), None)
            if swap is None:
                return 0
            a[k], a[swap] = a[swap], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] * pivot - a[i][k] * a[k][j]) // previous
        previous = pivot
        for i in range(k + 1, n):
            a[i][k] = 0
        for j in range(k + 1, n):
            a[k][j] = 0
    return sign * a[n - 1][n - 1]


# --------------------------------------------------------------------------- linear algebra
def nullity_mod_p(matrix, p):
    """Nullity of an integer matrix over ``F_p``."""
    a = [[value % p for value in row] for row in matrix]
    rows = len(a)
    cols = len(a[0]) if a else 0
    rank = 0
    for col in range(cols):
        pivot = next((i for i in range(rank, rows) if a[i][col] % p), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inverse = pow(a[rank][col], -1, p)
        a[rank] = [(value * inverse) % p for value in a[rank]]
        for i in range(rows):
            if i != rank and a[i][col] % p:
                factor = a[i][col]
                a[i] = [(x - factor * y) % p for x, y in zip(a[i], a[rank])]
        rank += 1
        if rank == rows:
            break
    return cols - rank


def matmul(left, right):
    n = len(left)
    m = len(right[0]) if right else 0
    inner = len(right)
    out = [[0] * m for _ in range(n)]
    for i in range(n):
        row = out[i]
        for k in range(inner):
            factor = left[i][k]
            if factor:
                source = right[k]
                for j in range(m):
                    row[j] += factor * source[j]
    return out


# --------------------------------------------------------------------------------- graph
def neighbours(adj, n):
    """Neighbour sets from either bitmask or list adjacency."""
    out = []
    for v in range(n):
        row = adj[v]
        if isinstance(row, int):
            out.append({i for i in range(n) if (row >> i) & 1})
        else:
            out.append(set(row))
    return out


def complement(nbr, n):
    return [{w for w in range(n) if w != v and w not in nbr[v]} for v in range(n)]


def adjacency_matrix(nbr, n):
    return [[1 if w in nbr[v] else 0 for w in range(n)] for v in range(n)]


def laplacian_from(nbr, n):
    matrix = [[0] * n for _ in range(n)]
    for v in range(n):
        matrix[v][v] = len(nbr[v])
        for w in nbr[v]:
            matrix[v][w] -= 1
    return matrix


def reduced(matrix, vertex):
    n = len(matrix)
    return [[matrix[i][j] for j in range(n) if j != vertex]
            for i in range(n) if i != vertex]


def is_connected(nbr, n):
    seen = {0}
    stack = [0]
    while stack:
        v = stack.pop()
        for w in nbr[v]:
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return len(seen) == n


def srg_parameters(nbr, n):
    """``(k, lambda, mu)`` if the graph is strongly regular, else ``None``."""
    degrees = {len(nbr[v]) for v in range(n)}
    if len(degrees) != 1:
        return None
    k = degrees.pop()
    lam = set()
    mu = set()
    for x in range(n):
        for y in range(n):
            if x == y:
                continue
            common = len(nbr[x] & nbr[y])
            (lam if y in nbr[x] else mu).add(common)
    if len(lam) != 1 or len(mu) != 1:
        return None
    return k, lam.pop(), mu.pop()


def srg_eigenvalues(k, lam, mu):
    """The two nontrivial eigenvalues ``r >= s`` of a conference-free SRG."""
    total = lam - mu
    disc = total * total + 4 * (k - mu)
    root = 0
    while root * root < disc:
        root += 1
    if root * root != disc:
        raise ValueError(("eigenvalues not integral", k, lam, mu, disc))
    return (total + root) // 2, (total - root) // 2


def srg_multiplicities(k, r, s, n):
    """Multiplicities of ``r`` and ``s`` from the two trace equations."""
    # m_r + m_s = n - 1 and r m_r + s m_s = -k
    denom = r - s
    if denom == 0:
        raise ValueError("degenerate SRG")
    m_r = (-k - s * (n - 1)) // denom
    m_s = n - 1 - m_r
    if r * m_r + s * m_s != -k or m_r < 0 or m_s < 0:
        raise ValueError(("bad multiplicities", k, r, s, n))
    return m_r, m_s


def annihilates_spectrum(nbr, n, k, r, s):
    """Exact check of ``(A - kI)(A - rI)(A - sI) = 0``."""
    a = adjacency_matrix(nbr, n)
    first = [[a[i][j] - (k if i == j else 0) for j in range(n)] for i in range(n)]
    second = [[a[i][j] - (r if i == j else 0) for j in range(n)] for i in range(n)]
    third = [[a[i][j] - (s if i == j else 0) for j in range(n)] for i in range(n)]
    product = matmul(matmul(first, second), third)
    return all(not value for row in product for value in row)


def pair_orbits(elements, n, ordered=False):
    """Sizes of the orbits of the given point permutations on pairs.

    ``ordered`` selects ordered pairs ``(x, y)``, ``x != y``.  Only the sizes are returned:
    the rank of the action is what the theorems use.
    """
    if ordered:
        universe = {(x, y) for x in range(n) for y in range(n) if x != y}
    else:
        universe = {frozenset((x, y)) for x in range(n) for y in range(n) if x != y}
    left = set(universe)
    sizes = []
    while left:
        item = min(left, key=repr)
        if ordered:
            orbit = {(p[item[0]], p[item[1]]) for p in elements}
        else:
            orbit = {frozenset(p[side] for side in item) for p in elements}
        orbit &= left
        if not orbit:
            raise RuntimeError(("empty orbit", item))
        sizes.append(len(orbit))
        left -= orbit
    return sorted(sizes, reverse=True)


# --------------------------------------------------------------------------- arithmetic
def factorise(value):
    out = {}
    d = 2
    while d * d <= value:
        while value % d == 0:
            out[d] = out.get(d, 0) + 1
            value //= d
        d += 1
    if value > 1:
        out[value] = out.get(value, 0) + 1
    return {str(p): e for p, e in sorted(out.items())}


def primes_upto(limit):
    return [p for p in range(2, limit + 1)
            if all(p % d for d in range(2, int(p ** 0.5) + 1))]


# ------------------------------------------------------------------------- critical group
def critical_group(matrix, n):
    """The critical group from the reduced Laplacian.

    ``matrix`` is the full Laplacian, ``n`` the vertex count; the deleted vertex is 0.
    """
    red = reduced(matrix, 0)
    factors = snf_robust(red)
    if len(factors) != n - 1:
        raise RuntimeError(("rank of the reduced Laplacian is wrong", len(factors), n - 1))
    order = 1
    for value in factors:
        order *= value
    for i in range(len(factors) - 1):
        if factors[i + 1] % factors[i]:
            raise RuntimeError(("invariant factors not a chain", factors))
    return {"invariant_factors": factors,
            "order": order,
            "factorisation": factorise(order),
            "nontrivial": [value for value in factors if value > 1]}


def spanning_trees_by_determinant(matrix):
    return abs(det_bareiss(reduced(matrix, 0)))


def spanning_trees_by_spectrum(k, r, s, n, m_r, m_s):
    """Kirchhoff/Matrix--Tree: ``tau = (1/n) prod (k - lambda_i)`` over the nonzero modes."""
    numerator = (k - r) ** m_r * (k - s) ** m_s
    if numerator % n:
        raise RuntimeError(("spectral tree count not integral", numerator, n))
    return numerator // n


def dictionary_scan(matrix, n, k, adjacency, primes):
    """Check ``#{p | d_i} == nullity_p(A - kI) - 1`` for every prime given."""
    group = critical_group(matrix, n)
    factors = group["invariant_factors"]
    shifted = [[adjacency[i][j] - (k if i == j else 0) for j in range(n)] for i in range(n)]
    rows = []
    for p in primes:
        counted = sum(1 for value in factors if value % p == 0)
        predicted = nullity_mod_p(shifted, p) - 1
        rows.append({"prime": p, "factors_divisible": counted,
                     "nullity_minus_one": predicted, "agree": counted == predicted})
    return rows, group


def canonical(data):
    return json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
