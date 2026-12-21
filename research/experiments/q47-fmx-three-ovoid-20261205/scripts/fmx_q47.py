#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
An explicit 3-ovoid of Q(4,7) from the Feng-Momihara-Xiang closed form
(Feng-Momihara-Xiang, JCTA 140 (2016) 97-111, Theorem 3, specialised to q = 7;
it reproduces Bamberg-Law-Penttila, Combinatorica 29 (2009) 1-17, Section 8, Example 5)
and -- as a bonus -- its dualisation to an explicit 3-cover of W(3,7).

ENCODINGS (exact integer arithmetic, no floating point, no external packages)
-----------------------------------------------------------------------------
GF(7)      : the integers 0..6 modulo 7.
GF(49)     : GF(7)[t]/(t^2 - 3)   (t^2 = 3, 3 is a non-square mod 7, so this is a field).
             u + v*t  is encoded as the pair (u, v).
             Frobenius  y |-> y^7 = u - v t,  i.e. (u,v) |-> (u,-v).
             Norm       y^(q+1) = y*y^7 = u^2 - 3 v^2 in GF(7).
V          : GF(7) x GF(7) x GF(49) x GF(7), coordinates (x1, x2, y, z).
             A vector is the 5-tuple (x1, x2, u, v, z) with y = u + v*t.
PG(V)      : projective points are normalised 5-tuples (multiply by GF(7)^*, i.e. put the
             FIRST non-zero entry, in the order x1,x2,u,v,z, equal to 1).
quadric    : f(x1,x2,y,z) = x1*x2 + y^8 - z^2 = x1*x2 + u^2 - 3 v^2 - z^2,
             Q(4,7) = { <v> : f(v) = 0 }.   (400 points, 400 lines, 8 points per line.)
polar form : B(p,q) = p1 q2 + p2 q1 + 2(p_u q_u - 3 p_v q_v) - 2 p_z q_z, which equals
             f(p+q) - f(p) - f(q); lines are the 2-spaces all of whose points satisfy f = 0.
W(3,7)     : W = GF(7)^4 with  <x,y> = x1 y2 - x2 y1 + x3 y4 - x4 y3.
             points = 1-spaces of W = normalised 4-tuples (first non-zero entry = 1);
             lines  = totally isotropic 2-spaces, encoded as [u, v] = their reduced row
                      echelon basis (canonical, so the encoding is unique).
             Klein coordinates (x12,x13,x14,x23,x24,x34), x_ij = u_i v_j - u_j v_i;
             Klein quadric Q_K(x) = x12 x34 - x13 x24 + x14 x23 = 0 (decomposable 2-forms).

USAGE
    python fmx_q47.py --selftest     # field axioms + quadric point count, then exit
    python fmx_q47.py                # full run, writes output/three_ovoid.json (+ w37_dual.json)
