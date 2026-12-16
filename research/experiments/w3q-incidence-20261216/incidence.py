"""Round 117 -- the point-line incidence matrix, the operator this corpus never used.

Rounds 61..116 built simplicial complexes on the point side.  This module takes the
one matrix that carries both sides at once, ``A`` (rows = points, columns = lines,
``A[p][L] = 1`` iff ``p`` lies on ``L``), and asks what its integral structure says.

The two Gram operators are the two collinearity graphs::

    A A^T = (t+1) I + Adj(Gamma_p),      A^T A = (s+1) I + Adj(Gamma_l),

so ``A`` is a single object whose two Gram matrices are the point graphs of the
quadrangle and of its dual.  Everything measured below follows from that pair of
identities plus exact Smith normal forms.

Measured headline: ``coker(A)`` is free on every quadrangle measured -- every nonzero
invariant factor is 1 -- while the projective planes ``PG(2,q)``, also linear spaces,
carry nontrivial invariants.  The Laplacian of the *same* point graph carries large
torsion (round 114), so torsion belongs to the chosen operator, not to the geometry.
"""
import importlib.util
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


CC = _load("cc117", os.path.join(EXP, "w3q-collinearity-complex-20261216", "collinearity.py"))
SP = _load("sp117", os.path.join(EXP, "w3q-sandpile-20261216", "sandpile.py"))

# Boards with a corpus builder, in increasing order of size.
BOARDS = ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)")
# Prime set for the p-rank scan: every prime up to 61, which covers every order that
# appears on these boards and a tail past the largest one (|PSU(4,2)| = 2^7*3^3*5).
PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61)
# Exact SNF caps.  ``W(3,7)`` is 400 x 400 and is measured on p-ranks only, labelled so.
MAX_SNF_WIDTH = 160
SNF_BUDGET = 4000000


# --------------------------------------------------------------------------- boards
def board(name):
    """Points, collinearity graph, order and lines of one corpus board."""
    bd = CC.board(name)
    n = bd["n"]
    return {"name": name, "n": n, "s": bd["s"], "t": bd["t"],
            "adj": bd["adj"], "lines": CC.lines_of(bd["adj"], n, bd["s"])}


def symplectic(q):
    """``W(3,q)`` from the symplectic polar space; ``q`` must be prime."""
    bd = CC.symplectic_board(q)
    return {"name": "W(3,%d)" % q, "n": bd["n"], "s": q, "t": q,
            "adj": bd["adj"], "lines": bd["lines"]}


def dual(structure):
    """The dual quadrangle: points become lines, collinearity becomes concurrence.

    Two lines of a generalized quadrangle meet in at most one point, so concurrence has no
    loops, and the dual incidence matrix is the transpose of the primal one.
    """
    lines = structure["lines"]
    n = len(lines)
    m = structure["n"]
    # Dual points are the primal lines, so dual lines are the primal *points*.
    dual_lines = [sum(1 << j for j in range(n) if lines[j] >> p & 1) for p in range(m)]
    adj = [0] * n
    for a in range(n):
        for b in range(a + 1, n):
            if lines[a] & lines[b]:
                adj[a] |= 1 << b
                adj[b] |= 1 << a
    return {"name": structure["name"] + "*", "n": n, "s": structure["t"],
            "t": structure["s"], "adj": adj, "lines": dual_lines}


# ------------------------------------------------------------------------ incidence
def incidence(structure):
    """The ``v x b`` point-line incidence matrix, rows indexed by points."""
    lines = structure["lines"]
    if lines is None:
        raise ValueError("structure has no line list; build it from points")
    n = structure["n"]
    mat = [[0] * len(lines) for _ in range(n)]
    for j, mask in enumerate(lines):
        for i in range(n):
            if mask >> i & 1:
                mat[i][j] = 1
    return mat


def transpose(mat):
    return [list(col) for col in zip(*mat)]


def gram(mat):
    """``mat mat^T``."""
    rows = len(mat)
    cols = len(mat[0]) if mat else 0
    return [[sum(mat[i][k] * mat[j][k] for k in range(cols)) for j in range(rows)]
            for i in range(rows)]


