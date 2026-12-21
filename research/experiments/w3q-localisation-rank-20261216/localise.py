"""Round 101: the localisation splitting, and the first odd-Sylow coinvariant types.

## The theorem

Let ``H`` be a finite group acting on a chain complex ``C`` of abelian groups, ``m = |H|``,
and ``N = sum_{g in H} g`` the norm.  For every prime ``q`` that does not divide ``m`` the
averaging element ``e = N / m`` is an idempotent chain map of ``C (x) Z[1/q]``, so

    C (x) Z[1/q]  =  C^H (x) Z[1/q]  (+)  ker N (x) Z[1/q] ,

and on the same ring the inclusion of the fixed points and the projection to the
coinvariants are mutually inverse:  ``C^H (x) Z[1/q] = C_H (x) Z[1/q]``.  Consequences:

  (i)   ``rank H_k(C^H) = rank H_k(C_H)``  for every ``k`` and every finite ``H``.
        The rank of an abelian group does not change under ``(x) Z[1/q]``, and the
        equality of complexes above holds for a choice of ``q`` outside ``m`` alone --
        so this is an identity over ``Z``, not a local one.
  (ii)  the ``q``-primary torsion of ``H_*(C^H)`` and of ``H_*(C_H)`` agree whenever
        ``q`` does not divide ``m``.
  (iii) if ``H_*(C)`` is torsion-free then, by (i)'s splitting, ``H_*(C^H)`` is
        ``q``-torsion-free for every ``q`` outside ``m``; by (ii) the same holds for
        ``C_H``.  So all torsion of both is supported on the primes of ``m``.

Nothing here needs the action to be untwisted: a sign character ``chi`` replaces ``N`` by
``sum chi(g)^-1 g`` and the three consequences are unchanged.

## What is *not* true

    rank H_k(C)  !=  rank H_k(C^H) + rank H_k(C_H)

The idempotent splits ``C`` into the fixed points and ``ker N`` -- the trace-zero part --
not into the fixed points and the coinvariants.  The doily under its full group already
separates the two at degree 0: ``H_0(C^G) = Z`` and ``H_0(C_G) = Z``, but ``H_0(C) = Z``,
so the sum is 2 and the rank of ``C`` is 1.  ``test_localise`` pins that counterexample.

The correct companion identity is

    rank H_k(C^H) + rank H_k(ker N) = rank H_k(C) ,

which is what the split ``C = C^H (+) ker N`` says once ``m`` is inverted; ``ker N`` has
never been computed in this programme, and this round does not compute it.

## What this round computes

The sixteen ``Sylow3`` and ``Sylow5`` rows of the coinvariant table.  They exist in the
roster of rounds 93 and 97 but were never filled: both rounds looked the row up in round
89's stored answers and skipped a row that had none.  For an odd ``|H|`` there is no dead
orbit (K2114), so these rows are complexes of *free* abelian groups.

The theorem predicts, before any of them is computed:

  * their free ranks equal those of the invariant rows of round 86, degree by degree;
  * their torsion is ``3``-primary (``Sylow3``) and ``5``-primary (``Sylow5``);
  * for ``q`` not dividing ``|H|``, ``dim H_*(C_H ; F_q)`` equals the universal-coefficient
    prediction built from round 86's *integral* invariant type -- two disjoint engines,
    an isomorphism test rather than a rank test.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXPERIMENTS = os.path.dirname(HERE)
for extra in ("w3q-type-obstruction-20261211", "w3q-torsion-type-20261211",
              "w3q-coinvariant-integral-20261211", "w3q-cone-repair-20261211"):
    sys.path.insert(0, os.path.join(EXPERIMENTS, extra))

import certify as C  # noqa: E402
import integral as I  # noqa: E402


def prime_support(factors):
    """The set of primes dividing at least one invariant factor."""
    out = set()
    for value in factors:
        value = int(value)
        divisor = 2
        while divisor * divisor <= value:
            if value % divisor == 0:
                out.add(divisor)
                while value % divisor == 0:
                    value //= divisor
            divisor += 1
        if value > 1:
            out.add(value)
    return out


def supported_in(factors, primes):
    """Whether every prime of every invariant factor lies in ``primes``."""
    return prime_support(factors) <= set(primes)


def uct_betti(rows, prime):
    """``dim H_k(; F_prime)`` predicted by universal coefficients from an integral type.

    ``rows`` is ``[[degree, free rank, invariant factors > 1], ...]``.  A factor divisible
    by ``prime`` contributes one dimension in its own degree and one in the degree above:
    ``H_k(;F) = H_k (x) F (+) Tor(H_(k-1), F)``.
    """
    by_degree = {int(degree): (int(free), list(factors)) for degree, free, factors in rows}
    degrees = sorted(by_degree)
    hits = {degree: sum(1 for value in by_degree[degree][1] if int(value) % prime == 0)
            for degree in degrees}
    out = []
    for degree in degrees:
        previous = hits[degree - 1] if degree else 0
        out.append(by_degree[degree][0] + hits[degree] + previous)
    return out


def rank_mod_q(columns, prime):
    """Rank over ``F_prime`` of a sparse matrix given as one ``{row: value}`` per column."""
    pivots = {}
    for column in columns:
        current = {}
        for row, value in column.items():
            reduced = value % prime
            if reduced:
                current[row] = reduced
        while current:
            row = max(current)
            factor = current[row]
            if row not in pivots:
                inverse = pow(factor, prime - 2, prime)
                pivots[row] = {key: (value * inverse) % prime
                               for key, value in current.items()}
                break
            other = pivots[row]
            for key, value in other.items():
                reduced = (current.get(key, 0) - factor * value) % prime
                if reduced:
                    current[key] = reduced
                elif key in current:
                    del current[key]
    return len(pivots)


def _column(block, index):
    """One column of a block dictionary, whichever container the record uses.

    ``B.blocks`` stores ``A[degree]`` as a *list* of columns; the fixtures in
    ``test_localise`` store it as a ``{index: column}`` dict.  Both are legitimate.
    """
    if block is None:
        return {}
    if isinstance(block, dict):
        return block.get(index, {})
    return block[index] if index < len(block) else {}


def live_columns(record, degree):
    """Columns of ``d_degree`` restricted to live generators, as sparse integer columns.

    Over ``F_q`` with ``q`` odd the dead summand ``(Z/2)^dead`` of ``C_H`` vanishes under
    ``(x) F_q``, and with it the whole live-to-dead block; what is left is the live-to-live
    block ``A``.  That is why this function never reads ``B``, ``C`` or ``E``.
    """
    block = record["A"].get(degree, {})
    out = []
    for index in range(record["live_counts"][degree]):
        out.append(dict(_column(block, index)))
    return out


def betti_mod_q(record, prime):
    """``dim H_k(C_H ; F_prime)``.

    ``prime == 2`` uses round 89's sparse mod-2 engine, which knows that the dead summand
    survives mod 2 and that an even live entry dies.  An odd prime uses the live block
    alone, for the reason in ``live_columns``.
    """
    if prime == 2:
        return I.betti_f2_sparse(record)
    degrees = len(record["live_counts"])
    ranks = [0] * degrees
    for degree in range(1, degrees):
        ranks[degree] = rank_mod_q(live_columns(record, degree), prime)
    out = []
    for degree in range(degrees):
        boundary = ranks[degree + 1] if degree + 1 < degrees else 0
        out.append(record["live_counts"][degree] - ranks[degree] - boundary)
    return out


def complex_residual(record, prime):
    """Number of nonzero entries of the live live-block of ``d^2`` modulo ``prime``.

    ``C_H`` is a complex of ``Z``-modules, so this is zero integrally; a nonzero residue
    would mean that ``(x) F_prime`` is not a complex and that ``betti_mod_q`` is computing
    a homology it has no right to.  It is the cheapest possible falsifier of the mod-``q``
    route, so it is gated rather than trusted.
    """
    bad = 0
    degrees = len(record["live_counts"])
    for degree in range(2, degrees):
        upper = record["A"].get(degree - 1, {})
        block = record["A"].get(degree, {})
        for index in range(record["live_counts"][degree]):
            accumulated = {}
            for row, value in _column(block, index).items():
                for inner, scale in _column(upper, row).items():
                    accumulated[inner] = accumulated.get(inner, 0) + value * scale
            bad += sum(1 for value in accumulated.values() if value % prime)
    return bad


def chain_rank_violations(count, diffs):
    """``rank d_k + rank d_(k+1) <= dim C_k``, degree by degree.

    A bad rank is the one failure mode a Smith form can hide, because the invariant
    factors of a wrong rank still look like invariant factors.  ``diffs[k]`` is ``d_k``
    with ``count[k-1]`` rows and ``count[k]`` columns, so the two maps meeting in degree
    ``k`` are ``diffs[k]`` and ``diffs[k+1]``.
    """
    # ``chain_matrices`` starts with an empty ``d_0``; it has no rows to diagonalise
    ranks = [0 if not matrix else C.rank(matrix) for matrix in diffs]
    violations = 0
    for degree in range(len(count)):
        left = ranks[degree] if degree < len(ranks) else 0
        right = ranks[degree + 1] if degree + 1 < len(ranks) else 0
        if left + right > count[degree]:
            violations += 1
    return violations
