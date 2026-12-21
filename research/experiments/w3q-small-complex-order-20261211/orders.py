"""Round 96: the 2-primary order of ``H_*(C_H)`` read off the *small* complex ``L``.

``C_H`` has ``C_H,k = Z^live (+) (Z/2)^dead`` and, in the live-then-dead basis,

    d_k = [[A_k, 0], [B_k, E_k]],

where the ``(dead -> live)`` block vanishes (round 95).  So ``D_k = 0 (+) (Z/2)^dead_k``
is a subcomplex, ``L_k = Z^live_k`` is free, ``0 -> D -> C_H -> L -> 0`` is exact, and the
snake's connecting map is ``delta_k = H_k(B_k)``.

``L`` is the small complex: its matrices are at most a few hundred wide, while the
coinvariant complex itself has thousands of generators.  Everything below lives on ``L``
and on ``D``.

Because ``H_(k-1)(D)`` is an F_2-vector space, ``delta_k`` kills ``2 H_k(L)``, so
``ker(delta_k)`` contains ``2 H_k(L)`` and

    v_2 |tor ker delta_k| = Omega_k - r_k,
    Omega_k = v_2 |tor H_k(L)|,        (the exponent *sum*, not the factor count)
    r_k     = dim delta_k(T_k),        T_k = the torsion subgroup of H_k(L).

The short exact sequence ``0 -> coker delta_(k+1) -> H_k(C_H) -> ker delta_k -> 0``
multiplies orders, and ``coker delta_(k+1)`` is a quotient of the elementary group
``H_k(D)``, so with ``c_k = dim H_k(D;F_2) - rank delta_(k+1)``:

    v_2 |tor H_k(C_H)| = (Omega_k - r_k) + c_k.

Round 95's corollary used the *number* ``t_k`` of even invariant factors in place of
``Omega_k``.  The two agree exactly when the 2-part of ``H_k(L)`` is elementary, which is
round 94's hypothesis; when an invariant factor is at least 4 they differ by
``Omega_k - t_k``, the exponent excess.
"""

import importlib.util
import os
import sys


def load(name, path):
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


HERE = os.path.dirname(os.path.abspath(__file__))
EXPERIMENTS = os.path.dirname(HERE)
CERTIFY = load("certify96",
               os.path.join(EXPERIMENTS, "w3q-cone-repair-20261211", "certify.py"))


def two_valuation(value):
    if value == 0:
        raise ValueError("infinite 2-valuation")
    exponent = 0
    while value % 2 == 0:
        value //= 2
        exponent += 1
    return exponent


def dense(slot, rows, cols):
    """A dense ``rows x cols`` block from a sparse column list.

    A zero-row block keeps its column count: the caller passes the true width, which is
    the defect round 93 hit when a block with no rows lost its columns.
    """
    matrix = [[0] * cols for _ in range(rows)]
    if not slot:
        return matrix
    for column in range(min(cols, len(slot))):
        for row, value in slot[column].items():
            if value:
                matrix[row][column] = value
    return matrix


def matmul(left, right):
    if not left or not right:
        return []
    cols = len(right[0])
    out = [[0] * cols for _ in range(len(left))]
    for i, row in enumerate(left):
        acc = out[i]
        for t, value in enumerate(row):
            if not value:
                continue
            other = right[t]
            for j in range(cols):
                if other[j]:
                    acc[j] += value * other[j]
    return out


def matvec(matrix, vector):
    return [sum(row[j] * vector[j] for j in range(len(vector))) for row in matrix]


def f2_rank(vectors):
    """Rank over F_2 of integer vectors of a common length, reduced mod 2.

    The caller is responsible for the lengths: vectors in one call must index the same
    space, which is why the two sides of a block are transposed apart (``E_k`` maps
    ``dead_k`` to ``dead_(k-1)``, so its *columns* are the vectors of its image).
    """
    pivots = {}
    for vector in vectors:
        bits = 0
        for index in range(len(vector)):
            if vector[index] & 1:
                bits |= 1 << index
        while bits:
            top = bits.bit_length() - 1
            if top in pivots:
                bits ^= pivots[top]
            else:
                pivots[top] = bits
                break
    return len(pivots)


def blocks(record, k):
    """``(A_k, B_k, E_k)`` as dense integer matrices over the live/dead split."""
    live, dead = record["live_counts"], record["dead_counts"]
    rows_live = live[k - 1] if k else 0
    rows_dead = dead[k - 1] if k else 0
    a = dense(record["A"].get(k), rows_live, live[k])
    b = dense(record["B"].get(k), rows_dead, live[k])
    e = dense(record["E"].get(k), rows_dead, dead[k])
    return a, b, e


