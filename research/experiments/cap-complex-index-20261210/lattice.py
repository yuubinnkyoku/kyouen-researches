"""Sparse linear algebra mod p, and the index of an integral cohomology class.

The object of interest is an integral 2-cocycle ``z`` on a finite simplicial
complex ``X`` with ``H^2(X;Z) = Z`` and no torsion, so ``[z] = k * a`` for a
primitive ``a`` and an integer ``k`` -- the *index* of ``z``.  Equivalently

    k = gcd { <z, S> : S a 2-cycle },

or, in cohomological form,

    k = max { m : z = delta(b) + m w  for some integral b, w }.

Both descriptions are used here.  ``index_valuation`` computes the largest
``e`` with ``p^e | k`` by p-adic lifting: if ``z - delta(b) = p^e w`` then
``p^{e+1} | k`` exactly when ``w`` is a coboundary mod p, which is one sparse
solve of ``delta(b') = w (mod p)``.  When the solve fails, the solver returns a
*witness*: a cochain ``y`` with ``y^T delta = 0 (mod p)`` and
``<y, w> != 0 (mod p)``.

``y`` is a 2-cycle only *mod p*, so it does **not** give the integral identity
``<y, z> = p^e <y, w>`` for ``e >= 1``: ``<y, delta(b)>`` is divisible by ``p``
but not by ``p^e``.  What the witness does establish is the mod-p statement,
and that is exactly enough: ``w`` is not a coboundary over ``F_p``, so
``[z] = p^e [w]`` with ``[w] != 0`` and ``v_p(k) = e`` exactly.  (At ``e = 0``,
where ``b = 0``, the two readings coincide and the witness is an integral
certificate as well.)

The lift itself is checked by ``exact_check``: ``z - delta(b) = p^e residual``
as an integer identity over every entry.  The witness is only used to *find*
where the ladder stops.

Calibration is mandatory and lives in the caller: ``Z/p`` elimination is
checked against dense fraction-free elimination, the lift is checked against
complexes whose index is known by hand (a torus generator has index 1, three
times it 3, four times it 4), and a cochain on ``partial Delta^4`` -- where
``H^2 = 0`` -- must be reported *exact*, not as an index.
"""

from __future__ import annotations


class Inconsistent(Exception):
    """The linear system has no solution; ``witness`` certifies it."""

    def __init__(self, witness):
        super().__init__("inconsistent")
        self.witness = witness


def _reduce(row, pivots, p):
    """Reduce ``row`` (dict col -> coeff) by the pivot table; return the reduced row.

    Pivot columns are swept in increasing order: a pivot row has no entry below
    its own pivot column, so eliminating in that order never undoes an earlier
    elimination.
    """
    row = {c: v % p for c, v in row.items() if v % p}
    for col in sorted(c for c in pivots if c != -1):
        factor = row.get(col, 0)
        if not factor:
            continue
        for c, v in pivots[col].items():
            nv = (row.get(c, 0) - factor * v) % p
            if nv:
                row[c] = nv
            elif c in row:
                del row[c]
    return row


def eliminate(rows, p, ncols=None):
    """Row-reduce sparse rows (list of dict) over F_p.

    Column ``-1`` holds the right-hand side when the caller appended one; a row
    that reduces to a nonzero entry there is inconsistent, signalled by the
    marker pivot ``pivots[-1]``.

    Returns ``(pivots, zero_rows)``.
    """
    pivots = {}
    zero_rows = []
    for i, row in enumerate(rows):
        red = _reduce(row, pivots, p)
        cols = [c for c in red if c != -1]
        if cols:
            col = min(cols)
            inv = 1 if p == 2 else pow(red[col], p - 2, p)
            if inv != 1:
                red = {c: (v * inv) % p for c, v in red.items()}
            pivots[col] = red
        else:
            zero_rows.append(i)
            if red.get(-1, 0) % p:
                pivots[-1] = {-1: 1}
    return pivots, zero_rows


def back_substitute(pivots, p):
    """Solve the reduced system, free columns set to zero.

    A pivot row's leading column is its smallest column, so every other column
    it mentions is a later pivot: processing the pivots in decreasing column
    order makes back-substitution exact.
    """
    sol = {}
    for col in sorted((c for c in pivots if c != -1), reverse=True):
        row = pivots[col]
        total = row.get(-1, 0)
        for c, v in row.items():
            if c == col or c == -1:
                continue
            total -= v * sol.get(c, 0)
        sol[col] = total % p
    return sol


def solve(rows, rhs, p, ncols):
    """Solve ``A x = rhs (mod p)``.

    Returns a solution as a dict ``col -> value``.  Raises :class:`Inconsistent`
    with a witness ``y`` (a list of coefficients over the rows, with
    ``y^T A = 0`` and ``y^T rhs != 0``) when there is none.

    The witness is built by solving the augmented adjoint system
    ``A^T y = 0``, ``rhs^T y = 1``, which is consistent exactly when the primal
    system is not (Fredholm alternative over a field).
    """
    aug = []
    for row, r in zip(rows, rhs):
        nr = {c: v % p for c, v in row.items() if v % p}
        nr[-1] = r % p
        aug.append(nr)
    pivots, _ = eliminate(aug, p)
    if -1 in pivots:
        # A pivot in the rhs column: the system is inconsistent.
        raise Inconsistent(_witness(rows, rhs, p, ncols))
    return back_substitute(pivots, p)


