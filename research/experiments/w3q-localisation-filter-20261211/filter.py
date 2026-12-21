"""Round 90 -- the localisation filter: where the torsion of this project comes from.

Rounds 85 to 89 built thirty-two twisted homology vectors and recorded one thing
about them that had no explanation: every torsion prime that appears divides the
order of the group acting (round 89, ninety-four vectors, "no mechanism").  This
module supplies the mechanism, and the mechanism says the observation was the
weaker of two statements.

  Lemma 1 (localisation).  For a finite group ``H`` and a prime ``p`` not dividing
  ``|H|``, the map ``1 -> (1/|H|) sum g`` splits the augmentation ``Z_(p)[H] ->
  Z_(p)``, so ``Z_(p)`` is projective over ``Z_(p)[H]``, so both ``(-)^H`` and
  ``(-)_H`` are exact there.  Hence for any complex ``C`` of ``Z[H]``-modules

      H_*(C_H) (x) Z_(p)  =  (H_*(C) (x) Z_(p))_H
      H_*(C^H) (x) Z_(p)  =  (H_*(C) (x) Z_(p))^H.

  So a prime coprime to ``|H|`` cannot be *created* by the twist.  It can be
  destroyed: the right-hand side is a quotient of the ``p``-primary part, and a
  nontrivial action kills it.  Creation is what the lemma forbids.

  Lemma 2 (arithmetic, cyclic modules only).  For a *cyclic* ``p``-power module
  ``Z/p^e`` a ``q``-group (``q != p``) acts through ``Aut(Z/p^e)``, of order
  ``p^(e-1) (p-1)``, and ``q`` divides neither factor unless ``q`` divides
  ``p - 1``.  So ``q`` not dividing ``p - 1`` forces the action to be trivial.

Lemma 2 is **false for non-cyclic modules** and this module carries the
counterexample rather than a footnote: ``q = 3`` does not divide ``p - 1 = 1``,
yet ``GL_2(F_2)`` has order 6 and an order-3 element acts nontrivially on
``(Z/2)^2``.  The theorem does not use Lemma 2 -- Lemma 1 alone gives it, because a
``q``-power group order is not divisible by any other prime -- so Lemma 2 is
recorded as a remark about *why* a surviving class survives, and the controls test
it only where it is true.

For cyclic modules the criterion is sharp in a second respect: a nontrivial action
of a ``q``-group with ``q != p`` makes ``a - 1`` a unit modulo ``p^e``, so it kills
the invariants and the coinvariants outright.  The genuine failure of the converse
is only that ``q | p - 1`` does not *force* a nontrivial action.  So the filter
forbids and never guarantees, and every "allowed but empty" slot in the driver's
ledger is a fact about the boards rather than about the arithmetic.

Nothing here computes a homology group.  ``betti_fp_sparse`` computes mod-``p``
Betti numbers of the *untwisted* complex, which is the census the filter needs.
"""

import math


# --------------------------------------------------------------------------
# arithmetic
# --------------------------------------------------------------------------

def is_prime(number):
    """Trial division.  The driver only ever asks this about primes below 100."""
    if number < 2:
        return False
    if number % 2 == 0:
        return number == 2
    divisor = 3
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 2
    return True


def prime_divisors(number):
    """Sorted list of the prime divisors of a positive integer."""
    if number < 1:
        raise ValueError("prime_divisors wants a positive integer, got %r" % (number,))
    out = []
    rest = number
    divisor = 2
    while divisor * divisor <= rest:
        if rest % divisor == 0:
            out.append(divisor)
            while rest % divisor == 0:
                rest //= divisor
        divisor += 1 if divisor == 2 else 2
    if rest > 1:
        out.append(rest)
    return out


def p_power_part(number, prime):
    """The largest power of ``prime`` dividing ``number``."""
    part = 1
    while number % prime == 0:
        number //= prime
        part *= prime
    return part