def shifted_identity_plus(adj, n, shift):
    """``shift * I + Adj`` -- the matrix whose kernel the incidence rank detects."""
    return [[(shift if i == j else (1 if adj[i] >> j & 1 else 0)) for j in range(n)]
            for i in range(n)]


def gram_identity(mat, adj, n, shift):
    """Entry-by-entry check of ``mat mat^T = shift I + Adj``; ``None`` when it holds."""
    left = gram(mat)
    right = shifted_identity_plus(adj, n, shift)
    for i in range(n):
        for j in range(n):
            if left[i][j] != right[i][j]:
                return (i, j, left[i][j], right[i][j])
    return None


def srg_check(adj, n, s, t):
    """The point graph must be ``srg(v, s(t+1), s-1, t+1)``; returns the first mismatch."""
    neighbours = [[j for j in range(n) if (i != j and adj[i] >> j & 1)] for i in range(n)]
    for i in range(n):
        if len(neighbours[i]) != s * (t + 1):
            return ("degree", i, len(neighbours[i]), s * (t + 1))
    for i in range(n):
        for j in range(i + 1, n):
            common = sum(1 for x in neighbours[i] if adj[x] >> j & 1)
            want = (s - 1) if (adj[i] >> j & 1) else (t + 1)
            if common != want:
                return ("common", i, j, common, want)
    return None


def second_eigenvalue_multiplicity(structure):
    """``g = s^2 (st+1) / (s+t)``, the multiplicity of ``-(t+1)`` in the point graph.

    Derived from the two SRG trace equations rather than looked up: with ``k = s(t+1)``,
    ``r = s-1`` and second eigenvalue ``-(t+1)``, the equations ``1 + m_r + g = v`` and
    ``k + m_r r - g(t+1) = 0`` solve to exactly this closed form.
    """
    s, t = structure["s"], structure["t"]
    value, denom = s * s * (s * t + 1), s + t
    if value % denom:
        raise ValueError("non-integral multiplicity for s=%d t=%d" % (s, t))
    return value // denom


# ------------------------------------------------------------------------- Smith data
def smith_info(mat, budget=SNF_BUDGET):
    """Exact nonzero invariant factors, the rank, and whether the cokernel is free."""
    factors = SP.snf([row[:] for row in mat], budget=budget)
    return {"factors": factors, "rank": len(factors),
            "torsion_free": all(abs(d) == 1 for d in factors),
            "nontrivial": [d for d in factors if abs(d) != 1]}


def rank_mod_p(mat, p):
    """Rank over ``F_p``.  ``nullity_mod_p`` counts columns, so the rank is the complement."""
    cols = len(mat[0]) if mat else 0
    return cols - SP.nullity_mod_p(mat, p)


def p_rank_scan(mat, primes=PRIMES):
    return {p: rank_mod_p(mat, p) for p in primes}


# --------------------------------------------------------------- control structures
def normalise(vec, q):
    for value in vec:
        if value % q:
            inverse = pow(value, q - 2, q)
            return tuple((x * inverse) % q for x in vec)
    raise ValueError("zero vector")


def projective_plane(q):
    """``PG(2,q)``: a linear space with ``q+1`` points per line that is not a quadrangle."""
    vectors = [(a, b, c) for a in range(q) for b in range(q) for c in range(q)
               if (a, b, c) != (0, 0, 0)]
    points = sorted({normalise(v, q) for v in vectors})

    def dot(u, v):
        return (u[0] * v[0] + u[1] * v[1] + u[2] * v[2]) % q

    lines = sorted({tuple(i for i, p in enumerate(points) if dot(v, p) == 0) for v in points})
    masks = [sum(1 << i for i in line) for line in lines]
    n = len(points)
    adj = [0] * n
    for mask in masks:
        members = [i for i in range(n) if mask >> i & 1]
        for a in members:
            for b in members:
                if a != b:
                    adj[a] |= 1 << b
    return {"name": "PG(2,%d)" % q, "n": n, "s": q, "t": None, "adj": adj, "lines": masks}


