"""Round 118 -- point side versus line side of one quadrangle.

Round 114 found that ``W(3,3)`` and ``Q(4,3)`` are isospectral strongly regular graphs whose
critical groups have the same order ``2^81 * 5^23`` but different 2-parts.  What that round did
not use is that ``Q(4,3)``'s point graph *is* ``W(3,3)``'s line graph: the pair is the point and
line sides of a single quadrangle, seen from the two ends of the same incidence matrix.

That makes the asymmetry question sharp.  Round 116 saw the cap complex of a quadrangle and of
its dual disagree (``chi = 27`` against ``365``); round 117 saw the incidence Smith group agree
for a tautological reason.  This module asks whether the critical group -- a genuine invariant of
the graph, not of the matrix -- can tell the two sides apart.

The answer is constrained before any computation: ``A A^T = (t+1)I + Adj(Gamma_p)`` and
``A^T A = (s+1)I + Adj(Gamma_l)`` have equal nonzero spectra, and the two shifts turn out to
cancel, so the two Laplacians are isospectral.  Hence ``|K|`` agrees for every quadrangle and is
forced.  Only the group *structure* is free to differ.
"""
import importlib.util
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


INC = _load("inc118", os.path.join(EXP, "w3q-incidence-20261216", "incidence.py"))
SP = _load("sp118", os.path.join(EXP, "w3q-sandpile-20261216", "sandpile.py"))

BOARDS = ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)")
SNF_BUDGET = 4000000
# Round 114's published values for the point graphs, reused as gates and never as inputs.
ROUND114_ORDER = {"doily": 3 ** 33 * 5 ** 13, "GQ(2,4)": None, "W(3,3)": 2 ** 81 * 5 ** 23,
                  "H(3,4)": None}


# --------------------------------------------------------------------------- graphs
def adjacency(structure):
    return structure["adj"]


def line_graph(structure):
    """The line collinearity graph: adjacent lines meet.  Equal to the dual's point graph."""
    return INC.dual(structure)["adj"]


def incidence_graph(structure):
    """``[[0, A], [A^T, 0]]`` as an adjacency list on ``v + b`` vertices."""
    v = structure["n"]
    lines = structure["lines"]
    n = v + len(lines)
    adj = [0] * n
    for j, mask in enumerate(lines):
        for i in range(v):
            if mask >> i & 1:
                adj[i] |= 1 << (v + j)
                adj[v + j] |= 1 << i
    return adj, n


def degrees(adj, n):
    return [bin(adj[i] & ~(1 << i)).count("1") for i in range(n)]


def laplacian(adj, n):
    deg = degrees(adj, n)
    return [[(deg[i] if i == j else (-1 if adj[i] >> j & 1 else 0)) for j in range(n)]
            for i in range(n)]


def reduced(matrix, vertex=0):
    n = len(matrix)
    return [[matrix[i][j] for j in range(n) if j != vertex] for i in range(n) if i != vertex]


# ------------------------------------------------------------------------- critical
def critical_group(adj, n):
    """The critical group ``K = coker(reduced Laplacian)`` and the spanning tree count."""
    if not SP.is_connected([[j for j in range(n) if (i != j and adj[i] >> j & 1)]
                            for i in range(n)], n):
        raise ValueError("disconnected graph: the reduced Laplacian is singular")
    factors = SP.snf(reduced(laplacian(adj, n)), budget=SNF_BUDGET)
    if any(d == 0 for d in factors) or len(factors) != n - 1:
        raise ValueError("zero invariant factor: the graph is not connected")
    order = 1
    for d in factors:
        order *= d
    return {"factors": factors, "nontrivial": [d for d in factors if abs(d) != 1],
            "order": order, "exponent": max((abs(d) for d in factors), default=1),
            "spanning_trees": order}


def group_isomorphism_key(factors):
    """Canonical form of a finite abelian group: the sorted list of factors above 1."""
    return sorted(abs(d) for d in factors if abs(d) != 1)


def p_part(factors, p):
    """The p-primary part, as a sorted list of p-power factors."""
    out = []
    for d in factors:
        d = abs(d)
        while d and d % p == 0:
            out.append(d)
            break
    return out


def primary_parts(factors, primes=(2, 3, 5, 7, 11, 13)):
    """For each prime, the multiset of p-power invariant factors."""
    parts = {}
    for p in primes:
        powers = []
        for d in factors:
            d = abs(d)
            power = 1
            while d % p == 0:
                d //= p
                power *= p
            if power > 1:
                powers.append(power)
        if powers:
            parts[p] = sorted(powers)
    return parts