def prime_power_base(order):
    """Return ``q`` if ``order`` is a prime power ``q^k``, else ``None``."""
    if order < 2:
        return None
    divisors = prime_divisors(order)
    if len(divisors) != 1:
        return None
    return divisors[0]


def coprime_to_group(prime, order):
    """``True`` when ``prime`` does not divide ``order``: Lemma 1 applies."""
    return order % prime != 0


def trivial_action_forced(q, p):
    """``True`` when a ``q``-group must act trivially on a *cyclic* ``p``-power module.

    ``Aut(Z/p^e)`` has order ``p^(e-1) (p-1)``, so a ``q``-group meets it only
    through its ``gcd(q^k, p-1)`` part.  ``q != p`` is assumed; the pair ``q == p``
    is not a statement of Lemma 2 at all.

    The word *cyclic* is not removable.  ``Aut((Z/p)^2)`` contains ``GL_2(F_p)``, of
    order ``p (p-1)^2 (p+1)``, and the ``p+1`` factor lets a ``q``-group act
    nontrivially with ``q`` not dividing ``p - 1``.  ``(Z/2)^2`` under ``Z/3`` is
    the smallest counterexample and ``lemma2_noncyclic_counterexample`` builds it.
    """
    if q == p:
        raise ValueError("Lemma 2 is about q != p; got q = p = %r" % (p,))
    return (p - 1) % q != 0


# --------------------------------------------------------------------------
# reading a homology vector
# --------------------------------------------------------------------------

def torsion_factors(rows):
    """All invariant factors > 1 appearing anywhere in a ``[[degree, rank, f]]``."""
    out = []
    for _degree, _rank, factors in rows:
        out.extend(factors)
    return out


def torsion_primes(rows):
    """Sorted set of primes dividing some invariant factor."""
    primes = set()
    for factor in torsion_factors(rows):
        primes.update(prime_divisors(factor))
    return sorted(primes)


def p_primary(rows, p):
    """The ``p``-primary part of each degree, as a list of exponents, descending.

    A degree holding ``Z/12`` and ``Z/18`` has two cyclic summands of ``2``-order
    ``4`` and ``2``, so its ``2``-exponents are ``[2, 1]``; its ``3``-exponents are
    ``[2, 1]`` as well.  The exponents are what the exponent bound is stated in, and
    the orders are not, because ``Z/4`` and ``Z/2 (+) Z/2`` are different groups
    with the same order.
    """
    out = []
    for _degree, _rank, factors in rows:
        exponents = []
        for factor in factors:
            exponent = 0
            while factor % p == 0:
                factor //= p
                exponent += 1
            if exponent:
                exponents.append(exponent)
        out.append(sorted(exponents, reverse=True))
    return out


def p_primary_absent(rows, p):
    """``True`` when no invariant factor of ``rows`` is divisible by ``p``."""
    return not any(factor % p == 0 for factor in torsion_factors(rows))


def max_p_exponent(rows, p):
    """Largest ``e`` with ``p^e`` in some invariant factor, or ``0``."""
    best = 0
    for factor in torsion_factors(rows):
        exponent = 0
        while factor % p == 0:
            factor //= p
            exponent += 1
        best = max(best, exponent)
    return best


# --------------------------------------------------------------------------
# mod-p Betti numbers of the untwisted complex
# --------------------------------------------------------------------------

def _column_rows(record, degree, p):
    """Column ``i`` of ``d_degree`` reduced mod ``p``, as a row -> value dict.

    Only the live block is read, and the record must be dead-free: this routine is
    for the untwisted complex, where every cell is its own orbit and the honest
    integer differential sits in ``A``.  Silently dropping the dead blocks of a
    twisted record would compute a different complex, so it raises instead.
    """
    if any(record["dead_counts"]):
        raise ValueError("betti_fp_sparse wants the untwisted complex, "
                         "and this record has dead orbits")
    if any(record.get("B", {}).get(degree, ())):
        # a dead-free record still carries a per-cell list in ``B``; it must be a
        # list of empty dicts, and a nonempty one means this is not the untwisted
        # complex after all
        raise ValueError("a dead-free record must have an empty B block")
    columns = []
    for i in range(record["live_counts"][degree]):
        column = {}
        for row, value in record["A"][degree][i].items():
            reduced = value % p
            if reduced:
                column[row] = reduced
        columns.append(column)
    return columns