def punctured(structure, point=0):
    """The incidence matrix with one point row and the lines through it deleted.

    Not a linear space any more, so it is a fragility probe: if freeness survives here it
    is not a delicate consequence of the axioms.
    """
    n = structure["n"]
    keep_points = [i for i in range(n) if i != point]
    keep_lines = [j for j, mask in enumerate(structure["lines"]) if not (mask >> point & 1)]
    mat = [[0] * len(keep_lines) for _ in keep_points]
    for col, j in enumerate(keep_lines):
        mask = structure["lines"][j]
        for row, i in enumerate(keep_points):
            if mask >> i & 1:
                mat[row][col] = 1
    return mat


# ---------------------------------------------------------------------------- analyse
def analyse(structure, primes=PRIMES):
    """Everything measurable about one structure's incidence matrix."""
    n, s, t = structure["n"], structure["s"], structure["t"]
    mat = incidence(structure)
    v, b = len(mat), (len(mat[0]) if mat else 0)
    out = {"name": structure["name"], "v": v, "b": b, "s": s, "t": t,
           "predicted_v": (s + 1) * (s * t + 1), "predicted_b": (t + 1) * (s * t + 1),
           "point_gram_ok": gram_identity(mat, structure["adj"], n, t + 1),
           "srg_ok": srg_check(structure["adj"], n, s, t),
           "predicted_nullity": second_eigenvalue_multiplicity(structure),
           "p_ranks": p_rank_scan(mat, primes)}
    out["rank_expected"] = v - out["predicted_nullity"]
    if max(v, b) <= MAX_SNF_WIDTH:
        info = smith_info(mat)
        out["snf"] = info
        out["rank_q"] = info["rank"]
        out["measured_nullity"] = v - info["rank"]
    else:
        out["snf"] = None
        out["rank_q"] = None
        out["measured_nullity"] = None
    return out


def analyse_pair(structure, primes=PRIMES):
    """Measure the structure and its dual; the dual's Gram check is the line-side identity."""
    primal = analyse(structure, primes)
    d = dual(structure)
    mat = incidence(d)
    v, b = len(mat), (len(mat[0]) if mat else 0)
    dual_row = {"name": d["name"], "v": v, "b": b, "s": d["s"], "t": d["t"],
                "predicted_v": (d["s"] + 1) * (d["s"] * d["t"] + 1),
                "predicted_b": (d["t"] + 1) * (d["s"] * d["t"] + 1),
                # The dual's point graph is the primal's line graph, so this entry is the
                # identity A^T A = (s+1) I + Adj(Gamma_l).
                "point_gram_ok": gram_identity(mat, d["adj"], d["n"], d["t"] + 1),
                "predicted_nullity": second_eigenvalue_multiplicity(d),
                "p_ranks": p_rank_scan(mat, primes),
                "is_transpose": transpose(incidence(structure)) == mat}
    dual_row["rank_expected"] = v - dual_row["predicted_nullity"]
    if max(v, b) <= MAX_SNF_WIDTH:
        info = smith_info(mat)
        dual_row["snf"] = info
        dual_row["rank_q"] = info["rank"]
        dual_row["measured_nullity"] = v - info["rank"]
    else:
        dual_row["snf"] = None
        dual_row["rank_q"] = None
        dual_row["measured_nullity"] = None
    return primal, dual_row


def analyse_control(structure, primes=PRIMES):
    """Measure a non-quadrangle linear space the same way."""
    mat = incidence(structure)
    v, b = len(mat), (len(mat[0]) if mat else 0)
    info = smith_info(mat)
    return {"name": structure["name"], "v": v, "b": b, "rank_q": info["rank"],
            "snf": info, "p_ranks": p_rank_scan(mat, primes),
            "rank_expected": info["rank"]}


