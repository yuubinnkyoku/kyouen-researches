"""Round 102: what a universal-coefficient census can and cannot recover.

The setup is the one left open by round 101: the ``Sylow5`` rows of ``W(3,3)`` and
``H(3,4)`` on both sides, whose exact Smith form is out of budget because a ``Sylow5``
orbit has five cells (widest 2768 and 6844, against 813 for the same board's
``Sylow2``).

Three statements do the work here.  The first two are false, or were before review;
the third is the one the round rests on.

1.  (False.)  ``H_*(C)`` torsion-free does *not* force ``H_*(C_P)`` torsion-free.
    That much survives review, and both witnesses below are real.  What does not
    survive is the explanation once offered for it: the four-term sequence

        0 -> C^P -> C --(t-1)--> C -> C_P -> 0

    is exact in every degree, but it does *not* put ``H_k(C_P)`` in

        0 -> coker((t-1)_*) -> H_k(C_P) -> ker(alpha_(k-1)) -> 0.

    On the minimal witness ``C = (ZP --N--> ZP)``, ``N = sum t^i``, ``p = 3``:
    ``H_*(C) = (Z^2, Z^2)`` is free, ``coker((t-1)_* on H_1) = Z/3`` and
    ``ker(alpha_0) = H_0(C^P) = Z/3``, so the formula predicts ``|tor H_1(C_P)| = 9``,
    while ``H_1(C_P) = 0``.  Degree 0 fits by accident (``3*1 = 3``), which is why
    a fixture that only looked there passed.  A four-term degreewise exact sequence of
    complexes gives two short exact sequences through their common quotient, not one
    long exact sequence through the middle group; the correct object is the periodic
    resolution, whose differentials alternate between ``t-1`` and ``N``.
    ``K2460`` records the retraction.

    The witnesses stand: ``C = (ZP --N--> ZP)`` with ``H_* = Z^(p-1)`` in degrees 1
    and 0 and ``H_0(C_P) = Z/p``, and the doily at ``P = Sylow5``, whose
    coinvariant type carries ``Z/5`` in degrees 1 and 3 over free ``H_*(C)``.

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
