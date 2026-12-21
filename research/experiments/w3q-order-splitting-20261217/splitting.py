"""Round 120 engine: the Smith form of ``f(A)`` as arithmetic in ``Z[x]/(m_A)``.

Setting.  ``A`` is an integer ``n x n`` matrix, diagonalisable over ``Q``, with DISTINCT
integer eigenvalues ``lambda_1..lambda_r`` of multiplicities ``n_i``.  Then
``m_A = prod (x - lambda_i)`` is squarefree and ``char poly = prod (x - lambda_i)^{n_i}``.
The order ``O = Z[x]/(m_A)`` is a free ``Z``-module of rank ``r``, and ``Z^n`` is a finitely
generated torsionfree ``O``-module of rank ``n`` with isotypic ranks ``n_i``.

    D := prod_{i<j} (lambda_i - lambda_j)        (the discriminant of ``O``)

Theorem (local splitting).  If ``p`` does not divide ``D`` then ``x - lambda_i`` are pairwise
comaximal in ``Z_(p)[x]``, so the Chinese remainder theorem splits ``O_(p) = prod Z_(p)``.
A finitely generated torsionfree module over a product of discrete valuation rings is
projective, hence free of the same ranks ``n_i`` on each factor.  Therefore

    coker f(A) (x) Z_(p)  =  (+)_i (Z / p^{v_p(f(lambda_i))} Z)^{n_i} .

Consequence: away from ``D`` the *multiset of p-adic exponents* of the invariant factors of
``f(A)`` is read off from ``f`` evaluated at the eigenvalues, with no Smith form at all.

The theorem says nothing when ``p | D``; that is where extra torsion can live.  The round
measures both sides of that line.
"""
import importlib.util
import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


INT = _load("integral120", os.path.join(EXP, "w3q-coinvariant-integral-20261211", "integral.py"))


# ------------------------------------------------------------------ small arithmetic
def factorise(value):
    out = {}
    value = abs(int(value))
    d = 2
    while d * d <= value:
        while value % d == 0:
            out[d] = out.get(d, 0) + 1
            value //= d
        d += 1
    if value > 1:
        out[value] = out.get(value, 0) + 1
    return out


def valuation(value, prime):
    value = abs(int(value))
    if value == 0:
        raise ValueError("valuation of zero")
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def primes_upto(limit):
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            for j in range(i * i, limit + 1, i):
                sieve[j] = False
    return [i for i, ok in enumerate(sieve) if ok]