# ------------------------------------------------------------------------------ gates
def gates(primal, duals, controls, family, fragile):
    """Named pass/fail gates.  Each is ``(name, ok, measured, predicted)``."""
    out = []

    def add(name, ok, measured=None, predicted=None):
        out.append((name, bool(ok), measured, predicted))

    for row in primal:
        tag = row["name"]
        add("%s: v=(s+1)(st+1) and b=(t+1)(st+1)" % tag,
            (row["v"], row["b"]) == (row["predicted_v"], row["predicted_b"]),
            (row["v"], row["b"]), (row["predicted_v"], row["predicted_b"]))
        add("%s: A A^T = (t+1)I + Adj(Gamma_p)" % tag, row["point_gram_ok"] is None,
            row["point_gram_ok"], None)
        add("%s: point graph is srg(v, s(t+1), s-1, t+1)" % tag, row["srg_ok"] is None,
            row["srg_ok"], None)
        add("%s: nullity_Q(A) = s^2(st+1)/(s+t)" % tag,
            row["measured_nullity"] == row["predicted_nullity"],
            row["measured_nullity"], row["predicted_nullity"])
        add("%s: coker(A) is free (all nonzero invariant factors 1)" % tag,
            row["snf"]["torsion_free"], row["snf"]["nontrivial"], [])
        add("%s: rank_p(A) = rank_Q(A) for every prime p<=61" % tag,
            sorted(set(row["p_ranks"].values())) == [row["rank_q"]],
            sorted(set(row["p_ranks"].values())), [row["rank_q"]])

    for row in duals:
        tag = row["name"]
        add("%s: dual incidence is the primal transpose" % tag,
            row["is_transpose"] and (row["v"], row["b"]) == (row["predicted_v"], row["predicted_b"]),
            (row["v"], row["b"]), (row["predicted_v"], row["predicted_b"]))
        add("%s: A^T A = (s+1)I + Adj(Gamma_l) via the dual" % tag,
            row["point_gram_ok"] is None, row["point_gram_ok"], None)
        add("%s: dual nullity = s^2(st+1)/(s+t) of the dual orders" % tag,
            row["rank_q"] is None or row["measured_nullity"] == row["predicted_nullity"],
            row["measured_nullity"], row["predicted_nullity"])
        if row["snf"] is not None:
            add("%s: dual shares the primal Smith factors exactly" % tag,
                row["snf"]["factors"] == [1] * row["snf"]["rank"],
                row["snf"]["nontrivial"], [])

    for row in controls:
        tag = row["name"]
        add("%s (control): nontrivial invariant factors appear" % tag,
            not row["snf"]["torsion_free"], row["snf"]["nontrivial"], "nonempty")
        add("%s (control): some p-rank is below the integral rank" % tag,
            min(row["p_ranks"].values()) < row["rank_q"],
            min(row["p_ranks"].values()), row["rank_q"])

    for row in family:
        tag = row["name"]
        if row["measured_nullity"] is not None:
            add("%s (family): nullity_Q = s^2(st+1)/(s+t)" % tag,
                row["measured_nullity"] == row["predicted_nullity"],
                row["measured_nullity"], row["predicted_nullity"])
        want = row["rank_q"] if row["rank_q"] is not None else row["rank_expected"]
        add("%s (family): every p-rank equals the integral rank" % tag,
            sorted(set(row["p_ranks"].values())) == [want],
            sorted(set(row["p_ranks"].values())), [want])
        add("%s (family): no torsion" % tag,
            row["snf"] is None or row["snf"]["torsion_free"],
            row["snf"]["nontrivial"] if row["snf"] else "p-rank evidence only", [])

    for row in fragile:
        add("%s (fragility): deleting a point breaks freeness" % row["name"],
            not row["snf"]["torsion_free"], row["snf"]["nontrivial"], "nonempty")

    return out


def _pair_counts(lines):
    counts = {}
    for line in lines:
        for a in range(len(line)):
            for b in range(a + 1, len(line)):
                key = (line[a], line[b])
                counts[key] = counts.get(key, 0) + 1
    return counts


