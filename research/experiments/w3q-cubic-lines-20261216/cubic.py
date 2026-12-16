"""The 27 lines of a cubic surface, built by blowing up six points of PG(2,q).

Model.  Blow up six points P_0..P_5 of PG(2,q) in general position (no three
collinear).  The surface is a smooth cubic surface, and its 27 lines are

    E_i      the six exceptional divisors,
    L_ij     the proper transforms of the 15 lines P_i P_j,
    C_i      the proper transforms of the 6 conics through all P_j, j != i.

Incidence is the intersection number on the blow-up, computed from divisor
classes: with Pic = <H, E_0..E_5> and D . D' = a a' - sum_k b_k b'_k,

    E_i  = 0*H + e_i        L_ij = 1*H - e_i - e_j      C_i = 2*H - sum_{k!=i} e_k.

This gives, uniformly, L_ij.L_kl = 1 iff {i,j} and {k,l} are disjoint,
L_ij.C_k = 1 iff k is in {i,j}, C_i.C_j = 0, E_i.L_jk = 1 iff i is in {j,k},
E_i.C_j = 1 iff i != j, E_i.E_j = 0 -- so every one of the 27 lines meets
exactly 10 of the others.

Why not count common rational points in PG(2,q)?  At q = 4 that rule is wrong,
and provably so: a conic over F_4 has q+1 = 5 rational points, exactly the five
marked ones, while a line and a conic meet in two points over the closure with
the second intersection rational (the quadratic has F_q coefficients and one
known root), so over F_4 the second intersection collapses onto the known point
and L_ij is *tangent* to C_i at P_j.  The two proper transforms then meet on
the exceptional divisor E_j rather than in the plane.  ``tangency_census``
records that, and ``rational_meet`` shows that at q = 5 -- where the conic has
a sixth point to meet -- the rational-point rule and the class rule agree.
"""

import itertools

import pg2


def general_position_six(F, pgpoints, collinear_triples):
    """A 6-subset in general position, or None.

    General position for the blow-up means no three of the six are collinear
    AND the six do not lie on a conic.  At q = 4 the second condition is
    automatic, because a conic over F_4 has only q+1 = 5 points, so the six
    cannot be on one; from q = 5 on it has to be imposed.
    """
    for S in itertools.combinations(range(len(pgpoints)), 6):
        ok = True
        for tri in itertools.combinations(S, 3):
            if tuple(sorted(tri)) in collinear_triples:
                ok = False
                break
        if not ok:
            continue
        if on_a_conic(F, pgpoints, S):
            continue
        return tuple(S)
    return None


def on_a_conic(F, pgpoints, S):
    """True iff all six points lie on one conic."""
    zeros, _ = pg2.conic_through(F, pgpoints, [S[j] for j in range(5)])
    return S[5] in zeros


def divisor_classes():
    """(a, b_vector) for each of the 27 lines, in the order E, L, C.

    A class is written D = a*H - sum_k b_k E_k, so that D . D' = a a' - sum b b'.
    The exceptional divisor E_i is then 0*H - 1*E_i, i.e. b_i = -1: it meets
    L_ij and C_j (j != i) once each, and no other E_j.
    """
    out = {}
    for i in range(6):
        b = [0] * 6
        b[i] = -1
        out["E%d" % i] = (0, tuple(b))
    for i, j in itertools.combinations(range(6), 2):
        b = [0] * 6
        b[i] = b[j] = 1
        out["L%d%d" % (i, j)] = (1, tuple(b))
    for i in range(6):
        b = [1] * 6
        b[i] = 0
        out["C%d" % i] = (2, tuple(b))
    return out


def _meet_numbers(classes, names):
    n = len(names)
    meet = [[0] * n for _ in range(n)]
    for a in range(n):
        ca = classes[names[a]]
        for b in range(a + 1, n):
            cb = classes[names[b]]
            v = ca[0] * cb[0] - sum(x * y for x, y in zip(ca[1], cb[1]))
            meet[a][b] = meet[b][a] = v
    return meet


def random_general_position(F, rng, trials=4000):
    """A random six-set in general position, or None."""
    pgpoints, _, inc = pg2.pg2(F)
    collinear = set()
    for _, members in inc.items():
        for tri in itertools.combinations(members, 3):
            collinear.add(tuple(sorted(tri)))
    for _ in range(trials):
        S = tuple(sorted(rng.sample(range(len(pgpoints)), 6)))
        if any(tuple(sorted(t)) in collinear for t in itertools.combinations(S, 3)):
            continue
        if on_a_conic(F, pgpoints, S):
            continue
        return S
    return None


def build(F, six=None):
    """Return (names, meet, aux) for the 27 lines over GF(q)."""
    pgpoints, _, inc = pg2.pg2(F)
    collinear = {}
    for _, members in inc.items():
        for tri in itertools.combinations(members, 3):
            collinear[tuple(sorted(tri))] = True
    S = tuple(six) if six is not None else general_position_six(F, pgpoints, collinear)
    if S is None:
        raise ValueError("no six points in general position over this field")

    lineset, conicset = {}, {}
    for i, j in itertools.combinations(range(6), 2):
        u = pg2.solve_nullspace(F, [pgpoints[S[i]], pgpoints[S[j]]], 3)[0]
        assert len(u) == 1
        cov = pg2.canonical(F, u[0])
        members = frozenset(inc[cov])
        assert S[i] in members and S[j] in members
        lineset[(i, j)] = members
    for i in range(6):
        others = [S[j] for j in range(6) if j != i]
        zeros, _ = pg2.conic_through(F, pgpoints, others)
        assert len(zeros) == F.q + 1
        assert set(others) <= zeros and S[i] not in zeros
        conicset[i] = frozenset(zeros)

    classes = divisor_classes()
    names = list(classes)
    meet = _meet_numbers(classes, names)

    curve = {}
    for (i, j), ms in lineset.items():
        curve["L%d%d" % (i, j)] = ms
    for i, ms in conicset.items():
        curve["C%d" % i] = ms
    aux = {"six": S, "lines": lineset, "conics": conicset, "curve": curve,
           "blown": frozenset(S)}
    return names, meet, aux