# ------------------------------------------------------------------ matrix helpers
def identity(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def add_scaled_identity(matrix, scale):
    n = len(matrix)
    return [[matrix[i][j] + (scale if i == j else 0) for j in range(n)] for i in range(n)]


def matmul(left, right):
    return INT.matmul(left, right)


def difference(matrix, lam):
    n = len(matrix)
    return [[matrix[i][j] - (lam if i == j else 0) for j in range(n)] for i in range(n)]


def eval_poly(coefficients, matrix):
    """``coefficients[j]`` is the coefficient of ``x**j``; Horner, exact integers."""
    n = len(matrix)
    result = [[0] * n for _ in range(n)]
    for coefficient in reversed(coefficients):
        result = matmul(result, matrix)
        result = add_scaled_identity(result, coefficient)
    return result


def rank_q(matrix):
    """Rank over Q by exact rational elimination."""
    rows = len(matrix)
    cols = len(matrix[0]) if rows else 0
    a = [[Fraction(x) for x in row] for row in matrix]
    rank = 0
    for col in range(cols):
        pivot = None
        for i in range(rank, rows):
            if a[i][col]:
                pivot = i
                break
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        head = a[rank][col]
        a[rank] = [x / head for x in a[rank]]
        for i in range(rows):
            if i != rank and a[i][col]:
                factor = a[i][col]
                a[i] = [x - factor * y for x, y in zip(a[i], a[rank])]
        rank += 1
        if rank == rows:
            break
    return rank


def nullity_q(matrix):
    return len(matrix) - rank_q(matrix)


def rank_mod(matrix, prime):
    rows = len(matrix)
    cols = len(matrix[0]) if rows else 0
    a = [[x % prime for x in row] for row in matrix]
    rank = 0
    for col in range(cols):
        pivot = None
        for i in range(rank, rows):
            if a[i][col]:
                pivot = i
                break
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inverse = pow(a[rank][col], prime - 2, prime)
        a[rank] = [(x * inverse) % prime for x in a[rank]]
        for i in range(rows):
            if i != rank and a[i][col]:
                factor = a[i][col]
                a[i] = [(x - factor * y) % prime for x, y in zip(a[i], a[rank])]
        rank += 1
        if rank == rows:
            break
    return rank


def nullity_mod(matrix, prime):
    return len(matrix) - rank_mod(matrix, prime)


def valuation_mod(value, prime, modulus):
    """``v_p(value)`` capped at ``log_p(modulus)``; ``None`` if ``p^N`` divides ``value``."""
    value %= modulus
    if value == 0:
        return None
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def p_valuations(matrix, prime, power=12):
    """p-adic valuations of the Smith diagonal of ``matrix`` over the local ring ``Z_(p)``.

    Elimination over the chain ring ``Z/p^N``: at every step the pivot is an entry of minimal
    valuation, made a pure ``p**v`` by scaling with an inverse modulo ``p**(N-v)`` (a unit of
    ``Z_(p)``), then its row and column are cleared using exact divisions by ``p**v``.  Each
    step deletes one row and one column, so the procedure terminates.  The result is sorted
    ascending, with the zero/over-divisible slots last.
    """
    modulus = prime ** power
    a = [[x % modulus for x in row] for row in matrix]
    rows = len(a)
    cols = len(a[0]) if rows else 0
    out = []
    t = 0
    while t < min(rows, cols):
        best = None
        for i in range(t, rows):
            for j in range(t, cols):
                value = valuation_mod(a[i][j], prime, modulus)
                value = power if value is None else value
                if best is None or value < best[0]:
                    best = (value, i, j)
        value, i0, j0 = best
        if (i0, j0) != (t, t):
            a[t], a[i0] = a[i0], a[t]
            for row in a:
                row[t], row[j0] = row[j0], row[t]
        if value >= power:
            out.append(power)
            t += 1
            continue
        base = prime ** value
        order = prime ** (power - value)
        unit = (a[t][t] // base) % order
        inverse = pow(unit, -1, order)
        for row in a:
            row[t] = (row[t] * inverse) % modulus
        for i in range(rows):
            if i != t and a[i][t]:
                factor = a[i][t] // base
                a[i] = [(x - factor * y) % modulus for x, y in zip(a[i], a[t])]
        for j in range(cols):
            if j != t and a[t][j]:
                factor = a[t][j] // base
                for row in a:
                    row[j] = (row[j] - factor * row[t]) % modulus
        out.append(value)
        t += 1
    return out


def p_exponents(matrix, prime, rank, power=12):
    """Multiset of ``v_p`` of the NONZERO invariant factors of ``matrix`` (rank known)."""
    valuations = sorted(p_valuations(matrix, prime, power))
    return [v for v in valuations[:rank] if v]


def invariant_factors(matrix, prime_divisors, rank, power=12):
    """Exact invariant factors reconstructed from the p-adic valuations.

    The Smith form is diagonal with ``d_i | d_(i+1)``, so ``v_p`` is nondecreasing along the
    diagonal and the i-th invariant factor is ``prod_p p^{e_{p,i}}``.  Supplying every prime
    divisor of the order therefore determines the group; ``test_splitting`` gates the result
    against the corpus's independent Smith routine.  ``prime_divisors`` is passed explicitly
    because a Laplacian is singular and its determinant is zero.
    """
    columns = []
    for prime in prime_divisors:
        exponents = p_exponents(matrix, prime, rank, power)
        exponents = [0] * (rank - len(exponents)) + exponents
        columns.append((prime, exponents))
    factors = []
    for i in range(rank):
        value = 1
        for prime, exponents in columns:
            value *= prime ** exponents[i]
        factors.append(value)
    return factors


def determinant(matrix):
    """Exact determinant by rational elimination."""
    n = len(matrix)
    a = [[Fraction(x) for x in row] for row in matrix]
    det = Fraction(1)
    for col in range(n):
        pivot = None
        for i in range(col, n):
            if a[i][col]:
                pivot = i
                break
        if pivot is None:
            return 0
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            det = -det
        det *= a[col][col]
        head = a[col][col]
        for i in range(col + 1, n):
            if a[i][col]:
                factor = a[i][col] / head
                a[i] = [x - factor * y for x, y in zip(a[i], a[col])]
    return int(det)


# ------------------------------------------------------------------ the theorem
def discriminant(eigenvalues):
    out = 1
    for i in range(len(eigenvalues)):
        for j in range(i + 1, len(eigenvalues)):
            out *= eigenvalues[i] - eigenvalues[j]
    return out


def predict_p_exponents(eigenvalues, multiplicities, coefficients, prime):
    """Multiset of p-adic exponents in (+)_i (Z/p^{v_p(f(lambda_i))}Z)^{n_i}.

    Eigenvalues where ``f`` vanishes contribute a free summand, not torsion; they are
    skipped and counted, and the caller gates the count against the nullity of ``f(A)``.
    """
    values = [sum(coefficient * lam ** j for j, coefficient in enumerate(coefficients))
              for lam in eigenvalues]
    out = []
    free = 0
    for value, count in zip(values, multiplicities):
        if value == 0:
            free += count
            continue
        exponent = valuation(value, prime)
        if exponent:
            out.extend([exponent] * count)
    return sorted(out), free


def actual_p_exponents(factors, prime):
    """Multiset of the POSITIVE p-adic exponents of the invariant factors."""
    out = []
    for factor in factors:
        if factor in (0, 1):
            continue
        exponent = valuation(factor, prime)
        if exponent:
            out.append(exponent)
    return sorted(out)


def eigenstructure_certificate(matrix, eigenvalues, multiplicities):
    """Certify the hypothesis: minimal polynomial divides ``prod (x - lambda_i)`` and the
    geometric multiplicities match, so the char poly is ``prod (x - lambda_i)^{n_i}``."""
    n = len(matrix)
    minimal = [1]
    for lam in eigenvalues:
        nxt = [0] * (len(minimal) + 1)
        for j, coefficient in enumerate(minimal):
            nxt[j + 1] += coefficient
            nxt[j] -= lam * coefficient
        minimal = nxt
    kills = eval_poly(minimal, matrix) == [[0] * n for _ in range(n)]
    nullities = [nullity_q(difference(matrix, lam)) for lam in eigenvalues]
    out = {
        "minimal_polynomial_kills": kills,
        "nullities": nullities,
        "nullities_match": nullities == list(multiplicities),
        "multiplicities_sum_to_n": sum(multiplicities) == n,
        "squarefree": len(set(eigenvalues)) == len(eigenvalues),
    }
    out["certified"] = all(out[key] for key in
                           ("minimal_polynomial_kills", "nullities_match",
                            "multiplicities_sum_to_n", "squarefree"))
    return out


def classification(matrix, eigenvalues, multiplicities, coefficients, prime, factors=None,
                   nullity=None):
    """One (matrix, f, p) cell: prediction, actual, and whether the theorem covers it."""
    disc = discriminant(eigenvalues)
    covered = disc % prime != 0
    image = eval_poly(coefficients, matrix)
    rank = rank_q(image)
    if factors is None:
        values = [sum(c * lam ** j for j, c in enumerate(coefficients)) for lam in eigenvalues]
        order = 1
        for value, count in zip(values, multiplicities):
            if value:
                order *= abs(value) ** count
        factors = invariant_factors(image, sorted(factorise(order)), rank)
    predicted, free = predict_p_exponents(eigenvalues, multiplicities, coefficients, prime)
    actual = actual_p_exponents(factors, prime)
    if nullity is None:
        nullity = len(matrix) - rank
    return {
        "covered": covered,
        "prime": prime,
        "predicted": predicted,
        "actual": actual,
        "agree": predicted == actual,
        "nontrivial": any(predicted),
        "free_rank_predicted": free,
        "nullity": nullity,
    }
