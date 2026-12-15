"""Round 102: what a universal-coefficient census can and cannot recover.

The setup is the one left open by round 101: the ``Sylow5`` rows of ``W(3,3)`` and
``H(3,4)`` on both sides, whose exact Smith form is out of budget because a ``Sylow5``
orbit has five cells (widest 2768 and 6844, against 813 for the same board's
``Sylow2``).

Two statements do the work here, and one tempting statement is false.

1.  (False.)  ``H_*(C)`` torsion-free does *not* force ``H_*(C_P)`` torsion-free.
    The argument that suggests it is the long exact sequence of

        0 -> C^P -> C --(t-1)--> C -> C_P -> 0

    which for a cyclic ``P = <t>`` puts ``H_k(C_P)`` in

        0 -> coker(beta_k) -> H_k(C_P) -> ker(alpha_(k-1)) -> 0,

    with ``beta = (t-1)_*`` on ``H_k(C)``.  Both ends look like subquotients of a free
    abelian group -- but a *quotient* of a free abelian group need not be free.  Only
    subgroups are.  ``coker(beta_k)`` is a quotient, and a quotient of ``Z^r`` can be
    ``Z/p``.  The minimal witness is ``C = (ZP --N--> ZP)`` with ``N = sum t^i``:
    ``H_*(C) = (Z^(p-1), 0)`` is torsion-free, while ``C_P = (Z --p--> Z)`` has
    ``H_0 = Z/p``.  The doily at ``p = 5`` is the geometric instance of the same thing.

2.  (True.)  Every torsion prime of ``H_k(C_P)`` divides ``|P|``.  Since
    ``dim H_k(C_P ; F_q) = rank_k + t_k + t_(k-1)`` for a prime ``q``, where ``t_k``
    counts the invariant factors of ``H_k(C_P)`` divisible by ``q``, the *counts* are
    recoverable from mod-``q`` Betti numbers and the free ranks alone:

        t_k = dim H_k(C_P ; F_q) - rank_k - t_(k-1),   t_(-1) = 0.

3.  (True, and cheap.)  ``q = 101`` divides no group order in the roster, so
    ``dim H_*(C_P ; F_101)`` *is* the free rank.  That gives the ranks of the four
    out-of-budget rows without touching a Smith form.

What the census cannot see is the exponents: ``Z/5`` and ``Z/25`` contribute equally
to ``t_k``.  The four completed rows therefore carry ``(Z/5)^t`` and one conjecture,
stated as a conjecture -- the exact types of the twelve computable odd rows are the
evidence that the exponent is one when ``|P|`` is prime.

Notation.  ``C`` is a complex of free abelian groups with a ``P``-action, ``P`` cyclic
of order ``p``, ``C^P`` the fixed subcomplex, ``C_P = C (x)_(ZP) Z`` the coinvariants
that round 88 calls ``C_H``.
"""


def prime_divisors(value):
    """The primes dividing a positive integer."""
    out, rest, divisor = [], abs(int(value)), 2
    while divisor * divisor <= rest:
        if rest % divisor == 0:
            out.append(divisor)
            while rest % divisor == 0:
                rest //= divisor
        divisor += 1 if divisor == 2 else 2
    if rest > 1:
        out.append(rest)
    return out


def counts_from_betti(betti, ranks):
    """``t_k`` with ``betti[k] = ranks[k] + t_k + t_(k-1)``, ``t_(-1) = 0``.

    A negative entry means the three inputs disagree: the mod-``q`` dimension is
    smaller than the rank, or the previous degree's count was overestimated.  Callers
    test for that; it is the only failure mode of the recursion.
    """
    if len(betti) != len(ranks):
        raise ValueError("betti and ranks must agree in length")
    out, previous = [], 0
    for degree, (dimension, rank) in enumerate(zip(betti, ranks)):
        if dimension is None or rank is None:
            out.append(None)
            previous = 0
            continue
        count = int(dimension) - int(rank) - previous
        out.append(count)
        previous = count
    return out


def count_in_type(factors, prime):
    """How many invariant factors of a torsion type are divisible by ``prime``."""
    return sum(1 for value in factors if int(value) % int(prime) == 0)


def type_counts(degrees, prime):
    """``t_k`` read off a stored exact type ``[[degree, free, factors], ...]``."""
    out = []
    for _degree, _rank, factors in degrees:
        out.append(count_in_type(factors, prime))
    return out


def factors_from_counts(counts, prime):
    """The type the census predicts: ``counts[k]`` copies of ``prime`` in degree ``k``."""
    return [[prime] * (0 if count is None else max(0, count)) for count in counts]


def betti_from_type(degrees, prime):
    """Universal coefficients: ``dim H_k(;F_q) = rank_k + t_k + t_(k-1)``."""
    counts = type_counts(degrees, prime)
    out, previous = [], 0
    for index, (_degree, rank, _factors) in enumerate(degrees):
        out.append(int(rank) + counts[index] + previous)
        previous = counts[index]
    return out


def total_order(counts, prime):
    """``|tor|`` of a type given its factor counts, as an exponent of ``prime``."""
    return sum(0 if count is None else max(0, count) for count in counts)


def negative_degrees(counts):
    """The degrees where the recursion produced an impossible negative count."""
    return [degree for degree, count in enumerate(counts)
            if count is not None and count < 0]


def skipped_degrees(values):
    """The degrees whose value is missing, e.g. a mod-``q`` dimension over budget."""
    return [degree for degree, value in enumerate(values) if value is None]