def _witness(rows, rhs, p, ncols):
    """A 2-cycle ``y`` with ``y^T A = 0`` and ``<y, rhs> != 0 (mod p)``.

    ``y`` is indexed by the rows of ``A``.  Solved as ``A^T y = 0`` plus the
    single equation ``<rhs, y> = 1``; the result is verified before it is
    returned, so a caller may treat the returned witness as certified data.
    """
    nrows = len(rows)
    trows = [dict() for _ in range(ncols)]
    for i, row in enumerate(rows):
        for col, v in row.items():
            trows[col][i] = v % p
    trows.append({i: rhs[i] % p for i in range(nrows) if rhs[i] % p})
    # Solve A^T y = 0, <rhs,y> = 1 by eliminating with the extra equation.
    aug = []
    for j, row in enumerate(trows):
        nr = dict(row)
        nr[-1] = 1 if j == ncols else 0
        aug.append(nr)
    pivots, _ = eliminate(aug, p)
    if -1 in pivots:
        raise AssertionError(
            "no witness although the primal system was reported inconsistent"
        )
    sol = back_substitute(pivots, p)
    y = [sol.get(i, 0) for i in range(nrows)]
    verify_witness(rows, rhs, y, p)
    return y


def verify_witness(rows, rhs, y, p):
    """Exact check: ``y^T A = 0`` and ``<y, rhs> != 0`` mod ``p``."""
    ncols = 0
    for row in rows:
        for col in row:
            ncols = max(ncols, col + 1)
    acc = [0] * ncols
    for i, row in enumerate(rows):
        if y[i]:
            yi = y[i] % p
            for col, v in row.items():
                acc[col] = (acc[col] + yi * v) % p
    bad = [c for c, v in enumerate(acc) if v % p]
    assert not bad, ("witness is not a cycle", bad[:5])
    total = sum(y[i] * rhs[i] for i in range(len(rows))) % p
    assert total % p, "witness does not detect the inconsistency"
    return True


def delta_rows(faces_high, faces_low, degree):
    """``delta_degree`` as a matrix: rows indexed by ``faces_high``.

    ``degree`` is the degree of the *source* cochains, so the entries are the
    signed incidence ``(-1)^j`` of a ``degree+1``-face over its ``degree``-faces.
    """
    index = {f: i for i, f in enumerate(faces_low)}
    rows = []
    for face in faces_high:
        row = {}
        for j in range(degree + 2):
            sub = face[:j] + face[j + 1:]
            row[index[sub]] = row.get(index[sub], 0) + (-1) ** j
        rows.append({c: v for c, v in row.items() if v})
    return rows


def apply_rows(rows, vec):
    """``A vec`` for a sparse matrix and a dense vector given as a dict."""
    out = []
    for row in rows:
        out.append(sum(v * vec.get(c, 0) for c, v in row.items()))
    return out


def index_valuation(z, rows, p, bound, max_e=8):
    """Largest ``e <= max_e`` with ``p^e | k``, with certificates both ways.

    ``z`` is the integral cocycle as a dense list indexed like ``rows``' rows
    (that is, ``z`` is a cochain on the same faces the matrix maps to).
    ``bound`` is the a-priori upper bound on the index (``k | bound``), used
    only to stop early.

    Returns a dict with ``e``, the lift ``b`` (so that ``z - delta(b) = p^e w``
    exactly), the residual ``w``, and -- when the lift failed -- a 2-cycle
    ``y`` with ``<y, z>`` not divisible by ``p^{e+1}``.
    """
    b = [0] * _ncols(rows)
    w = list(z)
    e = 0
    while e < max_e and bound % (p ** (e + 1)) == 0:
        rhs = [v % p for v in w]
        try:
            sol = solve(rows, rhs, p, len(b))
        except Inconsistent as exc:
            out = {"e": e, "lift": b, "residual": w, "witness": exc.witness}
            out["witness_pairing"] = sum(
                exc.witness[i] * z[i] for i in range(len(z))
            )
            out["witness_support"] = sum(1 for v in exc.witness if v)
            return out
        b = [b[j] + (p ** e) * sol.get(j, 0) for j in range(len(b))]
        # z - delta(b_new) = p^e (w - delta(sol)): only the increment enters.
        delta_sol = apply_rows(rows, sol)
        new_w = [w[i] - delta_sol[i] for i in range(len(w))]
        bad = [i for i, v in enumerate(new_w) if v % p]
        assert not bad, ("residual is not divisible by p", bad[:5])
        w = [v // p for v in new_w]
        e += 1
    return {"e": e, "lift": b, "residual": w, "witness": None}


def _ncols(rows):
    n = 0
    for row in rows:
        for col in row:
            n = max(n, col + 1)
    return n


def exact_check(z, rows, res, p):
    """Verify ``z - delta(lift) = p^e * residual`` in exact integer arithmetic."""
    delta_b = apply_rows(rows, {j: v for j, v in enumerate(res["lift"]) if v})
    lhs = [z[i] - delta_b[i] for i in range(len(z))]
    rhs = [p ** res["e"] * v for v in res["residual"]]
    return lhs == rhs
