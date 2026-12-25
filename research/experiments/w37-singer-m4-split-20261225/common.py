"""Shared geometry / indexing helpers for w37-singer-m4-split-20261225.

Everything here is exact integer arithmetic over GF(7).  Three W(3,7) models
appear in the w37 lane, all with the SAME point indexing (canonical
lexicographic representatives of PG(3,7) points) but different symplectic
forms, hence different sets of isotropic lines and different line indices:

  * census  (w37-singer-class-resolved-census-20261205/class_census.py):
        form J = invariant form of the order-25 element g_a.  We show below
        that J is IDENTICAL for all five Singer classes a = 1,2,3,6,9, so
        points, lines and line indices are identical across the five classes.
  * wplane  (w37-3ovoid-plane-20261205/wplane.py, used by the satcl scripts):
        <x,y> = x0*y2 - x2*y0 + x1*y3 - x3*y1.  This is the indexing of Y0
        (output/dual_q7_m2.json) and of the two seed 2-covers.
  * w37geo  (w37-2covers-20261209/w37geo.py):
        B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2.  Same point order, another
        form; its line index i is a different geometric line from the wplane
        line i and from the census line i.

`change_of_basis` constructs an explicit T = P0 P_J^{-1} with T^T J0 T = J;
then x -> xT sends census lines to wplane lines and gives an explicit
400-element permutation between the two line numberings.  Only this
permutation lets one carry Y0 into the census indexing.
"""

from __future__ import annotations

import hashlib
import itertools
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
CENSUS_DIR = REPO / "research" / "experiments" / "w37-singer-class-resolved-census-20261205"
WPLANE_DIR = REPO / "research" / "experiments" / "w37-3ovoid-plane-20261205"
SATCL_DIR = REPO / "research" / "experiments" / "w37-3ovoid-satcl-20261205"
CENSUS_JSON = CENSUS_DIR / "output" / "class_resolved_census.json"
Y0_JSON = SATCL_DIR / "output" / "dual_q7_m2.json"

Q = 7
CLASSES = [1, 2, 3, 6, 9]          # coset reps of x -> 7x on (Z/25)^*, as in class_census.py
LINE_SIDE_COUNTS = {"0": 1, "1": 1, "2": 0, "3": 0, "4": 12,
                    "5": 0, "6": 0, "7": 1, "8": 1}
POINT_SIDE_COUNTS = {"0": 1, "1": 0, "2": 4, "3": 0, "4": 6,
                     "5": 0, "6": 4, "7": 0, "8": 1}


# ---------------------------------------------------------------- hashing / io

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def write_json(path, obj):
    Path(path).write_text(json.dumps(obj, indent=1, sort_keys=False) + "\n",
                          encoding="utf-8")


def census_module():
    p = str(CENSUS_DIR)
    if p not in sys.path:
        sys.path.insert(0, p)
    import class_census  # the tracked, unmodified census implementation
    return class_census


# ---------------------------------------------------------------- GF(7) linear algebra

def matmul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    return [[sum(A[i][k] * B[k][j] for k in range(m)) % Q for j in range(p)]
            for i in range(n)]


def matvec(A, v):
    return [sum(A[i][j] * v[j] for j in range(len(v))) % Q for i in range(len(A))]


def transpose(A):
    return [list(r) for r in zip(*A)]