def fp_rank_sparse(columns, p):
    """Rank over ``F_p`` of a matrix given as column dicts, by elimination.

    ``columns`` may be mutated; the caller owns fresh dicts.  Each column is
    normalised to a unit pivot first: over ``F_2`` that is free, over ``F_3`` and
    ``F_5`` it is the step whose omission silently computes the rank of a
    *different* matrix.
    """
    pivots = {}
    for column in columns:
        current = dict(column)
        while current:
            pivot = max(current)
            value = current[pivot] % p
            if value == 0:
                del current[pivot]
                continue
            if pivot not in pivots:
                inverse = pow(value, p - 2, p)
                pivots[pivot] = {row: (entry * inverse) % p
                                 for row, entry in current.items()}
                break
            scale = value
            for row, entry in pivots[pivot].items():
                reduced = (current.get(row, 0) - scale * entry) % p
                if reduced:
                    current[row] = reduced
                elif row in current:
                    del current[row]
    return len(pivots)


def betti_fp_sparse(record, p):
    """``dim H_k(C ; F_p)`` of a dead-free (untwisted) complex."""
    degrees = len(record["live_counts"])
    ranks = [0] * degrees
    for k in range(1, degrees):
        ranks[k] = fp_rank_sparse(_column_rows(record, k, p), p)
    out = []
    for k in range(degrees):
        total = record["live_counts"][k] + record["dead_counts"][k]
        boundary = ranks[k + 1] if k + 1 < degrees else 0
        out.append(total - ranks[k] - boundary)
    return out


def torsion_free_verdict(record, ranks, primes):
    """Whether ``dim H_k(C ; F_p)`` equals ``ranks`` in every degree, for every ``p``.

    The universal coefficient formula is ``dim H_k(;F_p) = rank_k + t_k + t_(k-1)``,
    so a ``p``-torsion summand in degree ``k`` raises the count in degree ``k`` *and*
    in degree ``k-1``.  Equality of the whole vector with the rank vector at a prime
    ``p`` therefore rules out ``p``-torsion in every degree at once: the equations
    ``t_k + t_(k-1) = 0`` start from ``t_(-1) = 0`` and give ``t_0 = t_1 = ... = 0``.
    Comparing one degree at a time would *not* do it, which is why the comparison is
    of the whole vector.

    That is a one-way test: it cannot see torsion at a prime outside the given set,
    which is why the driver reports the primes it used.
    """
    table = {}
    for p in primes:
        table[p] = betti_fp_sparse(record, p)
    agrees = {p: table[p] == list(ranks) for p in primes}
    return {"betti_fp": table, "agrees_with_rank": agrees,
            "torsion_free_at": sorted(p for p in primes if agrees[p])}


# --------------------------------------------------------------------------
# Lemma 2 controls: brute force on a cyclic module
# --------------------------------------------------------------------------

def invariants_bruteforce(modulus, a):
    """``{x in Z/modulus : a x = x}`` as a sorted list."""
    return [x for x in range(modulus) if (a * x - x) % modulus == 0]


def coinvariants_bruteforce(modulus, a):
    """``(Z/modulus) / (a - 1)(Z/modulus)``, as one representative per coset."""
    elements = list(range(modulus))
    image = sorted({(a * x - x) % modulus for x in elements})
    if image == elements:
        return [0]
    cosets, seen = [], set()
    for x in elements:
        if x in seen:
            continue
        coset = sorted({(x + y) % modulus for y in image})
        seen.update(coset)
        cosets.append(coset[0])
    return sorted(cosets)


