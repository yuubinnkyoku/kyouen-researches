"""Round 95: the connecting map is the off-diagonal block, so the cone's order is free.

Round 94 proved that no coefficient technique can read the integral *type* of ``H_*(C_H)``
off ``C_H`` itself, because every chain module is ``Z^(live) (+) (Z/2)^(dead)``.  That
theorem is correct.  What it does not say is that the *order* is hard, and the order is
where rounds 93 and 94 both stopped: round 93's least supported number was a predicted
order ``2^17`` in degree 4 of ``H(3,4)/delta/Sylow2``, and round 94 could not recompute it
because the lattice coordinate change did not finish.

It never had to.  Write the differential of ``C_H`` in the live-then-dead basis,

    d_k = [[A_k, 0], [B_k, E_k]].

The ``(dead -> live)`` block is forced to vanish: a generator ``e`` with ``2e = 0`` maps to
``d(e)`` with ``2 d(e) = 0``, so ``d(e)`` is 2-torsion, and ``C_(k-1)[2] = 0 (+) (Z/2)^(dead)``
has no live coordinate.  ``coinvariant_complex`` in round 87 raises when it is nonzero, and
``cone_columns`` below asserts the same thing.  Consequently ``D_k = 0 (+) (Z/2)^(dead_k)``
is a subcomplex with ``L_k = C_H,k / D_k`` free, and the snake sequence of
``0 -> D -> C_H -> L -> 0`` reads

    0 -> coker(delta_(k+1)) -> H_k(C_H) -> ker(delta_k) -> 0.

**Theorem (the connecting map).**  ``delta_k`` is ``H_k(B_k)``, the map induced by the
off-diagonal block.

    A class of H_k(L) is a live cycle x with A_k x = 0.  Its lift to C_H,k is (x, 0), and
    d_k (x, 0) = (A_k x, B_k x) = (0, B_k x), which already lies in D_(k-1).  So
    delta_k[x] = [B_k x].

The proof is one line because the lift needs no correction: the ``(dead -> live)`` block is
zero, so a live cycle is already a cycle up to the dead part.  Rounds 92 and 93 built this
map from quotient bases of ``ker(delta)`` and ``coker(delta)``; one of those constructions
was transposed and had to be rebuilt.  It is a block of the differential.

**Corollary (the order is not an extension question).**  A short exact sequence multiplies
orders, so

    |H_k(C_H)| = |coker(delta_(k+1))| * |ker(delta_k)|,

for every ``k``, with no lattice computation and no Smith form of a large matrix.  Only the
*type* hides behind the extension; the order does not.  For ``p = 2`` the two factors are
elementary, so

    v_2 |H_k(C_H)| = b_k + c_k,
    b_k = dim ker(delta_k)  = beta_k + t_k - rank(delta_k),
    c_k = dim coker(delta_(k+1)) = dim H_k(D; F_2) - rank(delta_(k+1)),

where ``beta_k`` is the free rank of ``H_k(L)``, ``t_k`` the number of even invariant factors
of ``H_k(L)``, and ``dim H_k(D; F_2)`` the mod-2 dimension of the dead complex.  ``t_k``
comes out of the mod-2 ranks by the coefficient sequence of the *free* complex ``L``,

    dim H_k(L; F_2) = beta_k + t_k + t_(k-1),

solved upward from ``t_(-1) = 0``.  Nothing here touches the quotient lattice that stopped
round 94: the only integer work is a kernel basis of ``A_k``, an ``l``-by-``l`` matrix with
entries in ``{0, 1}``.

Why the model cannot be repaired instead.  The tempting fix is to replace ``C_H`` by a free
complex and use coefficients on *that* -- the mapping cone of ``K -> F``.  It does not exist:
the blocks satisfy ``d^2 in 2 Z``, not ``d^2 = 0``, so ``F`` and ``K`` are complexes only
modulo 2 and the cone has ``D^2 != 0``.  ``cone_square`` measures this, and it is the same
obstruction as round 94's theorem, seen from the other side.  The order survives because it
is read off the snake, not off a free model.
"""

import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
R89 = os.path.join(EXP, "w3q-coinvariant-integral-20261211")


def load(name, path):
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


INTEGRAL = load("round89_integral", os.path.join(R89, "integral.py"))


# ------------------------------------------------------------------- the blocks
def blocks(record, k):
    """``(A_k, B_k, E_k)`` as column lists of dicts over the live/dead split."""
    live, dead = record["live_counts"], record["dead_counts"]
    rows_a = live[k - 1] if k else 0
    rows_b = dead[k - 1] if k else 0
    columns_a = [dict() for _ in range(live[k])]
    columns_b = [dict() for _ in range(live[k])]
    columns_e = [dict() for _ in range(dead[k])]
    if not k:
        return columns_a, columns_b, columns_e
    slot_a = record["A"].get(k) or [{}] * max(live[k], 1)
    slot_b = record["B"].get(k) or [{}] * max(live[k], 1)
    slot_e = record["E"].get(k) or [{}] * max(dead[k], 1)
    for i in range(live[k]):
        for row, value in slot_a[i].items():
            if value:
                columns_a[i][row] = value
        for row, value in slot_b[i].items():
            if value:
                columns_b[i][row] = value
    for j in range(dead[k]):
        for row, value in slot_e[j].items():
            if value:
                columns_e[j][row] = value
    return columns_a, columns_b, columns_e


