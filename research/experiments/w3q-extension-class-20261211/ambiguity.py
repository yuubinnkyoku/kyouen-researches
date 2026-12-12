"""Round 98 audit: which torsion types are *not* determined by mod-2 data plus the order.

Round 97 published the claim that the three non-elementary degrees are exactly the degrees
where ``(dim H_*(-;F_2), order)`` fails to determine the type.  That is a statement about all
finite abelian groups, not about three computations, and it was asserted rather than checked.
This module checks it.

Two finite abelian groups are indistinguishable to every argument that sees only the order
and the dimension of ``H_*(-;F_2)`` -- which is the number of *even* invariant factors, since
``Z/2^a`` contributes one and an odd factor contributes none -- exactly when there are two
different invariant-factor multisets with the same product and the same number of even
entries.  ``Z/8 + Z/2`` and ``(Z/4)^2`` are the standard pair; ``Z/9`` and ``Z/3 + Z/3``
are a pair too, and that one matters here because two degrees carry odd torsion.

**Invariant factors form a divisibility chain** ``d_1 | d_2 | ... | d_k``.  Ignoring that
condition invents alternatives that are not types: ``[2, 3]`` has product 6 and one even
factor, but it is not a chain, and as a group it *is* ``Z/6``.  The first version of this
module made exactly that mistake and reported five undetermined degrees instead of four.

The enumeration below is exhaustive over chains, via divisors of the order.  Orders in this
programme are at most ``2^17 * 405``, and the enumeration is over factorisations, not over
subgroups.
"""

import json
import os


def divisors(number):
    primes = []
    probe = 2
    while probe * probe <= number:
        while number % probe == 0:
            primes.append(probe)
            number //= probe
        probe += 1
    if number > 1:
        primes.append(number)
    found = {1}
    for prime in primes:
        found = found | {value * prime for value in found}
    return sorted(found)


def chains(number, low=None):
    """All divisibility chains ``d_1 | d_2 | ...`` with product ``number``.

    ``low`` is the previous entry: every later entry must be a multiple of it.  Requiring
    only ``>= low`` would admit ``[2, 3]``, which is not a chain -- as a group it is
    ``Z/6``, not a second type with the same order and the same even-factor count.
    """
    if number == 1:
        return [()]
    out = []
    for factor in divisors(number):
        if factor < 2:
            continue
        if low is not None and (factor < low or factor % low):
            continue
        if factor == number:
            out.append((number,))
            continue
        for tail in chains(number // factor, factor):
            out.append((factor,) + tail)
    return out


def candidates(factors):
    """Every invariant-factor chain with the same order and the same even-factor count."""
    order = 1
    for value in factors:
        order *= value
    even_count = sum(1 for value in factors if value % 2 == 0)
    return [chain for chain in chains(order)
            if sum(1 for value in chain if value % 2 == 0) == even_count]


def determined(factors):
    return len(candidates(factors)) == 1


def two_part(value):
    power = 1
    while value % 2 == 0:
        value //= 2
        power *= 2
    return power


def elementary(factors):
    """Whether the 2-primary part is elementary: no factor has 2-part 4 or more.

    An odd factor has 2-part 1 and contributes nothing to the 2-primary part; the first
    version of this function required every 2-part to be exactly 2 and so counted a bare
    ``Z/9`` as non-elementary.
    """
    return all(two_part(value) <= 2 for value in factors)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    experiments = os.path.dirname(here)
    source = os.path.join(experiments, "w3q-torsion-type-20261211", "output", "types.json")
    with open(source) as handle:
        stored = json.load(handle)
    rows = []
    for row in stored["rows"]:
        for item in row.get("degrees", []):
            factors = [value for value in item["factors"] if value > 1]
            rows.append({"board": row["board"], "side": row["side"],
                         "subgroup": row.get("subgroup"), "degree": item["degree"],
                         "factors": factors, "determined": determined(factors),
                         "elementary": elementary(factors),
                         "alternatives": len(candidates(factors))})
    undetermined = [row for row in rows if not row["determined"]]
    non_elementary = [row for row in rows if not row["elementary"]]
    key = lambda row: (row["board"], row["side"], row["subgroup"], row["degree"])
    payload = {"degrees": len(rows), "undetermined": len(undetermined),
               "non_elementary": len(non_elementary),
               "set_equal": sorted(map(key, undetermined)) == sorted(map(key, non_elementary)),
               "in_both": sorted(map(key, [row for row in undetermined
                                           if not row["elementary"]])),
               "undetermined_only": sorted(map(key, [row for row in undetermined
                                                     if row["elementary"]])),
               "non_elementary_only": sorted(map(key, [row for row in non_elementary
                                                       if row["determined"]])),
               "undetermined_list": undetermined, "rows": rows}
    with open(os.path.join(here, "output", "ambiguity.json"), "w") as handle:
        json.dump(payload, handle, indent=1)
    print(json.dumps({field: payload[field] for field in
                      ("degrees", "undetermined", "non_elementary", "set_equal",
                       "in_both", "undetermined_only", "non_elementary_only")},
                     ensure_ascii=False))
    return payload


if __name__ == "__main__":
    main()