"""

from __future__ import annotations

import argparse
import itertools
import json
import os
import sys
from collections import Counter, deque

MOD = 7

# ======================================================================================
# GF(7)
# ======================================================================================

SQ7 = {1, 2, 4}          # the non-zero squares of GF(7)
NSQ7 = {3, 5, 6}         # the non-squares of GF(7)
SQRT7 = {}
for _s in range(1, 7):
    SQRT7.setdefault(_s * _s % 7, []).append(_s)


def inv7(a):
    a %= 7
    if a == 0:
        raise ZeroDivisionError("0 has no inverse in GF(7)")
    return pow(a, 5, 7)          # a^5 = a^{-1}, as a^6 = 1 for a != 0


# ======================================================================================
# GF(49) = GF(7)[t]/(t^2-3);  the element (u,v) means u + v t
# ======================================================================================

def f49_add(x, y):
    return ((x[0] + y[0]) % 7, (x[1] + y[1]) % 7)


def f49_mul(x, y):
    u, v = x
    s, w = y
    return ((u * s + 3 * v * w) % 7, (u * w + v * s) % 7)


def f49_norm(x):
    """y^(q+1) = y * y^7 = u^2 - 3 v^2, an element of GF(7)."""
    return (x[0] * x[0] - 3 * x[1] * x[1]) % 7


def f49_frob(x):
    """y |-> y^7, i.e. t |-> -t."""
    return (x[0], (-x[1]) % 7)


def f49_inv(x):
    n = f49_norm(x)
    if n == 0:
        raise ZeroDivisionError("0 has no inverse in GF(49)")
    ni = inv7(n)
    return ((x[0] * ni) % 7, ((-x[1]) * ni) % 7)


def f49_pow(x, n):
    if n < 0:
        return f49_pow(f49_inv(x), -n)
    r, b = (1, 0), x
    while n:
        if n & 1:
            r = f49_mul(r, b)
        b = f49_mul(b, b)
        n >>= 1
    return r


F49 = [(u, v) for u in range(7) for v in range(7)]
F49_STAR = [y for y in F49 if y != (0, 0)]

# ======================================================================================
# V = GF(7)^2 x GF(49) x GF(7);  a vector is (x1, x2, u, v, z) with y = u + v t
# ======================================================================================

DIM = 5


def f_quad(vec):
    """f(x1,x2,y,z) = x1 x2 + y^8 - z^2  in GF(7)."""
    x1, x2, u, v, z = vec
    return (x1 * x2 + (u * u - 3 * v * v) - z * z) % 7


def b_polar(p, q):
    """The polar form of f:  B(p,q) = f(p+q) - f(p) - f(q)  (mod 7)."""
    p1, p2, pu, pv, pz = p
    q1, q2, qu, qv, qz = q
    return (p1 * q2 + p2 * q1 + 2 * (pu * qu - 3 * pv * qv) - 2 * pz * qz) % 7


def norm_pt(vec):
    """Normalise a non-zero 5-tuple projectively (quotient by GF(7)^*)."""
    for x in vec:
        if x % 7:
            s = inv7(x)
            return tuple((c * s) % 7 for c in vec)
    raise ValueError("normalisation of the zero vector")


def addv(a, b):
    return tuple((x + y) % 7 for x, y in zip(a, b))


def scalev(l, a):
    return tuple((l * x) % 7 for x in a)


def addn(a, b, n):
    return tuple((x + y) % 7 for x, y in zip(a, b))


# ======================================================================================
# 5x5 matrices over GF(7)
# ======================================================================================

IDENT = tuple(tuple(1 if i == j else 0 for j in range(DIM)) for i in range(DIM))


def mat_vec(M, v):
    return tuple(sum(M[i][j] * v[j] for j in range(DIM)) % 7 for i in range(DIM))


def mat_mul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(DIM)) % 7 for j in range(DIM))
                 for i in range(DIM))


def mat_transpose(M):
    return tuple(tuple(M[j][i] for j in range(DIM)) for i in range(DIM))


def mat_inv(M):
    """Gauss-Jordan inverse of a square matrix over GF(7)."""
    n = len(M)
    A = [list(row) + [1 if i == j else 0 for j in range(n)] for i, row in enumerate(M)]
    for col in range(n):
        piv = next((r for r in range(col, n) if A[r][col] % 7), None)
        if piv is None:
            raise ValueError("singular matrix")
        A[col], A[piv] = A[piv], A[col]
        s = inv7(A[col][col])
        A[col] = [(c * s) % 7 for c in A[col]]
        for r in range(n):
            if r != col and A[r][col] % 7:
                k = A[r][col]
                A[r] = [(a - k * b) % 7 for a, b in zip(A[r], A[col])]
    return tuple(tuple(row[n:]) for row in A)


def det7(M):
    n = len(M)
    A = [list(r) for r in M]
    det = 1
    for col in range(n):
        piv = next((r for r in range(col, n) if A[r][col] % 7), None)
        if piv is None:
            return 0
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            det = -det
        det = det * A[col][col] % 7
        s = inv7(A[col][col])
        A[col] = [(c * s) % 7 for c in A[col]]
        for r in range(col + 1, n):
            if A[r][col] % 7:
                k = A[r][col]
                A[r] = [(a - k * b) % 7 for a, b in zip(A[r], A[col])]
    return det % 7


def mat_of_quadform(fn=lambda v: f_quad(v), n=DIM):
    """The symmetric matrix A with fn(v) = v^T A v and A[k][l] = B(e_k,e_l)/2."""
    half = inv7(2)
    A = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            ei = tuple(1 if k == i else 0 for k in range(n))
            ej = tuple(1 if k == j else 0 for k in range(n))
            A[i][j] = ((fn(addn(ei, ej, n)) - fn(ei) - fn(ej)) % 7) * half % 7
    return tuple(tuple(r) for r in A)


def is_isometry(T, Ag, Af):
    """Check T^T Ag T == Af."""
    n = len(Ag)
    for i in range(n):
        for j in range(n):
            lhs = sum(T[a][i] * Ag[a][b] * T[b][j] for a in range(n) for b in range(n)) % 7
            rhs = Af[i][j] % 7
            if lhs != rhs:
                return False
    return True


# ======================================================================================
# the group A = <H, sigma, tau>
# ======================================================================================

def gen_H(beta, w):
    """(x1,x2,y,z) |-> (x1 beta, x2 beta^{-1}, w y, w^4 z)."""
    a, b = w
    w4 = f49_pow(w, 4)
    assert w4[1] == 0, "w^4 must lie in GF(7) when w^8 = 1"
    M = [[0] * 5 for _ in range(5)]
    M[0][0] = beta % 7
    M[1][1] = inv7(beta)
    M[2][2] = a
    M[2][3] = (3 * b) % 7            # (a+bt)(u+vt) = (au+3bv) + (bu+av) t
    M[3][2] = b
    M[3][3] = a
    M[4][4] = w4[0]
    return tuple(tuple(r) for r in M)


def gen_sigma():
    """(x1,x2,y,z) |-> (x1, x2, -(y^7), z):   y^7 = u - v t, so -(y^7) = -u + v t."""
    M = [[0] * 5 for _ in range(5)]
    M[0][0] = 1
    M[1][1] = 1
    M[2][2] = (-1) % 7
    M[3][3] = 1
    M[4][4] = 1
    return tuple(tuple(r) for r in M)


def gen_tau():
    """(x1,x2,y,z) |-> (x2, x1, y, -z)."""
    M = [[0] * 5 for _ in range(5)]
    M[0][1] = 1
    M[1][0] = 1
    M[2][2] = 1
    M[3][3] = 1
    M[4][4] = (-1) % 7
    return tuple(tuple(r) for r in M)


def eighth_roots_of_unity():
    return sorted(w for w in F49_STAR if f49_pow(w, 8) == (1, 0))


def group_closure(gens):
    seen = {IDENT}
    q = deque([IDENT])
    while q:
        g = q.popleft()
        for h in gens:
            gh = mat_mul(g, h)
            if gh not in seen:
                seen.add(gh)
                q.append(gh)
    return sorted(seen)


def build_group():
    roots = eighth_roots_of_unity()
    assert len(roots) == 8, f"expected 8 eighth roots of unity, found {len(roots)}"
    gens = [gen_H(beta, w) for beta in (1, 2, 4) for w in roots]
    gens.append(gen_sigma())
    gens.append(gen_tau())
    return gens, group_closure(gens)


def orbit(group, p):
    return frozenset(norm_pt(mat_vec(M, p)) for M in group)


# ======================================================================================
# the generalised quadrangle Q(4,7)
# ======================================================================================

def quadric_points():
    pts = set()
    for vec in itertools.product(range(7), repeat=5):
        if not any(vec):
            continue
        p = norm_pt(vec)
        if p in pts:
            continue
        if f_quad(p) == 0:
            pts.add(p)
    return sorted(pts)


def quadric_lines(points):
    """All 2-spaces of V contained in Q(4,7), as sorted 8-tuples of points."""
    pts = list(points)
    lines = {}
    for i, p in enumerate(pts):
        for q in pts[i + 1:]:
            if b_polar(p, q) != 0:
                continue
            line = {p, q}
            for lam in range(1, 7):
                line.add(norm_pt(tuple((p[k] + lam * q[k]) % 7 for k in range(5))))
            lines[frozenset(line)] = None
    return [tuple(sorted(k)) for k in lines]


# ======================================================================================
# linear algebra over GF(7) (used by the W(3,7) dualisation)
# ======================================================================================

def nullspace(rows, ncols):
    """A basis of {x : rows . x = 0} over GF(7)."""
    A = [[c % 7 for c in r] for r in rows]
    nrows = len(A)
    piv_cols, r = [], 0
    for c in range(ncols):
        piv = next((i for i in range(r, nrows) if A[i][c]), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        s = inv7(A[r][c])
        A[r] = [(x * s) % 7 for x in A[r]]
        for i in range(nrows):
            if i != r and A[i][c]:
                k = A[i][c]
                A[i] = [(a - k * b) % 7 for a, b in zip(A[i], A[r])]
        piv_cols.append(c)
        r += 1
        if r == nrows:
            break
    basis = []
    for fc in [c for c in range(ncols) if c not in piv_cols]:
        x = [0] * ncols
        x[fc] = 1
        for i, pc in enumerate(piv_cols):
            x[pc] = (-A[i][fc]) % 7
        basis.append(tuple(x))
    return basis


def rref_basis(vecs):
    """The reduced row echelon basis of the span of vecs over GF(7), sorted."""
    n = len(vecs[0])
    rows = [[c % 7 for c in v] for v in vecs]
    used = []
    for col in range(n):
        for i, row in enumerate(rows):
            if i in used or not row[col]:
                continue
            s = inv7(row[col])
            row = [(x * s) % 7 for x in row]
            for j in range(len(rows)):
                if j != i and rows[j][col]:
                    k = rows[j][col]
                    rows[j] = [(a - k * b) % 7 for a, b in zip(rows[j], row)]
            rows[i] = row
            used.append(i)
            break
    return sorted(tuple(rows[i]) for i in used)


def reduce_by(basis, w):
    """Reduce the vector w by an rref basis (one pass suffices)."""
    w = list(w)
    for b in basis:
        piv = next((i for i, x in enumerate(b) if x % 7), None)
        if piv is None:
            continue
        if w[piv] % 7:
            k = w[piv] * inv7(b[piv]) % 7
            w = [(a - k * c) % 7 for a, c in zip(w, b)]
    return w


def in_span(basis, w):
    return not any(reduce_by(basis, w))


def meet_of_two_2spaces(b1, b2):
    """The unique 1-space in the intersection of two distinct 2-spaces of GF(7)^4.

    The unknowns are (c1,c2,d1,d2); one equation per coordinate k:
        c1 b1[0][k] + c2 b1[1][k] - d1 b2[0][k] - d2 b2[1][k] = 0.
    """
    rows = [[b1[0][k], b1[1][k], (-b2[0][k]) % 7, (-b2[1][k]) % 7] for k in range(4)]
    ns = nullspace(rows, 4)
    if len(ns) != 1:
        raise ValueError("the two 2-spaces do not meet in a unique point")
    c1, c2, d1, d2 = ns[0]
    w = tuple((c1 * b1[0][i] + c2 * b1[1][i]) % 7 for i in range(4))
    w2 = tuple((d1 * b2[0][i] + d2 * b2[1][i]) % 7 for i in range(4))
    assert norm4(w) == norm4(w2), "inconsistent intersection"
    return norm4(w)


# ======================================================================================
# W(3,7) and the Klein correspondence
# ======================================================================================

PLUCK = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
PLUCK_INDEX = {p: i for i, p in enumerate(PLUCK)}


def symp(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % 7


def norm4(v):
    for x in v:
        if x % 7:
            s = inv7(x)
            return tuple((c * s) % 7 for c in v)
    raise ValueError("zero vector in GF(7)^4")


def norm6(v):
    for x in v:
        if x % 7:
            s = inv7(x)
            return tuple((c * s) % 7 for c in v)
    raise ValueError("zero 6-vector")


def klein_coords(u, v):
    return tuple((u[i] * v[j] - u[j] * v[i]) % 7 for i, j in PLUCK)


def klein_Q(x):
    return (x[0] * x[5] - x[1] * x[4] + x[2] * x[3]) % 7


def w37_points():
    return sorted({norm4(v) for v in itertools.product(range(7), repeat=4) if any(v)})


def lagrangian_of_klein(x):
    """For a point x of the Klein quadric with x12 + x34 = 0, the Lagrangian 2-space
    {w in W : w ^ x = 0} of W (a line of W(3,7))."""
    idx3 = {(0, 1, 2): 0, (0, 1, 3): 1, (0, 2, 3): 2, (1, 2, 3): 3}
    M = [[0] * 4 for _ in range(4)]        # M[i][t]: coefficient of e_t in e_i ^ x
    for i in range(4):
        for j in range(4):
            for k in range(j + 1, 4):
                trip = [i, j, k]
                if len(set(trip)) < 3:
                    continue
                coef = x[PLUCK_INDEX[(j, k)]]
                if not coef:
                    continue
                srt = sorted(trip)
                inv = sum(1 for a in range(3) for b in range(a + 1, 3) if trip[a] > trip[b])
                sign = -1 if inv % 2 else 1
                t = idx3[tuple(srt)]
                M[i][t] = (M[i][t] + sign * coef) % 7
    rows = [[M[i][t] for i in range(4)] for t in range(4)]
    ns = nullspace(rows, 4)
    assert len(ns) == 2, f"w ^ x must have a 2-dimensional kernel, got {len(ns)}"
    return rref_basis(list(ns))


def points_of_W_line(b):
    out = set()
    for lam in range(7):
        for mu in range(7):
            if lam == 0 and mu == 0:
                continue
            out.add(norm4(tuple((lam * b[0][i] + mu * b[1][i]) % 7 for i in range(4))))
    return out


def klein_section_points():
    """The 400 points of H cap Q_K, H = {x : x12 + x34 = 0}, as normalised 5-tuples
    (x12,x13,x14,x23,x24); the sixth coordinate is x34 = -x12."""
    pts = set()
    for x in itertools.product(range(7), repeat=5):
        if not any(x):
            continue
        p, q, r, s, t = x
        if (-p * p - q * t + r * s) % 7:
            continue
        # normalise in the 5 coordinates
        for c in x:
            if c % 7:
                si = inv7(c)
                pts.add(tuple((cc * si) % 7 for cc in x))
                break
    return sorted(pts)


def klein6(x5):
    return norm6((x5[0], x5[1], x5[2], x5[3], x5[4], (-x5[0]) % 7))


# ======================================================================================
# Lagrange diagonalisation, normalised diagonal form, and isometries
# ======================================================================================

def diagonalise(G):
    """An orthogonal basis (list of vectors) for the symmetric form with matrix G."""
    n = len(G)

    def B(v, w):
        return sum(v[i] * G[i][j] * w[j] for i in range(n) for j in range(n)) % 7

    basis_vecs = [tuple(1 if i == k else 0 for i in range(n)) for k in range(n)]
    ortho = []
    while basis_vecs:
        k = len(basis_vecs)
        Gram = [[B(basis_vecs[i], basis_vecs[j]) for j in range(k)] for i in range(k)]
        v = None
        for i in range(k):
            if Gram[i][i] % 7:
                v = basis_vecs[i]
                break
        if v is None:
            for i in range(k):
                for j in range(i + 1, k):
                    if Gram[i][j] % 7:
                        v = addv(basis_vecs[i], basis_vecs[j])
                        break
                if v is not None:
                    break
        if v is None:
            raise ValueError("degenerate form: no vector of non-zero norm")
        ortho.append(v)
        rows = [[B(u, v) for u in basis_vecs]]
        ns = nullspace(rows, len(basis_vecs))
        basis_vecs = [tuple(sum(c * u[i] for c, u in zip(coeffs, basis_vecs)) % 7
                            for i in range(n)) for coeffs in ns]
    return ortho


def canon_diag(G):
    """Columns (a basis) and the canonical diagonal with entries in {1,3}."""
    n = len(G)
    cols = diagonalise(G)
    D, out = [], []
    for c in cols:
        d = sum(c[a] * G[a][b] * c[b] for a in range(n) for b in range(n)) % 7
        target = 1 if d in SQ7 else 3
        s = SQRT7[target * inv7(d) % 7][0]
        out.append(scalev(s, c))
        D.append(target)
    for i in range(n):
        for j in range(n):
            lhs = sum(out[i][a] * G[a][b] * out[j][b] for a in range(n) for b in range(n)) % 7
            assert lhs == (D[i] if i == j else 0), "canonical diagonalisation failed"
    return out, D


def cols_to_matrix(cols):
    """The matrix whose k-th column is cols[k] (so e_k |-> cols[k])."""
    n = len(cols[0])
    return tuple(tuple(cols[k][i] for k in range(n)) for i in range(n))


# ======================================================================================
# self test: field axioms, quadratic form, quadric point count
# ======================================================================================

def selftest(verbose=True):
    checks = []

    def chk(name, cond, detail=""):
        checks.append({"name": name, "ok": bool(cond), "detail": str(detail)})
        if verbose:
            print(("[PASS] " if cond else "[FAIL] ") + name + (f"   -> {detail}" if detail != "" else ""))

    # ---- GF(7) ----
    chk("GF(7): multiplication commutative", all(a * b % 7 == b * a % 7 for a in range(7) for b in range(7)))
    chk("GF(7): multiplication associative",
        all(((a * b) % 7) * c % 7 == (a * ((b * c) % 7)) % 7
            for a in range(7) for b in range(7) for c in range(7)))
    chk("GF(7): distributivity",
        all((a * (b + c)) % 7 == (a * b + a * c) % 7 for a in range(7) for b in range(7) for c in range(7)))
    chk("GF(7): every non-zero element is invertible", all(inv7(a) * a % 7 == 1 for a in range(1, 7)))

    # ---- GF(49) ----
    t = (0, 1)
    chk("GF(49): t^2 = 3", f49_mul(t, t) == (3, 0), f"t^2 = {f49_mul(t, t)}")
    chk("GF(49): X^2-3 has no root in GF(7), so the quotient ring is a field",
        not any((x * x - 3) % 7 == 0 for x in range(7)))
    chk("GF(49): multiplication commutative", all(f49_mul(x, y) == f49_mul(y, x) for x in F49 for y in F49))
    chk("GF(49): multiplication associative (all 49^3 = 117649 triples)",
        all(f49_mul(f49_mul(x, y), z) == f49_mul(x, f49_mul(y, z))
            for x in F49 for y in F49 for z in F49))
    chk("GF(49): distributivity (all 117649 triples)",
        all(f49_mul(x, f49_add(y, z)) == f49_add(f49_mul(x, y), f49_mul(x, z))
            for x in F49 for y in F49 for z in F49))
    chk("GF(49): every non-zero element is invertible", all(f49_mul(x, f49_inv(x)) == (1, 0) for x in F49_STAR))
    chk("GF(49): 0 and 1 behave", all(f49_mul(x, (0, 0)) == (0, 0) and f49_mul(x, (1, 0)) == x for x in F49))

    # ---- Frobenius and norm ----
    ok = all(f49_frob(f49_add(x, y)) == f49_add(f49_frob(x), f49_frob(y)) for x in F49 for y in F49)
    ok = ok and all(f49_frob(f49_mul(x, y)) == f49_mul(f49_frob(x), f49_frob(y)) for x in F49 for y in F49)
    ok = ok and all(f49_frob(x) == f49_pow(x, 7) for x in F49)
    ok = ok and all(f49_frob(x) == x for x in [(a, 0) for a in range(7)])
    chk("GF(49): y |-> y^7 is an automorphism fixing GF(7) (and equals the Frobenius)", ok)
    chk("GF(49): the norm u^2-3v^2 is multiplicative",
        all(f49_norm(f49_mul(x, y)) == f49_norm(x) * f49_norm(y) % 7 for x in F49 for y in F49))
    chk("GF(49): y^8 = Norm(y) = y*y^7 lies in GF(7)",
        all(f49_norm(x) == f49_pow(x, 8)[0] and f49_pow(x, 8)[1] == 0 for x in F49))
    fib = Counter(f49_norm(y) for y in F49_STAR)
    chk("GF(49): the norm is onto GF(7)^*, every fibre has size 8",
        set(fib) == set(range(1, 7)) and set(fib.values()) == {8}, dict(sorted(fib.items())))
    chk("GF(49): there are exactly 8 eighth roots of unity", len(eighth_roots_of_unity()) == 8)

    # ---- the quadratic form ----
    # f(.+.)-f(.)-f(.) is bilinear, so it suffices to test all pairs of basis vectors;
    # a deterministic sample of 343 vectors (7^3 combinations) is tested as well.
    basis = [tuple(1 if k == i else 0 for k in range(5)) for i in range(5)]
    sample = [(a, b, c, d, 6) for a in range(7) for b in range(7) for c in range(7) for d in range(1)]
    sample += basis
    chk("polar form satisfies B(x,y) = f(x+y)-f(x)-f(y) on all 25 basis pairs "
        "and on a 348-vector sample (348^2 pairs)",
        all(b_polar(x, y) == (f_quad(addv(x, y)) - f_quad(x) - f_quad(y)) % 7
            for x in sample for y in sample))
    chk("polar form is symmetric", all(b_polar(x, y) == b_polar(y, x) for x in sample for y in sample))
    Af = mat_of_quadform()
    chk("Gram matrix A_f reproduces f",
        all(sum(x[i] * Af[i][j] * x[j] for i in range(5) for j in range(5)) % 7 == f_quad(x) for x in sample))
    chk("B is non-degenerate (det A_f != 0), so Q(4,7) is a non-degenerate quadric",
        det7(Af) != 0, f"det = {det7(Af)}")

    # ---- point counts ----
    all_pts = {norm_pt(v) for v in itertools.product(range(7), repeat=5) if any(v)}
    chk("|PG(4,7)| = 1+7+49+343+2401 = 2801", len(all_pts) == 2801, len(all_pts))
    Q = quadric_points()
    chk("|Q(4,7)| = (q+1)(q^2+1) = 400", len(Q) == 400, len(Q))
    chk("every point of Q(4,7) satisfies f = 0", all(f_quad(p) == 0 for p in Q))
    chk("theory: 3 * 400 / 8 = 150 points are needed for a 3-ovoid", 3 * 400 // 8 == 150)

    fails = [c for c in checks if not c["ok"]]
    if verbose:
        print()
        print(f"selftest: {len(checks) - len(fails)}/{len(checks)} checks passed")
    if fails:
        raise SystemExit("SELFTEST FAILED: " + "; ".join(c["name"] for c in fails))
    return checks


# ======================================================================================
# the FMX construction
# ======================================================================================

def build_S():
    """FMX equation (2.1), a = 1, z = 1:

        S = { <(x1,x2,y,1)> : 1 + a^2 x1 x2 is a non-zero square of GF(7), x1 x2 y != 0 }

    Two counts are returned and reported:
      * the vectors (x1,x2,y,1) satisfying the algebraic conditions, without requiring
        the point to lie on the quadric -- 576 of them at q = 7;
      * the members that are points of Q(4,7) -- 48 of them, matching (q-5)(q^2-1)/2.
        These are the points of S (M is a set of points of Q(4,7), so nothing else can
        be a member).  The reps are returned in the z = 1 chart and also normalised.
    """
    raw, on_Q = [], []
    for x1 in range(1, 7):
        for x2 in range(1, 7):
            if (1 + x1 * x2) % 7 not in SQ7:
                continue
            for y in F49_STAR:
                p = (x1, x2, y[0], y[1], 1)
                raw.append(p)
                if f_quad(p) == 0:
                    on_Q.append(p)
    raw = sorted(set(raw))
    reps = sorted(set(on_Q))
    pts = sorted({norm_pt(p) for p in reps})
    assert len(pts) == len(reps), "two members of S are the same projective point"
    return raw, reps, pts


# ======================================================================================
# main
# ======================================================================================

def main(argv=None):
    ap = argparse.ArgumentParser(description="FMX 3-ovoid of Q(4,7) and its 3-cover of W(3,7)")
    ap.add_argument("--selftest", action="store_true",
                    help="re-derive the field axioms and the quadric point count, then exit")
    ap.add_argument("--out", default=None, help="output directory (default ../output)")
    ap.add_argument("--no-dual", action="store_true", help="skip the W(3,7) dualisation")
    args = ap.parse_args(argv)

    here = os.path.dirname(os.path.abspath(__file__))
    outdir = args.out or os.path.join(os.path.dirname(here), "output")
    os.makedirs(outdir, exist_ok=True)

    if args.selftest:
        selftest(verbose=True)
        print("\nOK: all selftest assertions hold.")
        return 0

    print("=" * 78)
    print("Feng-Momihara-Xiang 3-ovoid of Q(4,7)   (a = 1, d = 3, mu = 3 + t)")
    print("=" * 78)

    checks = []

    def chk(name, cond, detail=""):
        checks.append({"name": name, "ok": bool(cond), "detail": str(detail)})
        print(("[PASS] " if cond else "[FAIL] ") + name + (f"   -> {detail}" if detail != "" else ""))
        return bool(cond)

    # ------------------------------------------------------------- quadric and lines
    print("\n-- Q(4,7) " + "-" * 67)
    Q = quadric_points()
    Qset = set(Q)
    chk("|Q(4,7)| = 400", len(Q) == 400, len(Q))
    lines = quadric_lines(Q)
    chk("the number of lines of Q(4,7) is 400", len(lines) == 400, len(lines))
    chk("every line carries q+1 = 8 points", all(len(L) == 8 for L in lines),
        sorted({len(L) for L in lines}))
    thru = Counter(p for L in lines for p in L)
    chk("8 lines pass through every point", len(thru) == 400 and set(thru.values()) == {8},
        sorted(set(thru.values())))
    chk("every point of every line lies on the quadric", all(set(L) <= Qset for L in lines))

    # ------------------------------------------------------------------- the group A
    print("\n-- the group A = <H, sigma, tau> " + "-" * 44)
    gens, A = build_group()
    Hset = {gen_H(b, w) for b in (1, 2, 4) for w in eighth_roots_of_unity()}
    chk("|H| = 3 * 8 = 24 (the action on V is faithful)", len(Hset) == 24, len(Hset))
    chk("|A| = |<H, sigma, tau>| = 96", len(A) == 96, len(A))
    Af = mat_of_quadform()
    chk("every element of A preserves f (M^T A_f M = A_f), hence acts on Q(4,7)",
        all(is_isometry(M, Af, Af) for M in A))
    chk("A permutes the 400 points of Q(4,7)",
        all(norm_pt(mat_vec(M, p)) in Qset for M in A for p in Q))

    seen, orb_decomp = set(), Counter()
    for p in Q:
        if p in seen:
            continue
        o = orbit(A, p)
        seen |= o
        orb_decomp[len(o)] += 1
    print(f"       A-orbits on Q(4,7): sizes {dict(sorted(orb_decomp.items()))}, "
          f"total {sum(k * v for k, v in orb_decomp.items())}")

    # --------------------------------------------------------------------- the set S
    print("\n-- S (FMX (2.1) with a = 1, z = 1) " + "-" * 39)
    S_raw, S_reps, S = build_S()
    print(f"       algebraic conditions alone        : {len(S_raw)} vectors")
    print(f"       vectors that lie on Q(4,7)        : {len(S_reps)} (= |S|, projectively distinct)")
    chk("|S| = (q-5)(q^2-1)/2 = 48 at q = 7", len(S) == 48, len(S))
    chk("S consists of points of Q(4,7)", set(S) <= Qset)
    chk("S has z = 1 and x1 x2 != 0 in the z = 1 chart",
        all(p[4] == 1 and p[0] * p[1] % 7 for p in S_reps))
    norms = Counter((p[2] * p[2] - 3 * p[3] * p[3]) % 7 for p in S_reps)
    prods = Counter(p[0] * p[1] % 7 for p in S_reps)
    print(f"       derived characterisation: Norm(y) in {dict(norms)}, x1*x2 in {dict(prods)}")
    chk("S = { x1 x2 = 3, Norm(y) = -2 = 5 } (forced by f = 0 together with the square condition)",
        set(norms) == {5} and set(prods) == {3})

    # ------------------------------------------------------------------- the 3-ovoid
    print("\n-- M = S united with four A-orbits " + "-" * 43)
    a, d = 1, 3
    chk("d^2 = a^{-2} + 1 = 2", (d * d - (inv7(a * a) + 1)) % 7 == 0, f"d = {d}, d^2 = {d * d % 7}")
    mus = [y for y in F49_STAR if f49_pow(y, 8) == (6, 0)]
    mu = (3, 1)
    chk("mu = 3 + t has mu^8 = -1", f49_pow(mu, 8) == (6, 0),
        f"mu^8 = {f49_pow(mu, 8)}; {len(mus)} solutions of y^8 = -1, first = {mus[0]}")

    reps = [
        ("O.1  (1,0,1,1)", (1, 0, 1, 0, 1), 48),
        ("O.2  (1,1,mu,0)", (1, 1, mu[0], mu[1], 0), 24),
        ("O.3  (1,1,0,1)", (1, 1, 0, 0, 1), 6),
        ("O.4  (-1,1,ad,a)", ((-1) % 7, 1, (a * d) % 7, 0, a % 7), 24),
    ]
    predicted = [r[2] for r in reps]
    orbit_data, U = [], set()
    for label, p, pred in reps:
        fv = f_quad(p)
        o = orbit(A, p)
        U |= o
        orbit_data.append({"label": label, "representative": list(p), "f_value": fv,
                           "orbit_size": len(o), "predicted": pred})
        print(f"       {label:16s} f = {fv}, |orbit| = {len(o):3d}   (predicted {pred})")
    chk("all four listed representatives are points of Q(4,7) (f = 0)",
        all(o["f_value"] == 0 for o in orbit_data))
    chk("the orbit lengths are 48, 24, 6, 24 as predicted at q = 7",
        [o["orbit_size"] for o in orbit_data] == predicted,
        [o["orbit_size"] for o in orbit_data])
    chk("the four orbits are pairwise disjoint", len(U) == sum(predicted), len(U))
    chk("the four orbits are disjoint from S", not (U & set(S)))

    M = sorted(U | set(S))
    chk("|M| = 48 + 48 + 24 + 6 + 24 = 150", len(M) == 150, len(M))
    chk("every point of M is a point of Q(4,7)", set(M) <= Qset)

    # ------------------------------------------------------------------ verification
    print("\n-- verification: |L cap M| = 3 for all 400 lines " + "-" * 31)
    Mset = set(M)
    hist = Counter(len(Mset & set(L)) for L in lines)
    print(f"       line-intersection histogram: {dict(sorted(hist.items()))}")
    chk("histogram = {3: 400}: M is a 3-ovoid of Q(4,7)", dict(hist) == {3: 400},
        dict(sorted(hist.items())))
    chk("each point of M lies on 8 lines of Q(4,7) (consistency)",
        all(thru[p] == 8 for p in M))
    comp_hist = Counter(len((Qset - Mset) & set(L)) for L in lines)
    chk("the complement is a 5-ovoid (histogram {5: 400}), as it must be",
        dict(comp_hist) == {5: 400}, dict(sorted(comp_hist.items())))
    chk("S is a single A-orbit of size 48", orbit(A, S[0]) == set(S), len(orbit(A, S[0])))
    chk("M is invariant under A (so M is a union of five A-orbits)",
        all(norm_pt(mat_vec(M0, p)) in Mset for M0 in A for p in M))

    # ----------------------------------------------------------------- W(3,7) dual
    dual = None
    dual_summary = None
    if not args.no_dual:
        print("\n-- dualisation: an explicit 3-cover of W(3,7) " + "-" * 32)
        Wpts = w37_points()
        chk("|points of W(3,7)| = |PG(3,7)| = 400", len(Wpts) == 400, len(Wpts))
        Hpts = klein_section_points()
        chk("|H cap Q_K| = |Q(4,7)| = 400 (Klein images of the lines of W(3,7))",
            len(Hpts) == 400, len(Hpts))
        kl = {}
        for x5 in Hpts:
            b = lagrangian_of_klein(klein6(x5))
            assert len(b) == 2 and symp(b[0], b[1]) == 0
            kl[klein6(x5)] = b
        chk("the 400 Klein images give 400 distinct Lagrangian 2-spaces, i.e. 400 lines of W(3,7)",
            len({tuple(b) for b in kl.values()}) == 400, len({tuple(b) for b in kl.values()}))
        linepts = {tuple(b): points_of_W_line(b) for b in kl.values()}
        chk("every line of W(3,7) carries q+1 = 8 points",
            all(len(s) == 8 for s in linepts.values()))
        wthru = Counter(p for s in linepts.values() for p in s)
        chk("8 lines of W(3,7) pass through every point",
            len(wthru) == 400 and set(wthru.values()) == {8}, sorted(set(wthru.values())))

        # the isometry V -> H
        def g5(x):
            p, q, r, s, t = x
            return (-p * p - q * t + r * s) % 7

        Ag = mat_of_quadform(g5)
        chk("the hyperplane section H cap Q_K is a non-degenerate Q(4,7) in PG(4,7)",
            det7(Ag) != 0, f"det = {det7(Ag)}")
        P, D1 = canon_diag(Af)
        Qc0, D2 = canon_diag(Ag)
        print(f"       canonical diagonals: V -> {sorted(D1)}   H -> {sorted(D2)}")
        print("       (in vector dimension 5 the discriminant scales by c^5 = c, so it is an "
              "invariant\n        of the form but NOT of the quadric: the two models are "
              "similar, not isometric, as forms)")
        # We therefore search for a scalar c and a linear map T with T^T (c A_g) T = A_f,
        # i.e. g(Tx) = f(x)/c.  That still identifies the two zero sets, hence the quadrics
        # and their lines.
        T, c_used = None, None
        for c in range(1, 7):
            Agc = tuple(tuple((c * x) % 7 for x in row) for row in Ag)
            Qc, D2c = canon_diag(Agc)
            if sorted(D1) != sorted(D2c):
                continue
            # permute the columns of Qc so that its diagonal entries line up with D1
            order, free = [], list(range(len(D2c)))
            for target in D1:
                j = next(j for j in free if D2c[j] == target)
                order.append(j)
                free.remove(j)
            Qp = [Qc[j] for j in order]
            Tc = mat_mul(cols_to_matrix(Qp), mat_inv(cols_to_matrix(P)))
            if is_isometry(Tc, Agc, Af):
                T, c_used = Tc, c
                break
        chk("an explicit linear map T: V -> H with T^T (c A_g) T = A_f exists (a similarity)",
            T is not None, f"c = {c_used}")
        if T is None:
            chk("T maps Q(4,7) onto H cap Q_K", False, "no T found")
        else:
            chk("T maps the 400 points of Q(4,7) onto the 400 points of H cap Q_K "
                "(f(x) = 0 <=> g(Tx) = 0)",
                all(g5(mat_vec(T, p)) == 0 for p in Q)
                and len({klein6(mat_vec(T, p)) for p in Q}) == 400)

        dual_of_point = {}
        cover, missing = [], 0
        for p in M:
            Tp = mat_vec(T, p)
            k = klein6(Tp)
            if k not in kl:
                missing += 1
                continue
            dual_of_point[p] = kl[k]
            cover.append(kl[k])
        chk("all 150 points of M land on lines of W(3,7)", missing == 0 and len(cover) == 150,
            f"missing = {missing}")
        chk("the 150 W-lines are distinct", len({tuple(b) for b in cover}) == 150,
            len({tuple(b) for b in cover}))
        chk("the 150 W-lines are totally isotropic",
            all(symp(b[0], b[1]) == 0 for b in cover))

        wdeg = Counter()
        for b in cover:
            for pt in points_of_W_line(b):
                wdeg[pt] += 1
        whist = Counter(wdeg.values())
        print(f"       W(3,7) point-cover histogram: {dict(sorted(whist.items()))} "
              f"(400 points covered)")
        chk("every one of the 400 points of W(3,7) lies on exactly 3 of the 150 lines "
            "(histogram {3: 400})", len(wdeg) == 400 and dict(whist) == {3: 400},
            dict(sorted(whist.items())))
        chk("the 150 lines cover 3 * 400 / 8 = 150 lines worth of incidences",
            3 * 400 == 150 * 8, f"{3 * 400} = {150 * 8}")

        # full 400 x 400 incidence check of the duality
        dual_basis = {}
        for p in Q:
            dual_basis[p] = kl[klein6(mat_vec(T, p))]
        wpoint_of_line = {}
        for L in lines:
            b1, b2 = dual_basis[L[0]], dual_basis[L[1]]
            wpoint_of_line[L] = meet_of_two_2spaces(b1, b2)
        chk("the 400 lines of Q(4,7) give 400 distinct points of W(3,7)",
            len(set(wpoint_of_line.values())) == 400, len(set(wpoint_of_line.values())))
        inc_ok, npairs = True, 0
        for L in lines:
            wpt = wpoint_of_line[L]
            Lset = set(L)
            for p in Q:
                on = in_span(dual_basis[p], wpt)
                if on != (p in Lset):
                    inc_ok = False
                npairs += 1
        chk("the duality preserves the full incidence: p on L in Q(4,7) <=> "
            "W-point(L) on W-line(p) in W(3,7)", inc_ok, f"{npairs} point-line pairs")
        chk("the 3-cover is exactly the dual image of M",
            {tuple(b) for b in cover} == {tuple(dual_basis[p]) for p in M},
            f"{len({tuple(b) for b in cover})} lines")

        dual_summary = {"num_lines": 150, "num_points": len(wdeg),
                        "histogram": {str(k): v for k, v in sorted(whist.items())}}
        dual = {
            "meta": {
                "title": "explicit 3-cover of W(3,7), dual to the FMX 3-ovoid of Q(4,7)",
                "construction": (
                    "Klein correspondence: the lines of W(3,7) correspond to the points of the "
                    "hyperplane section H cap Q_K of the Klein quadric, H = {x : x12 + x34 = 0}, "
                    "which is a Q(4,7).  An explicit isometry T: V -> H was computed by Lagrange "
                    "diagonalisation of the two quadratic forms; it transports the 3-ovoid of "
                    "Q(4,7) to 150 lines of W(3,7)."),
                "why_it_is_a_3_cover": (
                    "a point P of Q(4,7) is on a line L of Q(4,7) if and only if the W-point "
                    "belonging to L lies on the W-line belonging to P; hence 'every line of "
                    "Q(4,7) meets M in 3 points' is exactly 'every point of W(3,7) lies on 3 of "
                    "the 150 lines'.  Verified over all 400 x 400 point-line pairs."),
            },
            "symplectic_space": {
                "W": "GF(7)^4",
                "form": "<x,y> = x1*y2 - x2*y1 + x3*y4 - x4*y3",
                "point": "normalised 4-tuple over GF(7) (first non-zero entry = 1)",
                "line": "[u, v] = reduced row echelon basis of a totally isotropic 2-space",
                "klein_coordinates": "(x12,x13,x14,x23,x24,x34) with x_ij = u_i v_j - u_j v_i",
            },
            "num_points": len(wdeg),
            "num_lines_of_W": 400,
            "cover_lines": [[list(b[0]), list(b[1])] for b in cover],
            "cover_lines_point_sets": sorted(sorted(points_of_W_line(b)) for b in cover),
            "point_cover_counts": {",".join(str(c) for c in k): v
                                   for k, v in sorted(wdeg.items())},
            "line_meets_M_histogram": {str(k): v for k, v in sorted(hist.items())},
            "point_cover_histogram": {str(k): v for k, v in sorted(whist.items())},
            "isometry_T_V_to_H": [list(row) for row in T],
            "checks": checks,
        }
    else:
        print("\n-- dualisation skipped (--no-dual) " + "-" * 39)

    # ----------------------------------------------------------------- JSON output
    point_index = {p: i for i, p in enumerate(Q)}
    line_to_points = [[point_index[p] for p in L] for L in lines]
    point_to_lines = [[li for li, L in enumerate(line_to_points) if i in L]
                      for i in range(len(Q))]

    payload = {
        "meta": {
            "title": "explicit 3-ovoid of Q(4,7) from Feng-Momihara-Xiang, "
                     "JCTA 140 (2016) 97-111, Theorem 3, specialised to q = 7",
            "references": [
                "T. Feng, K. Momihara, Q. Xiang, J. Combin. Theory Ser. A 140 (2016) 97-111, Theorem 3",
                "J. Bamberg, M. Law, T. Penttila, Combinatorica 29 (2009) 1-17, Section 8, Example 5",
            ],
            "parameters": {"q": 7, "a": 1, "d": 3, "mu": [3, 1], "mu_meaning": "3 + t with t^2 = 3"},
            "script": "scripts/fmx_q47.py",
            "run": "python fmx_q47.py",
        },
        "encoding": {
            "GF7": "integers 0..6 modulo 7",
            "GF49": "GF(7)[t]/(t^2-3); the element u + v*t is the pair [u,v]",
            "quadric_model": "f(x1,x2,y,z) = x1*x2 + y^8 - z^2 with y^8 = Norm(u+vt) = u^2-3v^2",
            "point": "normalised 5-tuple [x1,x2,u,v,z] over GF(7), y = u+v*t, first non-zero entry = 1",
            "line": "8-element set of point indices of point_list",
            "histogram_key": "number of points of M on a line of Q(4,7)",
        },
        "quadrangle": {
            "num_points": len(Q),
            "num_lines": len(lines),
            "points_per_line": 8,
            "lines_per_point": 8,
        },
        "construction": {
            "S_size": len(S),
            "S_characterisation": {"x1*x2": 3, "Norm(y)": 5, "z": 1},
            "S_count_without_the_quadric_condition": len(S_raw),
            "S_points": [list(p) for p in S],
            "S_is_a_single_A_orbit": True,
            "orbits": orbit_data,
            "orbit_point_indices": [
                sorted(M.index(p) for p in orbit(A, r[1])) for r in reps
            ],
            "orbit_prediction_at_q7": predicted,
            "M_size": len(M),
            "group_order": len(A),
            "A_orbits_on_Q_histogram": {str(k): v for k, v in sorted(orb_decomp.items())},
            "complement_histogram": {str(k): v for k, v in sorted(comp_hist.items())},
        },
        "M": [list(p) for p in M],
        "M_size": len(M),
        "line_intersection_histogram": {str(k): v for k, v in sorted(hist.items())},
        "incidence": {
            "point_list": [list(p) for p in Q],
            "line_list": line_to_points,
            "point_to_lines": point_to_lines,
        },
        "w37_dual": dual_summary if dual_summary else "skipped",
        "checks": checks,
        "all_checks_passed": all(c["ok"] for c in checks),
    }
    p1 = os.path.join(outdir, "three_ovoid.json")
    with open(p1, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=1)
        fh.write("\n")
    print(f"\nwrote {p1}")

    if dual is not None:
        p2 = os.path.join(outdir, "w37_dual.json")
        with open(p2, "w", encoding="utf-8") as fh:
            json.dump(dual, fh, indent=1)
            fh.write("\n")
        print(f"wrote {p2}")

    # ---------------------------------------------------------------------- verdict
    print("\n" + "=" * 78)
    fails = [c for c in checks if not c["ok"]]
    print(f"|M| = {len(M)}     |S| = {len(S)}     histogram = {dict(sorted(hist.items()))}")
    print(f"orbit lengths = {[o['orbit_size'] for o in orbit_data]}   (predicted {predicted})")
    if dual_summary:
        print(f"W(3,7): {dual_summary['num_lines']} lines over {dual_summary['num_points']} "
              f"points, cover histogram {dual_summary['histogram']}")
    print(f"checks: {len(checks) - len(fails)}/{len(checks)} passed")
    if fails:
        print("FAILED CHECKS:")
        for c in fails:
            print("   -", c["name"], c["detail"])
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