def rational_meet(aux, name_a, name_b):
    """Common F_q points of two plane curves, outside the six blown-up points."""
    cur = aux["curve"]
    if name_a not in cur or name_b not in cur:
        return None
    return len((cur[name_a] & cur[name_b]) - aux["blown"])


def tangency_census(aux, names, meet):
    """Compare the class rule with the rational-point rule on plane-curve pairs.

    Returns (disagreements, total) where a disagreement is a pair of plane
    curves (neither an exceptional divisor) whose rational-point count differs
    from the intersection number.
    """
    dis, tot, cases = 0, 0, []
    for a, b in itertools.combinations(range(len(names)), 2):
        r = rational_meet(aux, names[a], names[b])
        if r is None:
            continue
        tot += 1
        if r != meet[a][b]:
            dis += 1
            cases.append((names[a], names[b], meet[a][b], r))
    return dis, tot, cases


def adjacency_from_meet(meet):
    """The intersection graph: adjacent iff the two lines meet."""
    n = len(meet)
    return [[meet[a][b] == 1 for b in range(n)] for a in range(n)]


# -- GQ(2,4) for comparison ------------------------------------------------


def pg3_points(F, n=4):
    """Points of PG(n-1,F) as canonical tuples."""
    out = set()
    for vec in itertools.product(range(F.q), repeat=n):
        if all(c == 0 for c in vec):
            continue
        out.add(pg2.canonical(F, vec))
    return sorted(out)


def _herm(F, x, y):
    s = F.zero
    for u, v in zip(x, y):
        s = F.add(s, F.mul(u, F.mul(v, v)))
    return s


def h34_graph(F):
    """The point graph of GQ(4,2) = H(3,4).

    Points are the isotropic points of the Hermitian form h(x,y) = sum x_i y_i^2
    on F_4^4; two are adjacent iff h(x,y) = 0.
    """
    assert F.q == 4
    pts = pg3_points(F)
    iso = [p for p in pts if _herm(F, p, p) == 0]
    n = len(iso)
    A = [[False] * n for _ in range(n)]
    for a in range(n):
        for b in range(a + 1, n):
            if _herm(F, iso[a], iso[b]) == 0:
                A[a][b] = A[b][a] = True
    return iso, A


def dual_graph(A, line_size):
    """Points of the dual quadrangle = lines; adjacent iff the lines meet."""
    n = len(A)
    lines = set()
    for a in range(n):
        nb = [b for b in range(n) if A[a][b]]
        for b in nb:
            if a < b:
                lines.add(frozenset([a, b] + [c for c in nb if A[b][c]]))
    lines = sorted(lines, key=lambda s: sorted(s))
    assert all(len(s) == line_size for s in lines), set(len(s) for s in lines)
    m = len(lines)
    B = [[False] * m for _ in range(m)]
    for a in range(m):
        for b in range(a + 1, m):
            if lines[a] & lines[b]:
                B[a][b] = B[b][a] = True
    return lines, B


def srgb_params(A):
    """(v, degree, lambda, mu) if strongly regular, else (None, why)."""
    n = len(A)
    deg = [sum(1 for x in r if x) for r in A]
    if len(set(deg)) != 1:
        return None, "not regular: %s" % sorted(set(deg))
    k = deg[0]
    lam, mu = set(), set()
    nb = [{b for b in range(n) if A[a][b]} for a in range(n)]
    for a in range(n):
        for b in range(a + 1, n):
            common = len(nb[a] & nb[b])
            (lam if A[a][b] else mu).add(common)
    if len(lam) != 1 or len(mu) != 1:
        return None, "not strongly regular"
    return (n, k, lam.pop(), mu.pop()), None


def find_isomorphism(A, B):
    """A bijection mapping A's adjacency to B's, or None."""
    n = len(A)
    assert len(B) == n
    na = [{b for b in range(n) if A[a][b]} for a in range(n)]
    nb = [{b for b in range(n) if B[a][b]} for a in range(n)]
    order = sorted(range(n), key=lambda v: (-len(na[v]), v))
    mapping, used = {}, set()

    def extend(i):
        if i == n:
            return True
        v = order[i]
        for w in range(n):
            if w in used:
                continue
            ok = True
            for u, uw in mapping.items():
                if (u in na[v]) != (uw in nb[w]):
                    ok = False
                    break
                if len(na[u] & na[v]) != len(nb[uw] & nb[w]):
                    ok = False
                    break
            if not ok:
                continue
            mapping[v] = w
            used.add(w)
            if extend(i + 1):
                return True
            del mapping[v]
            used.discard(w)
        return False

    return dict(mapping) if extend(0) else None