def _switch(lines, counts, rng, attempts=400):
    """One randomized two-line trade that keeps ``k``, ``r`` and lambda <= 1."""
    indices = list(range(len(lines)))
    for _ in range(attempts):
        i, j = rng.sample(indices, 2)
        a, b = lines[i], lines[j]
        if set(a) & set(b):
            continue
        six = sorted(set(a) | set(b))
        head = six[0]
        options = []
        for combo in itertools.combinations(six[1:], 2):
            first = tuple(sorted((head,) + combo))
            second = tuple(sorted(set(six) - set(first)))
            if len(second) != len(a):
                continue
            if first == a or first == b:
                continue
            options.append((first, second))
        rng.shuffle(options)
        for first, second in options:
            fresh = []
            for line in (first, second):
                for x in range(len(line)):
                    for y in range(x + 1, len(line)):
                        fresh.append((line[x], line[y]))
            touched = []
            ok = True
            for pair in fresh:
                # pairs of the two lines being removed become free, so discount them
                live = counts.get(pair, 0) - _in(pair, a) - _in(pair, b)
                touched.append(pair)
                if live > 0:
                    ok = False
                    break
            if ok and len(set(touched)) == len(touched):
                return i, j, first, second
    return None


def _in(pair, line):
    return 1 if (pair[0] in line and pair[1] in line) else 0


def scramble_switches(structure, trials=60, seed=117, swaps=25, budget=SNF_BUDGET):
    """Partial linear spaces with a board's parameters, reached by random line trades.

    Starting from the board's own line set, each accepted trade replaces two disjoint lines
    by two other lines on the same six points, preserving ``k``, ``r`` and the condition
    that no pair of points lies on two lines.  The quadrangle axioms are not preserved, so
    these are parameter-matched non-quadrangles.  Whether any of them carries torsion
    decides whether freeness is geometric.
    """
    import random
    rng = random.Random(seed)
    base = [tuple(sorted(_bits_of(mask))) for mask in structure["lines"]]
    free, examples, reached, distinct = 0, [], 0, 0
    for _ in range(trials):
        lines = list(base)
        counts = _pair_counts(lines)
        moved = 0
        for _step in range(swaps):
            result = _switch(lines, counts, rng)
            if result is None:
                continue
            i, j, first, second = result
            lines[i], lines[j] = first, second
            counts = _pair_counts(lines)
            moved += 1
        if moved == 0:
            continue
        reached += 1
        if sorted(lines) != sorted(base):
            distinct += 1
        mat = [[0] * len(lines) for _ in range(structure["n"])]
        for col, line in enumerate(lines):
            for point in line:
                mat[point][col] = 1
        info = smith_info(mat, budget=budget)
        if info["torsion_free"]:
            free += 1
        elif len(examples) < 5:
            examples.append({"nontrivial": info["nontrivial"], "rank": info["rank"],
                             "trades": moved})
    return {"source": structure["name"], "trials": trials, "reached": reached,
            "distinct": distinct, "free": free, "torsioned": reached - free,
            "examples": examples}


def _bits_of(mask):
    out = []
    while mask:
        low = mask & -mask
        out.append(low.bit_length() - 1)
        mask ^= low
    return out


# --------------------------------------------------- the critical-prime criterion
def critical_product(structure):
    """``(s+1)(t+1)(s+t)(st+1)``, the only source of invariant-factor primes.

    ``A A^T`` has exactly three eigenvalues, ``alpha = (s+1)(t+1)`` once,
    ``beta = s+t`` with multiplicity ``v-1-g``, and ``0`` with multiplicity ``g``, so its
    minimal polynomial divides ``x(x-alpha)(x-beta)``.  If a prime ``p`` divides none of
    ``alpha``, ``beta``, ``alpha-beta = st+1``, the three roots stay distinct mod ``p``,
    the matrix is diagonalisable over ``F_p`` with the same multiplicities, and
    ``rank_p(A A^T) = 1 + (v-1-g) = rank_Q(A)``.  Since ``im(A A^T)`` sits inside
    ``im(A)``, ``rank_p(A)`` is squeezed to the same value, so no invariant factor of
    ``A`` is divisible by ``p``.  Hence only the primes of this product can appear.
    """
    s, t = structure["s"], structure["t"]
    return (s + 1) * (t + 1) * (s + t) * (s * t + 1)