def cyclic_survival(modulus, a):
    """Whether both the invariants and the coinvariants have full order."""
    return (len(invariants_bruteforce(modulus, a)) == modulus
            and len(coinvariants_bruteforce(modulus, a)) == modulus)


def units_of_order_dividing(modulus, q):
    """Every unit ``a`` of ``Z/modulus`` with ``a^q = 1``, sorted."""
    out = []
    for a in range(2, modulus):
        if math.gcd(a, modulus) != 1:
            continue
        if pow(a, q, modulus) == 1:
            out.append(a)
    return out


def lemma2_cyclic_control(triples):
    """Exhaustive check of Lemma 2 where it is true: cyclic ``p``-power modules.

    ``triples`` are ``(q, p, e)``.  For each, every unit ``a`` of ``Z/p^e`` with
    ``a^q = 1`` is enumerated and three things are tested:

    * soundness -- if ``q`` does not divide ``p - 1`` then ``a = 1`` is the only
      such unit, so the action is forced trivial and the torsion survives;
    * sharpness -- if ``q`` does divide ``p - 1`` then a nontrivial ``a`` exists;
    * cyclic sharpness -- every nontrivial ``a`` makes ``a - 1`` a unit modulo
      ``p^e``, so it kills the invariants and the coinvariants.  This is the
      assertion that can fail, and it is why the filter only forbids.

    ``q == p`` is outside the lemma: the ``p``-Sylow of ``Aut(Z/p^e)`` circulates
    there, and it is not tested.
    """
    records = []
    for q, p, e in triples:
        if q == p:
            raise ValueError("Lemma 2 excludes q == p; got (%r, %r, %r)" % (q, p, e))
        modulus = p ** e
        units = units_of_order_dividing(modulus, q)
        nontrivial = [a for a in units if a % modulus != 1]
        forced = (p - 1) % q != 0
        records.append({
            "q": q, "p": p, "e": e, "modulus": modulus,
            "q_divides_p_minus_one": not forced,
            "lemma2_says_trivial": forced,
            "units_of_order_dividing_q": units,
            "nontrivial_units": nontrivial,
            "any_nontrivial_unit_exists": bool(nontrivial),
            "sound": (not forced) or (not nontrivial),
            "trivial_action_survives": cyclic_survival(modulus, 1),
            "every_nontrivial_unit_kills": all(
                not cyclic_survival(modulus, a) for a in nontrivial),
        })
    return records


def lemma2_noncyclic_counterexample():
    """``(Z/2)^2`` under an order-3 element of ``GL_2(F_2)``.

    ``q = 3`` does not divide ``p - 1 = 1``, so Lemma 2 would say every action of a
    ``3``-group on ``2``-power torsion is trivial.  ``GL_2(F_2)`` is ``S_3``, so it
    has an element of order 3, and that element fixes only the zero vector.  The
    lemma is therefore false for non-cyclic modules, and this is the smallest
    witness.
    """
    p, q = 2, 3
    matrix = [[0, 1], [1, 1]]
    vectors = [(a, b) for a in range(p) for b in range(p)]

    def apply(vector):
        return tuple(sum(matrix[i][j] * vector[j] for j in range(2)) % p
                     for i in range(2))

    def iterate(vector, times):
        image = vector
        for _ in range(times):
            image = apply(image)
        return image

    fixed = [list(v) for v in vectors if apply(v) == v]   # lists, so JSON round-trips
    return {
        "p": p, "q": q,
        "q_divides_p_minus_one": (p - 1) % q == 0,
        "matrix": matrix,
        "order_three": all(iterate(v, 3) == v for v in vectors),
        "nontrivial": any(iterate(v, 1) != v for v in vectors),
        "fixed_vectors": fixed,
        "refutes_lemma2_for_noncyclic_modules": True,
    }