# ------------------------------------------------------------------------ spectrum
def characteristic_polynomial_laplacian(adj, n):
    """``det(x I - L)`` by exact Faddeev--LeVerrier, coefficients from the constant term up.

    Only traces are needed, so the division by ``k`` at each step is exact over the integers.
    The result is the isospectrality certificate: two graphs agree to the last coefficient iff
    their Laplacians have the same spectrum with multiplicities.
    """
    lap = laplacian(adj, n)
    power = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    coefficients = [1]
    traces = []
    for k in range(1, n + 1):
        power = SP.matmul(power, lap)
        traces.append(sum(power[i][i] for i in range(n)))
        total = 0
        for i in range(1, k + 1):
            total += coefficients[k - i] * traces[i - 1]
        coefficients.append(-total // k)
    # coefficients[j] is the coefficient of x^(n-j); reverse to the usual order
    return coefficients


def isospectral(left_adj, left_n, right_adj, right_n):
    """Whole-spectrum comparison.  Returns ``False`` when the vertex counts differ, because
    a spectrum is a multiset with a cardinality: the point and line sides can only be
    isospectral when ``v = b``, i.e. when ``s = t``."""
    if left_n != right_n:
        return False, None
    a = characteristic_polynomial_laplacian(left_adj, left_n)
    b = characteristic_polynomial_laplacian(right_adj, right_n)
    return a == b, a


# ---------------------------------------------------------------------------- analyse
def analyse(structure, with_bipartite=False):
    """Both sides of one quadrangle.

    The incidence graph's critical group is opt-in: its reduced Laplacian is ``v + b - 1``
    wide, which dominates the cost of everything else here, and almost no question needs it.
    """
    s, t = structure["s"], structure["t"]
    v, b = structure["n"], len(structure["lines"])
    point_adj = adjacency(structure)
    line_adj = line_graph(structure)
    point = critical_group(point_adj, v)
    line = critical_group(line_adj, b)
    same_spectrum, poly = isospectral(point_adj, v, line_adj, b) if v == b else (False, None)
    if with_bipartite:
        bip_adj, bip_n = incidence_graph(structure)
        bipartite = {"n": bip_n, **critical_group(bip_adj, bip_n)}
    else:
        bipartite = None
    return {
        "name": structure["name"], "s": s, "t": t, "v": v, "b": b,
        "point": point, "line": line, "bipartite": bipartite,
        "point_parameters": parameters(point_adj, v),
        "line_parameters": parameters(line_adj, b),
        "predicted_point_parameters": (v, s * (t + 1), s - 1, t + 1),
        "predicted_line_parameters": (b, t * (s + 1), t - 1, s + 1),
        "isospectral": same_spectrum,
        "characteristic_polynomial": poly,
        "orders_equal": point["order"] == line["order"],
        "groups_equal": group_isomorphism_key(point["factors"]) == group_isomorphism_key(line["factors"]),
        "point_primary": primary_parts(point["factors"]),
        "line_primary": primary_parts(line["factors"]),
    }


def parameters(adj, n):
    """``(n, k, lambda, mu)`` measured; ``None`` entries are left out when the graph is not SRG."""
    deg = degrees(adj, n)
    if len(set(deg)) != 1:
        return (n, "irregular", None, None)
    k = deg[0]
    lam, mu = set(), set()
    for i in range(n):
        for j in range(i + 1, n):
            common = bin(adj[i] & adj[j]).count("1")
            (lam if adj[i] >> j & 1 else mu).add(common)
    return (n, k, sorted(lam)[0] if len(lam) == 1 else tuple(sorted(lam)),
            sorted(mu)[0] if len(mu) == 1 else tuple(sorted(mu)))


def gates(rows, published):
    """Named pass/fail gates, each ``(name, ok, measured, predicted)``."""
    out = []

    def add(name, ok, measured=None, predicted=None):
        out.append((name, bool(ok), measured, predicted))

    for row in rows:
        tag = row["name"]
        add("%s: point graph is srg(v, s(t+1), s-1, t+1)" % tag,
            row["point_parameters"] == row["predicted_point_parameters"],
            row["point_parameters"], row["predicted_point_parameters"])
        add("%s: line graph is srg(b, t(s+1), t-1, s+1)" % tag,
            row["line_parameters"] == row["predicted_line_parameters"],
            row["line_parameters"], row["predicted_line_parameters"])
        add("%s: isospectral exactly when s = t" % tag,
            row["isospectral"] == (row["s"] == row["t"]), row["isospectral"], row["s"] == row["t"])
        add("%s: |K| agrees exactly when s = t" % tag,
            row["orders_equal"] == (row["s"] == row["t"]),
            row["orders_equal"], row["s"] == row["t"])
        if row["bipartite"] is not None:
            add("%s: incidence graph is connected (no zero invariant factor)" % tag,
                row["bipartite"]["order"] > 0, row["bipartite"]["order"], ">0")

    for name, expected in published.items():
        if expected is None:
            continue
        row = next((r for r in rows if r["name"] == name), None)
        add("%s: reproduces round 114's |K| for the point graph" % name,
            row is not None and row["point"]["order"] == expected,
            row["point"]["order"] if row else None, expected)
    return out


# ------------------------------------------------------------------------- caching
_CACHE = {}


def analyse_board(name):
    """``analyse`` memoised by board name.

    The Smith forms dominate the cost, and every test above the shim asks the same four
    boards the same questions; without the memo the suite recomputes them dozens of times.
    """
    if name not in _CACHE:
        _CACHE[name] = analyse(INC.board(name))
    return _CACHE[name]