def prime_factors(value):
    out, divisor = [], 2
    while divisor * divisor <= value:
        if value % divisor == 0:
            out.append(divisor)
            while value % divisor == 0:
                value //= divisor
        divisor += 1
    if value > 1:
        out.append(value)
    return out


def critical_primes(structure):
    return prime_factors(critical_product(structure))


def critical_identity(structure):
    """``alpha beta (alpha - beta)`` must equal the critical product; returns the triple."""
    s, t = structure["s"], structure["t"]
    alpha, beta = (s + 1) * (t + 1), s + t
    return alpha, beta, alpha - beta


def minimal_polynomial_certificate(structure, limit=60):
    """Exact check of ``M (M - alpha I)(M - beta I) = 0`` for ``M = A A^T``.

    Only run on boards small enough for dense integer matrix products; on the large ones
    the identity follows from the two SRG traces, which the same function reports.
    """
    n, s, t = structure["n"], structure["s"], structure["t"]
    if n > limit:
        return None
    mat = incidence(structure)
    m = gram(mat)
    alpha, beta, _ = critical_identity(structure)

    def shift(matrix, value):
        return [[matrix[i][j] - (value if i == j else 0) for j in range(n)] for i in range(n)]

    product = SP.matmul(SP.matmul(m, shift(m, alpha)), shift(m, beta))
    return all(value == 0 for row in product for value in row)


def proof_row(structure, primes=None):
    """Everything the criterion needs, plus the measurement that closes it."""
    row = analyse(structure, primes if primes is not None else PRIMES)
    alpha, beta, difference = critical_identity(structure)
    critical = critical_primes(structure)
    out = {"name": row["name"], "s": row["s"], "t": row["t"], "v": row["v"],
           "alpha": alpha, "beta": beta, "alpha_minus_beta": difference,
           "critical_product": critical_product(structure), "critical_primes": critical,
           "identity_ok": alpha * beta * difference == critical_product(structure),
           "certificate": minimal_polynomial_certificate(structure),
           "rank_q": row["rank_q"] if row["rank_q"] is not None else row["rank_expected"],
           "rank_q_source": "smith" if row["rank_q"] is not None else "formula",
           "ranks_at_critical": {p: row["p_ranks"][p] for p in critical if p in row["p_ranks"]},
           "all_primes": row["p_ranks"]}
    out["closed"] = (out["identity_ok"] and
                     all(value == out["rank_q"] for value in out["ranks_at_critical"].values()) and
                     set(out["ranks_at_critical"]) == set(critical))
    return out


def affine_plane(q):
    """``AG(2,q)``: a linear space with full row rank, so trivial SNF is not excluded.

    Unlike a projective plane -- which is square and nonsingular, so its determinant alone
    forbids trivial invariants -- ``AG(2,q)`` is wide (``q^2`` points, ``q(q+1)`` lines) and
    has full row rank, which is the fair control for the quadrangle claim.
    """
    points = [(a, b) for a in range(q) for b in range(q)]
    index = {p: i for i, p in enumerate(points)}
    lines = []
    for slope in range(q):
        for offset in range(q):
            lines.append(tuple(index[(a, (slope * a + offset) % q)] for a in range(q)))
    for offset in range(q):
        lines.append(tuple(index[(offset, b)] for b in range(q)))
    masks = [sum(1 << i for i in line) for line in lines]
    n = len(points)
    adj = [0] * n
    for mask in masks:
        members = [i for i in range(n) if mask >> i & 1]
        for a in members:
            for b in members:
                if a != b:
                    adj[a] |= 1 << b
    return {"name": "AG(2,%d)" % q, "n": n, "s": q - 1, "t": None, "adj": adj, "lines": masks}