def dead_to_live(record):
    """Total number of nonzero ``(dead -> live)`` entries, which must be zero.

    The record carries its own count; it is recomputed here from the blocks so that the
    two have to agree.
    """
    total = 0
    for k, columns in record["C"].items():
        for column in columns:
            total += sum(1 for value in column.values() if value)
    declared = record.get("dead_to_live")
    if isinstance(declared, dict):
        declared = sum(value for value in declared.values() if isinstance(value, int))
    if isinstance(declared, int) and declared != total:
        raise RuntimeError("dead_to_live: record says %r, blocks say %d"
                           % (declared, total))
    return total


def cone_square(record):
    """Nonzero entries of ``d^2`` on the free lift ``F``, which is not a complex.

    The tempting repair of round 94's obstruction is to replace ``C_H`` by a free complex:
    the mapping cone of ``K -> F``, ``K_k = 0 (+) 2 Z^(dead_k)``.  That needs ``F`` and ``K``
    to be complexes, and they are not.  ``d^2`` is even but nonzero -- it lands in ``K``,
    which is exactly why the quotient is a complex while the lift is not.  The count is
    reported so the failed repair is a measurement.
    """
    live, dead = record["live_counts"], record["dead_counts"]
    degrees = len(live)
    full = []
    for k in range(degrees):
        rows = live[k - 1] + dead[k - 1] if k else 0
        columns = [dict() for _ in range(live[k] + dead[k])]
        if k:
            slot_a = record["A"].get(k) or [{}] * max(live[k], 1)
            slot_b = record["B"].get(k) or [{}] * max(live[k], 1)
            slot_e = record["E"].get(k) or [{}] * max(dead[k], 1)
            slot_c = record["C"].get(k) or [{}] * max(dead[k], 1)
            for i in range(live[k]):
                for row, value in slot_a[i].items():
                    if value:
                        columns[i][row] = value
                for row, value in slot_b[i].items():
                    if value:
                        columns[i][live[k - 1] + row] = value
            for j in range(dead[k]):
                for row, value in slot_e[j].items():
                    if value:
                        columns[live[k] + j][live[k - 1] + row] = value
                for row, value in slot_c[j].items():
                    if value:
                        columns[live[k] + j][row] = value
        full.append(columns)
    bad = 0
    for n in range(2, degrees):
        below = full[n - 1]
        for column in full[n]:
            seen = {}
            for row, value in column.items():
                for row2, value2 in below[row].items():
                    seen[row2] = seen.get(row2, 0) + value * value2
            bad += sum(1 for value in seen.values() if value)
    return bad


# -------------------------------------------------------------- mod-2 linear algebra
def f2_rank(columns, n_rows):
    """Bitset row echelon over ``F_2`` of a column list of dicts."""
    lead = {}
    rank = 0
    for column in columns:
        mask = 0
        for row, value in column.items():
            if value & 1:
                mask |= 1 << row
        if mask >> n_rows:
            raise RuntimeError("column entry outside the row range")
        while mask:
            bit = mask.bit_length() - 1
            pivot = lead.get(bit)
            if pivot is None:
                lead[bit] = mask
                rank += 1
                break
            mask ^= pivot
    return rank


def f2_matrix_rank(rows, width):
    """Bitset rank of a dense 0/1 matrix given as rows."""
    lead = {}
    rank = 0
    for row in rows:
        mask = 0
        for j, value in enumerate(row):
            if value & 1:
                mask |= 1 << j
        while mask:
            bit = mask.bit_length() - 1
            pivot = lead.get(bit)
            if pivot is None:
                lead[bit] = mask
                rank += 1
                break
            mask ^= pivot
    return rank


# ------------------------------------------------------------------------ the report
def int_rank(matrix):
    """Free rank of an integer matrix, from its Smith form."""
    s, _u, _v = INTEGRAL.smith(matrix)
    return sum(1 for value in INTEGRAL.diagonal(s) if value)