def lattice_data(record, k):
    """Smith data of ``H_k(L) = ker A_k / im A_(k+1)`` and ``delta_k`` on its generators.

    ``generators[i]`` is the i-th generator of ``H_k(L)`` and has order ``diag[i]``;
    ``diag`` is padded with zeros to the full number of generators, so a zero entry means
    an infinite cyclic summand.  ``delta_vectors[i]`` is ``B_k`` applied to ``generators[i]``
    reduced mod 2, i.e. the class of ``delta_k`` in the dead coordinates.
    """
    live = record["live_counts"]
    degrees = len(live)
    a, b, _e = blocks(record, k)
    width = live[k]
    rows = live[k - 1] if k else 0
    checked = CERTIFY.smith_checked(a, width)
    rank_a = checked["rank"]
    vinv, v = checked["Vinv"], checked["V"]
    basis = [[v[r][j] for r in range(width)] for j in range(rank_a, width)]
    kernel_rank = width - rank_a
    if k + 1 < degrees:
        a_next = dense(record["A"].get(k + 1), live[k], live[k + 1])
    else:
        a_next = [[] for _ in range(width)]
    columns = len(a_next[0]) if a_next and a_next[0] else 0
    if not kernel_rank:
        return {"beta": 0, "omega": 0, "factors": [], "diag": [],
                "generators": [], "delta_vectors": [], "rank": rank_a}
    # Coordinates of a vector in the basis {V[:, j]}_{j >= rank_a} are the last
    # kernel_rank *rows* of Vinv, not its last columns.  Round 96 shipped the transposed
    # slice; it was masked because in every rebuilt degree either rank_a = 0, the kernel
    # was zero, or A_(k+1) was zero (round 97 audit, defect 1).
    tail = vinv[rank_a:]
    coords = [[0] * columns for _ in range(kernel_rank)] if not columns else \
        [row[:columns] for row in matmul(tail, a_next)]
    if columns:
        inner = CERTIFY.smith_checked(coords, columns)
        diag = list(inner["diag"])
        uinv = inner["Uinv"]
    else:
        diag = []
        uinv = [[1 if i == j else 0 for j in range(kernel_rank)]
                for i in range(kernel_rank)]
    diag = diag + [0] * (kernel_rank - len(diag))
    generators = []
    for i in range(kernel_rank):
        coordinate = [uinv[r][i] for r in range(kernel_rank)]
        # The basis vectors are the *rows* of ``basis``, so the combination is
        # sum_t coordinate[t] * basis[t], a length-``width`` vector.  ``matvec(basis,
        # coordinate)`` is the transpose of that and returns length ``kernel_rank``; it was
        # wrong whenever kernel_rank != width, and ``matvec`` then truncated silently when
        # the bad vector was fed to ``B_k``.  Round 98 audit, defect 1.
        generator = [sum(coordinate[t] * basis[t][r] for t in range(kernel_rank))
                     for r in range(width)]
        if matvec(a, generator) != [0] * rows:
            raise ArithmeticError("degree %d: generator %d is not a cycle" % (k, i))
        generators.append(generator)
    delta_vectors = [[value & 1 for value in matvec(b, generator)]
                     for generator in generators]
    torsion = [value for value in diag if value > 1]
    return {"beta": sum(1 for value in diag if value == 0), "omega":
            sum(two_valuation(value) for value in torsion), "factors": torsion,
            "diag": diag, "generators": generators, "delta_vectors": delta_vectors,
            "rank": rank_a}


def transpose(matrix):
    if not matrix:
        return []
    return [list(column) for column in zip(*matrix)]


def dead_betti(record, k):
    """``dim H_k(D;F_2)`` for the elementary complex ``D = (Z/2)^dead``."""
    dead = record["dead_counts"]
    degrees = len(dead)
    _a, _b, e = blocks(record, k)
    e_next = blocks(record, k + 1)[2] if k + 1 < degrees else [
        [] for _ in range(dead[k])]
    return dead[k] - f2_rank(transpose(e)) - f2_rank(transpose(e_next))


def analyse(record):
    """Per degree: ``omega``, ``r``, ``rank delta``, ``c`` and the predicted 2-valuation."""
    live, dead = record["live_counts"], record["dead_counts"]
    degrees = len(live)
    data = [lattice_data(record, k) for k in range(degrees)]
    rank_delta = [0] * (degrees + 1)
    torsion_hit = [0] * (degrees + 1)
    for k in range(1, degrees):
        if not dead[k - 1]:
            continue
        _a, _b, image_e = blocks(record, k)
        # im E_k lives in (Z/2)^dead_(k-1): its columns are the vectors of its image.
        image = transpose(image_e)
        base = f2_rank(image)
        rank_delta[k] = f2_rank(image + data[k]["delta_vectors"]) - base
        hit = [data[k]["delta_vectors"][i]
               for i, order in enumerate(data[k]["diag"]) if order > 1]
        torsion_hit[k] = f2_rank(image + hit) - base
    rows = []
    for k in range(degrees):
        coker = dead_betti(record, k) - rank_delta[k + 1]
        if coker < 0:
            raise RuntimeError("degree %d: negative cokernel dimension %d" % (k, coker))
        prediction = data[k]["omega"] - torsion_hit[k] + coker
        if prediction < 0:
            raise RuntimeError("degree %d: negative prediction %d" % (k, prediction))
        rows.append({
            "degree": k,
            "live": live[k],
            "dead": dead[k],
            "beta": data[k]["beta"],
            "omega": data[k]["omega"],
            # Count *even* factors, not all of them: t_k = dim T_k/2T_k is defined by the
            # 2-part, and a Z/9 factor has no 2-part (round 97 audit, defect 6).
            "even_factors": sum(1 for value in data[k]["factors"] if value % 2 == 0),
            "exponent_excess": data[k]["omega"] - sum(
                1 for value in data[k]["factors"] if value % 2 == 0),
            "factors": data[k]["factors"],
            "rank_delta": rank_delta[k],
            "r": torsion_hit[k],
            "dead_f2": dead_betti(record, k),
            "coker_dim": coker,
            "predicted": prediction,
        })
    return {"degrees": rows, "live_counts": list(live), "dead_counts": list(dead)}
