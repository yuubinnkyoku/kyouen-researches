"""Round 97: the *type* of ``tor H_k(C_H)``, from a window of three degrees.

Round 96 computed the 2-primary **order** on the small complex ``L``.  The type is a
different object, and this module says why it needs its own computation and how cheap that
computation is.

1. **Locality.**  ``H_k = ker d_k / im d_(k+1)`` uses only ``d_k`` and ``d_(k+1)``, so the
   type in one degree never depends on the whole complex.  Round 89 diagonalised whole
   complexes and skipped the two ``H(3,4)`` Sylow-2 rows on a cell budget; a three-degree
   window costs two Smith forms of one differential each.

2. **The modulus cannot be lifted away.**  ``C_H,k = Z^live (+) (Z/2)^dead`` is not free.
   Two wrong ways to make it free, both tried and refuted here:

   * replace ``(Z/2)^dead`` by ``Z^dead``: then ``C_0 = Z/2`` alone gives ``H_0 = Z``
     instead of ``Z/2``.  Control ``test_dead_alone`` fails on that model;
   * thicken to ``T = Cone(M -> Z^n)`` with ``M_k = 0^live (+) 2 Z^dead``.  ``T`` is a
     complex of free groups, but it is *not* quasi-isomorphic to the quotient complex
     ``C = Z^n/M``: for ``A = Z --2--> Z``, ``B = Z --0--> Z``, ``C = B/A`` has
     ``H_0 = Z/2`` while ``Cone`` has ``H_0 = 0``.  The cone computes the derived quotient,
     not the quotient.  The control ``test_cone_is_not_the_quotient`` pins the difference.

   So the modulus engine stays, and what changes is only its linear algebra.

3. **The engine that is fast enough.**  Round 89's ``homology_from`` models the modulus
   exactly (``cycle_lattice`` intersects the kernel with the parity condition, and
   ``solve`` works in that basis) but carries a slow Smith form; its own driver skipped the
   widest rows on a cell budget.  Patching its ``smith`` to round 84's certified
   implementation -- same algorithm, different kernel, checked by ``A = Uinv S Vinv`` at
   every width -- makes the widest degrees a few seconds.  The algorithm is reused, not
   rewritten: it is the one already gated on 90 degrees.

4. **The split formula is false.**  Round 96's sequence ``0 -> coker delta_(k+1) ->
   H_k(C_H) -> ker delta_k -> 0`` invites ``tor_2 H_k = tor_2 ker delta_k (+) (Z/2)^(c_k)``,
   which is always elementary.  On ``W(3,3)/M/Sylow2`` degree 3 every input is elementary --
   ``H_3(L) = (Z/2)^3``, ``delta_3`` kills its 2-torsion (``hit = 0``), ``c_3 = 2`` -- so
   the guess gives ``(Z/2)^5``, and the exact group is ``Z/2 (+) Z/4 (+) Z/4``.  Same
   order, different number of factors, so the extension does not split.  ``(Z/8) (+) Z/2``
   and ``(Z/4)^2`` even share both, which is why no argument that only ever sees
   ``- (x) F_2`` can settle the type.
"""

import contextlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXPERIMENTS = os.path.dirname(HERE)
for extra in ("w3q-type-obstruction-20261211", "w3q-small-complex-order-20261211",
              "w3q-coinvariant-integral-20261211", "w3q-cone-repair-20261211"):
    sys.path.insert(0, os.path.join(EXPERIMENTS, extra))

import integral as I  # noqa: E402
import orders as R  # noqa: E402


KEYS = ("A", "B", "C", "E")


def _fast_smith(matrix, n_cols=None):
    """Round 89's ``smith`` interface over round 84's certified implementation.

    Round 89's convention is ``A = u^(-1) S v^(-1)``, which is what its ``solve`` needs:
    with ``x = v y`` it computes ``A x = u^(-1) S y`` and compares against ``u gb``, so
    ``S y = u gb`` gives ``A x = gb``.  Its ``kernel_basis`` agrees (the kernel is the
    columns ``j >= rank`` of ``v``).  Round 84 certifies ``A = Uinv S Vinv`` with
    ``Vinv = V^(-1)``, so the shim returns ``u = U`` and ``v = V``.  Both transposes were
    wrong on the first attempt, and ``solve`` reports it immediately.
    """
    rows = [list(row) for row in matrix]
    n = len(rows[0]) if rows and rows[0] else (n_cols or 0)
    if not rows or not n:
        # Identities, not empty lists: the caller expects ``u`` of height ``len(rows)`` and
        # ``v`` of width ``n``.  Empty lists happen to work in the one place this is reached,
        # but they are the wrong shape (round 98 audit, defect 6).
        return ([[0] * n for _ in rows],
                [[1 if i == j else 0 for j in range(len(rows))]
                 for i in range(len(rows))],
                [[1 if i == j else 0 for j in range(n)] for i in range(n)])
    diag, u, _uinv, v, _vinv = R.CERTIFY.smith(rows, n)
    s = [[0] * n for _ in rows]
    for i, value in enumerate(diag):
        if i < len(rows) and i < n:
            s[i][i] = value
    return s, u, v