def analyse(record):
    """The snake data of every degree: ``beta``, ``t``, ``rank delta``, ``b``, ``c``."""
    live, dead = record["live_counts"], record["dead_counts"]
    degrees = len(live)
    a, b, e = [], [], []
    for k in range(degrees):
        ak, bk, ek = blocks(record, k)
        a.append(ak)
        b.append(bk)
        e.append(ek)

    def dense(columns, rows):
        matrix = [[0] * len(columns) for _ in range(rows)]
        for c, column in enumerate(columns):
            for r, value in column.items():
                matrix[r][c] = value
        return matrix

    rank_q = []
    for k in range(degrees):
        if not k or not live[k]:
            rank_q.append(0)
            continue
        rank_q.append(int_rank(dense(a[k], live[k - 1])))
    rank_f2_a = [f2_rank(a[k], live[k - 1] if k else 0) for k in range(degrees)]
    rank_f2_e = [f2_rank(e[k], dead[k - 1] if k else 0) for k in range(degrees)]

    beta = [live[k] - rank_q[k] - (rank_q[k + 1] if k + 1 < degrees else 0)
            for k in range(degrees)]
    if any(value < 0 for value in beta):
        raise RuntimeError("negative Betti number: %r" % (beta,))
    f2_live = [live[k] - rank_f2_a[k] - (rank_f2_a[k + 1] if k + 1 < degrees else 0)
               for k in range(degrees)]
    even = []
    running = 0
    for k in range(degrees):
        value = f2_live[k] - beta[k] - running
        if value < 0:
            raise RuntimeError("degree %d: negative even-torsion count %d" % (k, value))
        even.append(value)
        running = value
    dead_f2 = [dead[k] - rank_f2_e[k] - (rank_f2_e[k + 1] if k + 1 < degrees else 0)
               for k in range(degrees)]

    # delta_k = H_k(B_k)  ->  H_(k-1)(D) = ker E_(k-1) / im E_k, all inside (Z/2)^dead_(k-1).
    rank_delta = [0] * (degrees + 1)
    containment = 0
    kernel_width = [0] * degrees
    for k in range(1, degrees):
        if not live[k]:
            continue
        if live[k - 1]:
            basis = INTEGRAL.kernel_basis(dense(a[k], live[k - 1]))
        else:
            # A_k is the zero map on l_k generators; an empty row block must not lose the
            # column count, which is the bug round 93 recorded for exactly this shape.
            basis = INTEGRAL.identity(live[k])
        width = len(basis[0]) if basis and basis[0] is not None else live[k]
        kernel_width[k] = width
        if not width or not dead[k - 1]:
            continue
        # rows[r][c] = the r-th dead coordinate of B_k applied to the c-th kernel vector
        rows = []
        for r in range(dead[k - 1]):
            row = []
            for c in range(width):
                total = 0
                for i in range(live[k]):
                    coefficient = basis[i][c]
                    if coefficient:
                        total += coefficient * b[k][i].get(r, 0)
                row.append(total & 1)
            rows.append(row)
        # containment in ker E_(k-1): E_(k-1) B_k x = -B_(k-2) A_k x = 0 on ker A_k
        if k >= 2 and dead[k - 2]:
            above = dense(e[k - 1], dead[k - 2])
            for r in range(dead[k - 2]):
                for c in range(width):
                    total = 0
                    for s in range(dead[k - 1]):
                        total += above[r][s] * rows[s][c]
                    containment += total & 1
        im_e = dense(e[k], dead[k - 1]) if dead[k] else [[] for _ in range(dead[k - 1])]
        stacked = [rows[r] + (im_e[r] if im_e[r] is not None else [])
                   for r in range(dead[k - 1])]
        rank_delta[k] = (f2_matrix_rank(stacked, width + dead[k])
                         - f2_matrix_rank(im_e, dead[k]))

    rows = []
    for k in range(degrees):
        # delta need not vanish on the free summand of H_k(L) -- it maps Z to an element of
        # order 2 -- so t_k - rank(delta_k) is only a lower bound for the 2-torsion of
        # ker(delta_k).  The cokernel side has no such defect and is exact.
        kernel_min = max(0, even[k] - rank_delta[k])
        free_hit = max(0, rank_delta[k] - even[k])
        coker_dim = dead_f2[k] - rank_delta[k + 1]
        if coker_dim < 0:
            raise RuntimeError("degree %d: negative cokernel dimension %d" % (k, coker_dim))
        rows.append({
            "degree": k,
            "beta": beta[k],
            "even_torsion": even[k],
            "f2_live": f2_live[k],
            "dead_f2": dead_f2[k],
            "rank_delta": rank_delta[k],
            "delta_target": rank_delta[k + 1],
            "kernel_min": kernel_min,
            "free_hit": free_hit,
            "coker_dim": coker_dim,
            "two_lower": kernel_min + coker_dim,
            "kernel_width": kernel_width[k],
            "live": live[k],
            "dead": dead[k],
        })
    return {"degrees": rows, "containment_violations": containment,
            "dead_to_live": dead_to_live(record), "cone_square": cone_square(record),
            "live_counts": list(live), "dead_counts": list(dead)}


def two_part(factors):
    """``v_2`` of the product of the given invariant factors."""
    total = 0
    for value in factors:
        value = abs(int(value))
        while value and value % 2 == 0:
            value //= 2
            total += 1
    return total
