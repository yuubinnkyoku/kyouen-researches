"""Round 99 audit: is the invariant complex's homology the live quotient ``L``?

K2118 says the coinvariant complex splits as ``C_H = L (+) D`` with ``D`` a complex of
elementary 2-groups, so ``rank H_k(C_H) = rank H_k(L)`` and the odd-primary parts agree.
The invariant complex is ``C^H = Hom_{ZH}(Z, C) = L`` in that notation.  Hence the odd part
of every published invariant-complex row (K2114/K2115) must equal the odd part of ``H_*(L)``
on the same board, side and subgroup.

Two published tables disagree at ``H(3,4)/delta/G`` degree 4: K2115 stores ``Z/30`` (with
5-torsion) and the round 93/97 coinvariant data stores ``[2, 18]`` (with 9-torsion).  Neither
can be reconciled with the other through a 2-group, so one of them is wrong.  This module
computes ``H_*(L)`` from the live blocks alone, by an independent route:

    H_k(L) = ker A_k / im A_(k+1),   A_k : L_k -> L_(k-1),

using round 89's ``kernel_basis``/``solve``/``smith`` on matrices of at most a few columns.
No modulus block, no dead coordinate, no round 93 code.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXPERIMENTS = os.path.dirname(HERE)
for extra in ("w3q-torsion-type-20261211", "w3q-type-obstruction-20261211",
              "w3q-coinvariant-integral-20261211", "w3q-small-complex-order-20261211"):
    sys.path.insert(0, os.path.join(EXPERIMENTS, extra))

import integral as I  # noqa: E402


def live_complex(record):
    """``{k: A_k}`` with ``A_k`` of shape ``live[k-1] x live[k]``.

    The blocks are read through ``chain_matrices``, which owns the storage convention
    (``A[k]`` is a list with one entry per *column*, each entry a ``{row: value}`` dict), and
    then the live-live corner is cut out.  Rows and columns of the full differential are
    live-then-dead (K2118), so the corner is exactly ``A_k``.
    """
    live = record["live_counts"]
    _count, full = I.chain_matrices(record)
    out = {}
    for k in range(len(live)):
        rows = live[k - 1] if k else 0
        out[k] = [[full[k][row][column] for column in range(live[k])] for row in range(rows)]
    return out


def identity(width):
    return [[1 if i == j else 0 for j in range(width)] for i in range(width)]


def homology_free(matrices, live, k):
    """``(invariant factors > 1, free rank)`` of ``ker A_k / im A_(k+1)``.

    The live quotient is small -- at most a few generators per degree on every row -- so
    round 89's plain Smith form is affordable and no patch is needed.  ``solve`` checks
    ``ga @ X == gb`` itself, so a wrong kernel basis cannot pass silently.
    """
    degrees = len(live)
    cols_k = live[k]
    if not cols_k:
        return [], 0
    rows_k = live[k - 1] if k else 0
    kernel = identity(cols_k) if rows_k == 0 else I.kernel_basis(matrices[k])
    kernel_rank = len(kernel[0]) if kernel and kernel[0] else 0
    if kernel_rank == 0:
        return [], 0
    boundaries = matrices[k + 1] if k + 1 < degrees else []
    if not boundaries or not boundaries[0]:
        return [], kernel_rank
    solution = I.solve(kernel, boundaries)
    s, _u, _v = I.smith(solution)
    factors = [value for value in I.diagonal(s) if value > 1]
    return factors, kernel_rank - I.rank_from_smith(s)


def homology_all(record):
    live = record["live_counts"]
    matrices = live_complex(record)
    return [(k,) + homology_free(matrices, live, k) for k in range(len(live))]


def odd_part(factors):
    out = []
    for value in factors:
        odd = value
        while odd % 2 == 0:
            odd //= 2
        if odd > 1:
            out.append(odd)
    return out