def eye(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def inv7(A, mod=Q):
    """Inverse of a square matrix over GF(mod) by Gauss-Jordan; raises if singular."""
    n = len(A)
    M = [[x % mod for x in row] + [1 if i == j else 0 for j in range(n)]
         for i, row in enumerate(A)]
    for c in range(n):
        piv = next((i for i in range(c, n) if M[i][c] % mod), None)
        if piv is None:
            raise ValueError("singular matrix")
        M[c], M[piv] = M[piv], M[c]
        inv = pow(M[c][c], mod - 2, mod)
        M[c] = [(x * inv) % mod for x in M[c]]
        for i in range(n):
            if i != c and M[i][c] % mod:
                f = M[i][c]
                M[i] = [(M[i][k] - f * M[c][k]) % mod for k in range(2 * n)]
    return [row[n:] for row in M]


def bilinear(F, u, v):
    return sum(u[i] * F[i][j] * v[j] for i in range(4) for j in range(4)) % Q


def canon(v, q=Q):
    """Projective representative: first nonzero coordinate normalised to 1."""
    v = [int(c) % q for c in v]
    for c in v:
        if c:
            inv = pow(c, q - 2, q)
            return tuple((x * inv) % q for x in v)
    return None


JSTD = [[0, 1, 0, 0], [6, 0, 0, 0], [0, 0, 0, 1], [0, 0, 6, 0]]


def symplectic_basis(F):
    """P (columns) with P^T F P = JSTD for an alternating nondegenerate 4x4 F."""
    vecs = [v for v in itertools.product(range(Q), repeat=4) if any(v)]
    v0 = (1, 0, 0, 0)
    v1 = next(v for v in vecs if bilinear(F, v0, v) == 1)
    # orthogonal complement of span(v0, v1); all vectors, not just projective reps
    comp = [w for w in vecs
            if bilinear(F, v0, w) == 0 and bilinear(F, v1, w) == 0]
    v2 = comp[0]
    v3 = next(w for w in comp if bilinear(F, v2, w) == 1)
    P = [[v[i] for v in (v0, v1, v2, v3)] for i in range(4)]
    assert matmul(transpose(P), matmul(F, P)) == JSTD
    return P


def form_from_dot(dot):
    """Matrix F of a bilinear form given as dot(u, v)."""
    return [[dot([1 if k == i else 0 for k in range(4)],
                 [1 if k == j else 0 for k in range(4)]) % Q for j in range(4)]
            for i in range(4)]


# ---------------------------------------------------------------- census geometry

def rebuild_census():
    """Re-run the census geometry for all five Singer classes and verify N.

    Returns { 'quartic','zeta','classes': {a: {...}}, 'points','lines',... }.
    The points and lines are the canonical lex-ordered census objects; they
    coincide for all five classes (asserted).
    """
    cc = census_module()
    data = json.loads(CENSUS_JSON.read_text(encoding="utf-8"))
    f = tuple(data["quartic"])
    z = tuple(data["zeta"])
    classes = {}
    base_points = base_lines = base_through = base_B = None
    for a in CLASSES:
        h = cc.poly_powmod(z, a, f)
        g = cc.mult_matrix(h, f)
        assert cc.matpow(g, 25) == cc.eye(4) and cc.matpow(g, 5) != cc.eye(4)
        assert cc.charpoly(g) == data["charpolys"][str(a)]
        J, soldim = cc.invariant_form(g)
        assert soldim == data["results"][str(a)]["form_solution_dim"] == 2
        points, lines, through, B = cc.build_geometry(J)
        if base_points is None:
            base_points, base_lines, base_through, base_B = points, lines, through, B
        else:
            assert points == base_points and lines == base_lines
            assert through == base_through
        assert len(points) == 400 and len(lines) == 400
        assert all(len(L) == 8 for L in lines) and all(len(t) == 8 for t in through)
        idx = {p: i for i, p in enumerate(points)}

        def apply(v, g=g, idx=idx):
            w = matvec(g, v)
            for x in w:
                if x:
                    inv = pow(x, Q - 2, Q)
                    return tuple((inv * y) % Q for y in w)
            raise ValueError("zero image")

        perm = [idx[apply(p)] for p in points]
        assert sorted(perm) == list(range(400))
        porbs = cc.orbits(perm, 400)
        lmap = {frozenset(L): i for i, L in enumerate(lines)}
        lperm = [lmap[frozenset(perm[p] for p in L)] for L in lines]
        assert sorted(lperm) == list(range(400))
        lorbs = cc.orbits(lperm, 400)
        assert sorted(len(o) for o in porbs) == [25] * 16
        assert sorted(len(o) for o in lorbs) == [25] * 16
        N = [[sum(1 for L in lorbs[k] if porbs[j][0] in lines[L]) for j in range(16)]
             for k in range(16)]
        assert N == data["results"][str(a)]["N"]
        # N counts are constant on each line orbit and each point orbit
        for k in range(16):
            for j in range(16):
                assert all(sum(1 for L in lorbs[k] if p in lines[L]) == N[k][j]
                           for p in porbs[j])
                assert all(sum(1 for p in porbs[j] if p in lines[L]) == N[k][j]
                           for L in lorbs[k])
        # line-side and point-side census counts
        point_side, line_side = {}, {}
        for m in range(9):
            r = 2 * m
            point_side[str(m)] = sum(
                1 for comb in itertools.combinations(range(16), r)
                if all(sum(N[k][j] for j in comb) == m for k in range(16)))
            line_side[str(m)] = sum(
                1 for comb in itertools.combinations(range(16), r)
                if all(sum(N[k][j] for k in comb) == m for j in range(16)))
        assert point_side == data["results"][str(a)]["point_side"] == POINT_SIDE_COUNTS
        assert line_side == data["results"][str(a)]["line_side"] == LINE_SIDE_COUNTS
        classes[a] = {
            "a": a, "h": list(h), "g": g, "charpoly": cc.charpoly(g),
            "J": J, "perm": perm, "porbs": porbs, "lperm": lperm,
            "lorbs": lorbs, "N": N,
            "point_side": point_side, "line_side": line_side,
        }
    # identical geometry and orbits for all five classes
    base = classes[CLASSES[0]]
    for a in CLASSES[1:]:
        c = classes[a]
        assert c["J"] == base["J"]
        # g_a = g_1^a, so the permutations differ while their orbit partitions
        # (and the orbit order, which starts at the least unseen index) coincide.
        assert [sorted(o) for o in c["porbs"]] == [sorted(o) for o in base["porbs"]]
        assert [sorted(o) for o in c["lorbs"]] == [sorted(o) for o in base["lorbs"]]
        assert c["lperm"] != base["lperm"] or a == 1
        assert c["N"] == base["N"]
    # g_a is a power of g_1 (same cyclic subgroup of order 25)
    for a in CLASSES:
        assert classes[a]["g"] == matpow7(base["g"], a)
    return {
        "quartic": f, "zeta": z, "classes": classes,
        "J": base["J"], "points": base_points, "lines": base_lines,
        "through": base_through, "B": base_B,
    }


def matpow7(A, e):
    R = eye(len(A))
    B = [row[:] for row in A]
    while e:
        if e & 1:
            R = matmul(R, B)
        B = matmul(B, B)
        e >>= 1
    return R


def census_objects():
    """Return (points_lex, lines) of the census geometry, built once."""
    cc = census_module()
    # use cached class geometry: rebuild_census builds 5x; geometry is cheap enough
    data = json.loads(CENSUS_JSON.read_text(encoding="utf-8"))
    f = tuple(data["quartic"])
    z = tuple(data["zeta"])
    h = cc.poly_powmod(z, 1, f)
    g = cc.mult_matrix(h, f)
    J, _ = cc.invariant_form(g)
    points, lines, through, B = cc.build_geometry(J)
    return points, lines, through, B, J


# ---------------------------------------------------------------- wplane / w37geo models

def wplane_geometry():
    p = str(WPLANE_DIR)
    if p not in sys.path:
        sys.path.insert(0, p)
    import wplane
    geo = wplane.build(Q)
    J0 = form_from_dot(lambda u, v: wplane.dot(u, v, Q))
    return geo, J0


def w37geo_geometry():
    p = str(REPO / "research" / "experiments" / "w37-2covers-20261209")
    if p not in sys.path:
        sys.path.insert(0, p)
    import w37geo
    pts, index, lines = w37geo.build(Q)
    Jg = [[0, 1, 0, 0], [6, 0, 0, 0], [0, 0, 0, 1], [0, 0, 6, 0]]
    return pts, index, lines, Jg


def line_permutation(T, points, lines, target_points, target_lines):
    """Permutation p -> line index in target geometry for y = canon(T x).

    `points` are the source canonical points (same lex list as target_points);
    `lines` source tuples of point indices; `target_lines` target tuples.
    Returns (point_map, line_map) where line_map[i] is the target line index.
    """
    t_index = {tuple(p): i for i, p in enumerate(target_points)}
    point_map = []
    for p in points:
        y = canon(matvec(T, p))
        assert y in t_index, (p, y)
        point_map.append(t_index[y])
    t_line_index = {tuple(sorted(L)): i for i, L in enumerate(target_lines)}
    line_map = []
    for L in lines:
        key = tuple(sorted(point_map[p] for p in L))
        assert key in t_line_index, L
        line_map.append(t_line_index[key])
    assert sorted(line_map) == list(range(len(target_lines)))
    return point_map, line_map


def change_of_basis(F_to, F_from):
    """T with T^T F_to T = F_from (maps F_from-isotropic lines to F_to lines)."""
    P_from = symplectic_basis(F_from)
    P_to = symplectic_basis(F_to)
    T = matmul(P_to, inv7(P_from))
    assert matmul(transpose(T), matmul(F_to, T)) == F_from
    return T


# ---------------------------------------------------------------- certificates / verification

def load_point_hist(lines, chosen):
    c = [0] * 400
    for li in chosen:
        for p in lines[li]:
            c[p] += 1
    return dict(sorted(Counter(c).items()))


def verify_cover(lines, chosen, m):
    """Exact check: len, distinctness, validity of line indices, point loads."""
    chosen = list(chosen)
    if len(chosen) != len(set(chosen)):
        return False, {"distinct": False}
    if any(not (0 <= li < len(lines)) for li in chosen):
        return False, {"range": False}
    if any(len(lines[li]) != 8 or len(set(lines[li])) != 8 for li in chosen):
        return False, {"line_size": False}
    hist = load_point_hist(lines, chosen)
    return hist == {m: 400}, {"size": len(chosen), "point_load_hist": hist}