def invariant_but_alive_witness():
    """A nontrivial ``Z/2`` action on ``5``-torsion that leaves ``Z/5`` alive.

    The converse of Lemma 2 fails for a different reason than the ``q == p``
    regime, and this is a right-regime witness: ``q = 2`` divides ``p - 1 = 4``, so
    a nontrivial action is allowed, and ``Z/5 (+) Z/5`` under ``diag(-1, 1)`` keeps
    the ``+1`` summand, so the coinvariants are ``Z/5``.  Nontrivial does not mean
    lethal.  The module splits over ``F_p[C_2]``, and it has to.
    """
    p = 5
    action = [[-1 % p, 0], [0, 1]]
    vectors = [(a, b) for a in range(p) for b in range(p)]

    def apply(vector):
        return tuple(sum(action[i][j] * vector[j] for j in range(2)) % p
                     for i in range(2))

    fixed = [v for v in vectors if apply(v) == v]
    image = sorted({tuple((apply(v)[i] - v[i]) % p for i in range(2)) for v in vectors})
    return {
        "p": p, "q": 2, "module": "Z/5 (+) Z/5", "action": action,
        "action_nontrivial": len(fixed) != len(vectors),
        "fixed_count": len(fixed),
        "q_divides_p_minus_one": (p - 1) % 2 == 0,
        "coinvariant_count": len(vectors) // len(image),
        "leaves_torsion_alive": len(vectors) // len(image) > 1,
    }


# --------------------------------------------------------------------------
# the audit of a whole grid
# --------------------------------------------------------------------------

def slot_ledger(rows_by_row, primes):
    """Decide, per (row, prime), whether Lemma 1 forbids ``p``-torsion.

    ``rows_by_row`` is a list of dicts with ``label``, ``order``, ``side`` and the
    three homology vectors, each already in ``[[degree, rank, factors]]`` form (or
    ``None`` when the row was not computed).  A slot is *forbidden* when the prime
    does not divide the order of the group acting, and *allowed* otherwise.  A
    forbidden slot that carries torsion would contradict Lemma 1 plus the
    torsion-freeness of the base complex; an allowed slot that is empty is the
    geometry declining to use a permission.
    """
    ledger = []
    for row in rows_by_row:
        for p in primes:
            forbidden = coprime_to_group(p, row["order"])
            entry = {
                "board": row["board"], "side": row["side"], "subgroup": row["label"],
                "order": row["order"], "prime": p, "forbidden": forbidden,
            }
            for key, field in (("coinvariant", "integral_homology"),
                               ("invariant", "invariant_homology")):
                vector = row.get(field)
                entry[key + "_known"] = vector is not None
                if vector is None:
                    entry[key + "_torsion"] = None
                else:
                    entry[key + "_torsion"] = not p_primary_absent(vector, p)
                    entry[key + "_primes"] = torsion_primes(vector)
            ledger.append(entry)
    return ledger


def summarise_ledger(ledger):
    """Counts over the ledger: forbidden slots, allowed slots, violations, empties."""
    summary = {
        "slots": len(ledger),
        "forbidden_slots": sum(1 for e in ledger if e["forbidden"]),
        "allowed_slots": sum(1 for e in ledger if not e["forbidden"]),
    }
    for key in ("coinvariant", "invariant"):
        found = [e for e in ledger if e[key + "_known"]]
        summary[key + "_known_slots"] = len(found)
        summary[key + "_forbidden_known"] = sum(1 for e in found if e["forbidden"])
        summary[key + "_forbidden_violations"] = sum(
            1 for e in found if e["forbidden"] and e[key + "_torsion"])
        summary[key + "_allowed_known"] = sum(1 for e in found if not e["forbidden"])
        summary[key + "_allowed_nonempty"] = sum(
            1 for e in found if not e["forbidden"] and e[key + "_torsion"])
    return summary