@contextlib.contextmanager
def fast_smith():
    """Round 84's certified Smith form, for the duration of one degree only.

    Patching the imported ``integral`` module globally at import time would replace round
    89's Smith form for *every* user in the same process -- including round 89's own
    ``U M V = S`` reconstruction tests (round 98 audit, defect 5).  A context manager keeps
    the substitution local.
    """
    original = I.smith
    I.smith = _fast_smith
    try:
        yield
    finally:
        I.smith = original


def window(record, k):
    """The degrees ``k`` needs, reindexed from zero, with ``d_k`` and ``d_(k+1)`` in place.

    ``H_k`` reads ``d_k`` (its cycles), ``d_(k+1)`` (its boundaries) and the block split in
    degree ``k-1`` (which rows of ``d_k`` are live).  ``d_(k-1)`` is carried only so the
    window is an honest complex; ``H_k`` never reads it.
    """
    live, dead = record["live_counts"], record["dead_counts"]
    degrees = len(live)
    source = [0, 1] if k == 0 else [k - 1, k, k + 1]
    source = [index for index in source if 0 <= index < degrees]
    out = {"live_counts": [live[i] for i in source],
           "dead_counts": [dead[i] for i in source]}
    for key in KEYS:
        out[key] = {}
        blocks = record.get(key) or {}
        for position, index in enumerate(source):
            if position and index in blocks:
                out[key][position] = blocks[index]
    return out


def homology_degree(count, diffs, live, dead, k):
    """``(factors, free rank)`` of ``H_k`` from the full matrices, one degree at a time.

    Round 89's ``homology_from`` restricted to a single degree, with one edge case added:
    when the cycle lattice has no generators, ``solve`` is asked to reproduce a nonzero
    number of rows from an empty product and raises ``reconstruction mismatch``.  The cycle
    lattice is then zero, so ``H_k = 0``.  That case never arose on round 89's rows.
    """
    above = live[k - 1] if k else 0
    with fast_smith():
        ga = I.cycle_lattice(diffs[k], above, count[k])
        width = len(ga[0]) if ga and ga[0] is not None else 0
        if not ga or width == 0:
            return [], 0
        generators = []
        for j in range(dead[k]):
            column = [0] * count[k]
            column[live[k] + j] = 2
            generators.append(column)
        if k + 1 < len(count):
            for column in I.columns(diffs[k + 1]):
                generators.append(list(column))
        gb = I.transpose(generators) if generators else I.zero(count[k], 0)
        x = I.solve(ga, gb)
        s, _u, _v = I.smith(x)
    factors = [value for value in I.diagonal(s) if value > 1]
    return factors, width - I.rank_from_smith(s)


def degree_type(record, k):
    """``(invariant factors > 1, free rank)`` of ``H_k(C_H)``, exactly.

    The full type, odd-primary parts included: they fall out of the same Smith form, and
    round 96's formula says nothing about them.
    """
    live, dead = record["live_counts"], record["dead_counts"]
    if not live[k] and not dead[k]:
        return [], 0
    sliced = window(record, k)
    count, diffs = I.chain_matrices(sliced)
    position = 0 if k == 0 else 1
    return homology_degree(count, diffs, sliced["live_counts"], sliced["dead_counts"],
                           position)


def all_types(record):
    degrees = len(record["live_counts"])
    return [(k,) + degree_type(record, k) for k in range(degrees)]


def two_part(factors):
    """The 2-primary invariant factors of a torsion type, in the order given."""
    out = []
    for value in factors:
        power = 1
        while value % 2 == 0:
            value //= 2
            power *= 2
        if power > 1:
            out.append(power)
    return out


def elementary(factors):
    """Whether every factor is exactly 2, i.e. whether the type is invisible to mod 2."""
    return all(value == 2 for value in factors)


def shadow(factors):
    """``(number of factors, exponent sum)`` -- what a rank-and-order argument can see.

    ``Z/8 (+) Z/2`` and ``(Z/4)^2`` share ``(2, 4)``, so this is an upper bound on what any
    reduction-mod-2 argument can determine, and not enough to fix the type.
    """
    return len(factors), sum(value.bit_length() - 1 for value in factors)


def odd_multiplicities(factors):
    """``{odd prime: number of invariant factors divisible by it}``."""
    counts = {}
    for value in factors:
        probe = value
        while probe % 2 == 0:
            probe //= 2
        divisor = 3
        while divisor * divisor <= probe:
            if probe % divisor == 0:
                counts[divisor] = counts.get(divisor, 0) + 1
                while probe % divisor == 0:
                    probe //= divisor
            divisor += 2
        if probe > 1:
            counts[probe] = counts.get(probe, 0) + 1
    return counts


def type_summary(factors):
    """Whether the type is elementary, its shadow, and whether an odd prime repeats."""
    counts = odd_multiplicities(factors)
    return {"elementary": elementary(factors), "shadow": list(shadow(factors)),
            "repeated_odd": any(count > 1 for count in counts.values())}
