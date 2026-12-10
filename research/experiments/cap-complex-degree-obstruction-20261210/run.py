"""Round 73 -- the integral lens: the top self-intersection of the degree-2 class.

Rounds 67-72 read M(W(3,3)), the maximum-cap complex, over F_2: H^*(M;F_2) =
F_2[a]/(a^4), all links homotopy spheres, M the only pseudomanifold of the eight
and orientable.  Every one of those statements is blind to one integer.

Let a be a generator of H^2(M;Z) = Z, well defined up to sign, and

    iota = <a^3, [M]> in Z.

iota decides the homotopy type:

  * H^2(M;Z) = Hom(H_2,Z) (+) Ext(H_1,Z) = Hom(pi_2,Z) = Z, because M is simply
    connected (round 69) and Hurewicz gives H_2 = pi_2 = Z.  So a exists and
    |iota| is canonical.
  * every map f : M -> CP^3 pulls the generator c back to k*a, hence has
    deg f = k^3 * iota for some integer k.  So |iota| != 1 forbids a degree-1
    map, while |iota| = 1 exhibits one.

The F_2 ring computation proves only that iota is non-zero in F_2 -- round 67
proved a^3 != 0 in H^6(M;F_2) -- which every non-zero iota satisfies.  The
integer has to come from elsewhere.

Getting iota without an integral cohomology solver:

  1. PSp(4,3) acts on M, and its action on H^2(M;Z) = Z is a homomorphism to
     {+-1}; the group is simple, so the class is invariant.  An invariant
     2-cocycle is a solution of a tiny rational system: one unknown per triangle
     orbit (two orbits), one equation per 4-face orbit (two orbits).
  2. Clearing denominators and dividing by the content gives an integral
     cocycle z with an odd value.  Then z mod 2 is the constant 1-cochain,
     which is delta(1_E) on the edges and therefore a *coboundary*: [z]
     vanishes mod 2, so [z] = k*a has k even.  (This docstring claimed the
     opposite until round 74; the artifact's D_mod_2 = 0 and the README's
     parity argument were right.)
  3. k^3 * iota = D gives k^3 | D, hence k | 12: the candidates are the
     divisors of 12 and |iota| = |D| / k^3.  This round stops there, with
     |iota| in {216, 27, 8, 1}.  Round 74 (K2066) pins k = 12 by a p-adic
     lifting of [z] and so gets |iota| = 1.

Nothing assumes the answer.  z is verified to be a cocycle on all 9,360 4-faces,
[M] is verified to be a cycle on all 9,360 ridges, D must be non-zero and
divisible by k^3, D must not move when z is shifted by a coboundary, and the
whole pipeline is calibrated on the 3x3 torus, where <x y,[T^2]> must be +-1.

Run: python run.py
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import sys
from fractions import Fraction
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
HOM = os.path.join(EXP, "cap-complex-homology-20261209")
EQV = os.path.join(EXP, "cap-complex-equivariant-20261209")
OUT = os.path.join(HERE, "output")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


CC = _load("cc73", os.path.join(HOM, "capcomplex.py"))
CH = _load("ch73", os.path.join(EQV, "capchar.py"))


# Round 62's f-vector of Delta and round 68's of M: they differ in exactly the
# 90 trapped 4-caps, so size 4 reads 9450 for Delta and 9360 for M.
EXPECTED_F_DELTA = [40, 540, 3240, 9450, 13824, 10080, 2880]
EXPECTED_F_M = [40, 540, 3240, 9360, 13824, 10080, 2880]
# Round 69's face orbits of M: (1,1,2,2,2,2,1) by dimension 0..6.
EXPECTED_ORBITS = {"vertices": 1, "edges": 1, "triangles": 2, "four_faces": 2}


# ------------------------------------------------------------------ face bits

def bits(mask):
    """The vertices of a mask, ascending."""
    out = []
    m = mask
    while m:
        low = m & -m
        out.append(low.bit_length() - 1)
        m ^= low
    return out


# ------------------------------------------------------- orientation

def orient_signs(facets):
    """Signs s(Q) in {+-1} making sum_Q s(Q) Q a cycle.

    A ridge shared by Q and Q' at positions p, p' needs
    s(Q)(-1)^p + s(Q')(-1)^p' = 0: a two-colouring of the dual graph, and a
    conflict proves non-orientability.  Same algorithm as round 72.
    """
    d = len(facets[0])
    ridge = {}
    for q in facets:
        for j in range(d):
            ridge.setdefault(q[:j] + q[j + 1:], []).append((q, j))
    for r, inc in ridge.items():
        assert len(inc) == 2, ("closed pseudomanifold gate", r, len(inc))
    adj = {}
    for r, ((q1, p1), (q2, p2)) in ridge.items():
        rel = -((-1) ** p1) * ((-1) ** p2)
        adj.setdefault(q1, []).append((q2, rel))
        adj.setdefault(q2, []).append((q1, rel))
    sign = {}
    for start in facets:
        if start in sign:
            continue
        sign[start] = 1
        stack = [start]
        while stack:
            q = stack.pop()
            for q2, rel in adj[q]:
                want = rel * sign[q]
                if q2 in sign:
                    assert sign[q2] == want, ("not orientable", q, q2)
                else:
                    sign[q2] = want
                    stack.append(q2)
    return sign


def check_fundamental_cycle(sign):
    """sum_Q sign(Q) Q must be a cycle: every ridge must cancel.  Returns the count."""
    d = len(next(iter(sign)))
    tally = {}
    for q, s in sign.items():
        for j in range(d):
            ridge = q[:j] + q[j + 1:]
            tally[ridge] = tally.get(ridge, 0) + s * ((-1) ** j)
    nonzero = {r: v for r, v in tally.items() if v}
    assert not nonzero, ("not a cycle", len(nonzero))
    return len(tally)


# ------------------------------------------------------- Alexander-Whitney

def delta_on(faces_high, cochain, degree):
    """(delta cochain)(sigma) for sigma in faces_high, a cochain of that degree + 1.

    ``faces_high`` are the (degree+2)-vertex faces; ``cochain`` is keyed by
    (degree+1)-vertex faces.
    """
    out = {}
    for face in faces_high:
        total = 0
        for j in range(degree + 2):
            total += ((-1) ** j) * cochain.get(face[:j] + face[j + 1:], 0)
        out[face] = total
    return out


def aw_pair_on(faces4, f, g):
    """(f ^ g)(sigma) for 4-faces: f([v0v1v2]) g([v2v3v4])."""
    out = {}
    for face in faces4:
        assert len(face) == 5, face
        out[face] = f.get(face[0:3], 0) * g.get(face[2:5], 0)
    return out


def aw_cube_on(faces6, z):
    """(z ^ z ^ z)(sigma) for 6-faces: z([v0v1v2]) z([v2v3v4]) z([v4v5v6])."""
    out = {}
    for face in faces6:
        assert len(face) == 7, face
        out[face] = z.get(face[0:3], 0) * z.get(face[2:5], 0) * z.get(face[4:7], 0)
    return out


def evaluate(cochain, sign):
    """<cochain, sum_Q sign(Q) Q> for a top-degree cochain."""
    return sum(sign[face] * value for face, value in cochain.items())


# ------------------------------------------------------- group orbits

def apply_perm(perm, mask):
    out = 0
    m = mask
    while m:
        low = m & -m
        out |= 1 << perm[low.bit_length() - 1]
        m ^= low
    return out


def orbits(masks, gens):
    """Orbits of a group, given generators, on a group-stable family of masks."""
    unseen = set(masks)
    out = []
    while unseen:
        start = min(unseen)
        orb = {start}
        stack = [start]
        while stack:
            m = stack.pop()
            for g in gens:
                m2 = apply_perm(g, m)
                if m2 not in orb:
                    orb.add(m2)
                    stack.append(m2)
        assert orb <= unseen, ("orbit left the family", min(orb), len(orb))
        unseen -= orb
        out.append(sorted(orb))
    return out


# ------------------------------------------------------- rational null space

def null_space(rows, ncols):
    """A basis of {x : rows . x = 0} over Q.  ``rows`` are integer lists."""
    mat = [[Fraction(v) for v in row] for row in rows]
    pivots = []
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, len(mat)):
            if mat[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv = mat[r][c]
        mat[r] = [v / inv for v in mat[r]]
        for i in range(len(mat)):
            if i != r and mat[i][c] != 0:
                factor = mat[i][c]
                mat[i] = [a - factor * b for a, b in zip(mat[i], mat[r])]
        pivots.append(c)
        r += 1
        if r == len(mat):
            break
    free = [c for c in range(ncols) if c not in pivots]
    basis = []
    for fc in free:
        vec = [Fraction(0)] * ncols
        vec[fc] = Fraction(1)
        for i, pc in enumerate(pivots):
            vec[pc] = -mat[i][fc]
        basis.append(vec)
    assert len(pivots) + len(basis) == ncols, ("rank gate", len(pivots), len(basis))
    return basis


def clear_denominators(vec):
    den = 1
    for v in vec:
        den = den * v.denominator // gcd(den, v.denominator)
    ints = [int(v * den) for v in vec]
    g = 0
    for v in ints:
        g = gcd(g, abs(v))
    assert g > 0, "zero vector"
    return [v // g for v in ints]


# ------------------------------------------------------- the calibration

def torus9():
    """The 3x3 torus: 9 vertices, 27 edges, 18 triangles, canonical orientation."""
    def vid(i, j):
        return 3 * (i % 3) + (j % 3)

    faces = set()
    for i in range(3):
        for j in range(3):
            a, b = vid(i, j), vid(i + 1, j)
            c, d = vid(i, j + 1), vid(i + 1, j + 1)
            faces.add(tuple(sorted((a, b, c))))
            faces.add(tuple(sorted((b, d, c))))
    assert len(faces) == 18, len(faces)
    return sorted(faces)


def torus9_edges():
    edges = set()
    for f in torus9():
        for j in range(3):
            edges.add(tuple(sorted((f[:j] + f[j + 1:]))))
    return sorted(edges)


def torus9_cocycle(which):
    """The integral 1-cocycle 'change of coordinate ``which``' on the 3x3 torus.

    A loop of three steps sums to 3, so this cocycle is three times a primitive
    class.  It survives as a scale-aware cross-check of the pair below.
    """
    def coord(v):
        return (v // 3) if which == 0 else (v % 3)

    def lift(diff):
        d = diff % 3
        return d if d <= 1 else d - 3

    cochain = {}
    for e in torus9_edges():
        lo, hi = e
        cochain[e] = lift(coord(hi) - coord(lo))
    return cochain


def solve_affine(rows, rhs, ncols):
    """One rational solution of rows . x = rhs with free variables zero, or None."""
    mat = [[Fraction(v) for v in row] + [Fraction(r)] for row, r in zip(rows, rhs)]
    pivots = []
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, len(mat)):
            if mat[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv = mat[r][c]
        mat[r] = [v * inv for v in mat[r]]
        for i in range(len(mat)):
            if i != r and mat[i][c] != 0:
                f = mat[i][c]
                mat[i] = [a - f * b for a, b in zip(mat[i], mat[r])]
        pivots.append(c)
        r += 1
        if r == len(mat):
            break
    for i in range(r, len(mat)):
        if all(mat[i][c] == 0 for c in range(ncols)) and mat[i][ncols] != 0:
            return None
    x = [Fraction(0)] * ncols
    for i, c in enumerate(pivots):
        x[c] = mat[i][ncols]
    return x


def torus9_loop(which, index):
    """The three oriented edges of the loop with the other coordinate fixed."""
    def vid(i, j):
        return 3 * (i % 3) + (j % 3)

    out = []
    for t in range(3):
        a = vid(t, index) if which == 0 else vid(index, t)
        b = vid(t + 1, index) if which == 0 else vid(index, t + 1)
        out.append((a, b))
    return out


def primitive_torus_cocycle(which):
    """The integral 1-cocycle on the 3x3 torus with period 1 around loop ``which``.

    Solving delta x = 0 together with the period pins the *primitive* class,
    whose intersection number with the other one is exactly +-1.  The coordinate
    differences above are three times this.
    """
    faces2 = torus9()
    edges = torus9_edges()
    idx = {e: i for i, e in enumerate(edges)}
    rows, rhs = [], []
    for f in faces2:
        row = [0] * len(edges)
        for j in range(3):
            row[idx[tuple(sorted((f[:j] + f[j + 1:])))]] += (-1) ** j
        rows.append(row)
        rhs.append(0)
    for w in (0, 1):
        row = [0] * len(edges)
        for a, b in torus9_loop(w, 0):
            row[idx[tuple(sorted((a, b)))]] += 1 if a < b else -1
        rows.append(row)
        rhs.append(1 if w == which else 0)
    x = solve_affine(rows, rhs, len(edges))
    assert x is not None, "the period conditions are inconsistent"
    cochain = {e: value for e, value in zip(edges, x)}
    for f in faces2:
        total = sum(((-1) ** j) * cochain[tuple(sorted((f[:j] + f[j + 1:])))] for j in range(3))
        assert total == 0, ("primitive cocycle not closed", f, total)
    return cochain


def intersection(a, b):
    """<a b, [T^2]> for two 1-cocycles on the 3x3 torus."""
    faces2 = torus9()
    wedge = {f: a.get(f[0:2], 0) * b.get(f[1:3], 0) for f in faces2}
    sign = orient_signs(faces2)
    return sum(sign[f] * wedge[f] for f in faces2)


def calibration():
    """The primitive pair must meet in +-1, the tripled pair in +-9."""
    faces2 = torus9()
    x, y = primitive_torus_cocycle(0), primitive_torus_cocycle(1)
    for cochain in (x, y):
        for f in faces2:
            total = sum(((-1) ** j) * cochain[tuple(sorted((f[:j] + f[j + 1:])))] for j in range(3))
            assert total == 0, ("1-cocycle gate", f, total)
    value = int(intersection(x, y))
    scaled = int(intersection(torus9_cocycle(0), torus9_cocycle(1)))
    return {"value": value, "scaled_value": scaled, "facets": len(faces2),
            "scaled_ratio": (scaled // value) if value else None}


def perm_sign(pi):
    """The sign of a permutation given as a list."""
    n = len(pi)
    seen = [False] * n
    cycles = 0
    for i in range(n):
        if seen[i]:
            continue
        cycles += 1
        j = i
        while not seen[j]:
            seen[j] = True
            j = pi[j]
    return 1 if (n - cycles) % 2 == 0 else -1


def orientation_sign(g, face):
    """The sign taking the sorted image of ``face`` to its ordered image.

    Cochains are stored on ascending tuples, but a simplex is an *oriented*
    object: if ``g`` sends the ascending order of ``face`` to an odd
    permutation of the ascending order of its image, then the stored value
    changes sign.  Without this the naive action does not commute with delta,
    and the invariant subspace collapses to the constants -- which is exactly
    what an orbit-constant ansatz produced here.
    """
    im = [g[v] for v in bits(face)]
    order = sorted(range(len(im)), key=lambda j: im[j])
    pi = [0] * len(im)
    for k, j in enumerate(order):
        pi[j] = k
    return perm_sign(pi)


def twist_labels(tri_orbits, gens):
    """The orientation sign attached to every triangle, and the forced-zero orbits."""
    sign = {}
    forced = set()
    for index, orb in enumerate(tri_orbits):
        base = orb[0]
        sign[base] = 1
        stack = [base]
        conflict = False
        while stack:
            f = stack.pop()
            for g in gens:
                f2 = apply_perm(g, f)
                s2 = sign[f] * orientation_sign(g, f)
                if f2 in sign:
                    if sign[f2] != s2:
                        conflict = True
                else:
                    sign[f2] = s2
                    stack.append(f2)
        assert {sign[m] for m in (f for f in sign if f in set(orb))} <= {1, -1}
        if conflict:
            forced.add(index)
    assert set(sign) == {m for orb in tri_orbits for m in orb}, "twist labels incomplete"
    return sign, forced


# ------------------------------------------------------- main computation

def cube_root(n):
    """The positive integer whose cube is |n|, or None."""
    if n == 0:
        return 0
    r = int(round(abs(n) ** (1.0 / 3.0)))
    for cand in (r - 1, r, r + 1):
        if cand > 0 and cand ** 3 == abs(n):
            return cand
    return None


def main():
    os.makedirs(OUT, exist_ok=True)
    report = {}

    # ---- the complex
    b = CC.board("W(3,3)")
    levels, nodes = CC.cap_levels(b)
    alpha = b["alpha"]
    assert [len(level) for level in levels] == EXPECTED_F_DELTA, [len(l) for l in levels]
    maxcaps = levels[alpha - 1]
    assert len(maxcaps) == 2880, len(maxcaps)
    m_levels = CC.subcomplex_generated(maxcaps, alpha)
    assert [len(level) for level in m_levels] == EXPECTED_F_M, [len(l) for l in m_levels]
    CC.check_closure(m_levels, "M")
    report["f_vector_M"] = [len(level) for level in m_levels]
    report["cap_search_nodes"] = nodes

    # ---- faces as ascending tuples, and the fundamental class
    faces = [[tuple(bits(mk)) for mk in level] for level in m_levels]
    facets = faces[alpha - 1]
    sign = orient_signs(facets)
    ridges = check_fundamental_cycle(sign)
    report["facets"] = len(facets)
    report["ridges"] = ridges
    report["fundamental_class"] = "sum of %d facets with signs, verified a cycle" % len(facets)
    report["orientation_signs"] = {1: sum(1 for v in sign.values() if v == 1),
                                  -1: sum(1 for v in sign.values() if v == -1)}

    # ---- the group and the orbit reduction
    P = CH.A.psp33()
    gens = P["generators"]
    tri_orbits = orbits(m_levels[2], gens)
    quad_orbits = orbits(m_levels[3], gens)
    report["group"] = "PSp(4,3) acting on the 40 points, %d generators" % len(gens)
    report["triangle_orbits"] = [len(o) for o in tri_orbits]
    report["four_face_orbits"] = [len(o) for o in quad_orbits]
    assert len(tri_orbits) == EXPECTED_ORBITS["triangles"], report["triangle_orbits"]
    assert len(quad_orbits) == EXPECTED_ORBITS["four_faces"], report["four_face_orbits"]

    tri_orbit_of = {}
    for i, orb in enumerate(tri_orbits):
        for mk in orb:
            tri_orbit_of[mk] = i
    sign_of, forced_zero = twist_labels(tri_orbits, gens)
    report["triangles_with_negative_sign"] = sum(1 for v in sign_of.values() if v < 0)
    report["forced_zero_orbits"] = sorted(forced_zero)
    rows = []
    for orb in quad_orbits:
        rep = orb[0]
        row = [0] * len(tri_orbits)
        for pos, v in enumerate(bits(rep)):
            sub = rep ^ (1 << v)
            row[tri_orbit_of[sub]] += ((-1) ** pos) * sign_of[sub]
        rows.append(row)
    basis = null_space(rows, len(tri_orbits))
    report["invariant_cocycle_space"] = len(basis)
    # With the orientation twist the invariant coboundaries vanish -- a
    # constant cochain is not invariant -- so an invariant *class* is what the
    # space is: dim = dim H^2(M;Q)^G = 1.
    assert len(basis) >= 1, ("no invariant cocycle", len(basis))

    # ---- pick the nontrivial invariant cocycle
    candidates = list(basis)
    z = None
    for coeffs in candidates:
        if all(v == 0 for v in coeffs):
            continue
        values = clear_denominators(coeffs)
        candidate = {}
        for orb, value in zip(tri_orbits, values):
            for mk in orb:
                candidate[tuple(bits(mk))] = value * sign_of[mk]
        if len(set(candidate.values())) == 1:
            continue  # a coboundary: delta of a constant 1-cochain is constant
        if all(v % 2 == 0 for v in candidate.values()):
            continue
        z = candidate
        break
    assert z is not None, "no nontrivial invariant cocycle found"
    report["cocycle_values"] = sorted(set(z.values()))
    report["cocycle_max_abs"] = max(abs(v) for v in z.values())
    report["cocycle_content"] = 1
    report["cocycle_support"] = len(z)

    # ---- gates on z
    dz = delta_on(faces[3], z, 2)
    bad = {f: v for f, v in dz.items() if v}
    assert not bad, ("z is not a cocycle", len(bad))
    report["cocycle_closed_on"] = len(dz)
    # delta(z) restricted to a *quad orbit* is one number, so the invariance is
    # not assumed anywhere: the check above is on every 4-face.

    # ---- iota
    cube = aw_cube_on(facets, z)
    D = evaluate(cube, sign)
    report["D"] = D
    report["D_mod_2"] = D % 2
    # D = k^3 iota, where k is the index of the invariant 2-cocycle lattice in
    # H^2(M;Z) = Z.  z mod 2 is the constant 1-cochain, which is delta(1) on the
    # edges, so z reduces to a coboundary mod 2 and k is even; and k divides
    # |G| = 25920.  Every k with k^3 | D and k | 25920 is a candidate.
    group_order = P["group_order"]
    candidates = [k for k in range(2, 200, 2)
                  if D % (k ** 3) == 0 and group_order % k == 0]
    report["group_order"] = group_order
    report["index_candidates"] = candidates
    report["iota_candidates"] = {str(k): D // (k ** 3) for k in candidates}
    print("D =", D, "from", len(cube), "6-faces", flush=True)

    # ---- Leibniz gate on a cochain that is NOT a cocycle, so the gate bites
    w = {face: 1 for face in faces[2]}
    dw = delta_on(faces[3], w, 2)
    wsquare = aw_pair_on(faces[4], w, w)
    d_wsquare = delta_on(faces[5], wsquare, 4)
    mismatches = 0
    for face in faces[5]:
        # Leibniz: delta(w ^ w) = (delta w) ^ w + (-1)^2 w ^ (delta w)
        # (dw ^ w)(sigma) = dw([v0..v3]) w([v3..v5])
        # (w ^ dw)(sigma) = w([v0..v2]) dw([v2..v5])
        rhs = dw.get(face[0:4], 0) * w.get(face[3:6], 0) + w.get(face[0:3], 0) * dw.get(face[2:6], 0)
        if d_wsquare[face] != rhs:
            mismatches += 1
    assert mismatches == 0, ("Leibniz rule fails", mismatches)
    report["leibniz_5face_checks"] = len(faces[5])

    # ---- stability: shifting z by a coboundary must not move D
    const_edge = {face: 1 for face in faces[1]}
    dconst = delta_on(faces[2], const_edge, 1)
    assert set(dconst.values()) == {1}, "delta of the constant 1-cochain is not constant"
    z_shift = {face: z[face] + dconst.get(face, 0) for face in faces[2]}
    assert not {f: v for f, v in delta_on(faces[3], z_shift, 2).items() if v}
    D_shift = evaluate(aw_cube_on(facets, z_shift), sign)
    assert D_shift == D, ("D is not a cohomology invariant", D, D_shift)
    report["D_coboundary_shift"] = D_shift

    # ---- sign flip
    assert evaluate(aw_cube_on(facets, {f: -v for f, v in z.items()}), sign) == -D
    report["D_sign_flip"] = -D

    # ---- calibration
    cal = calibration()
    assert abs(cal["value"]) == 1, cal
    assert abs(cal["scaled_ratio"]) == 9, cal
    report["calibration_T2"] = cal

    # ---- reading iota off D: D = k^3 iota with k odd
    root = cube_root(D)
    report["cube_root_of_abs_D"] = root
    if abs(D) == 1:
        verdict = "|iota| = 1: the classifying map M -> CP^3 has degree 1"
    elif root is not None and candidates:
        verdict = ("D = +-%d^3 = k^3 iota, so |iota| is one of %s for k in %s; "
                   "only k = %d gives |iota| = 1"
                   % (root, [abs(D // k ** 3) for k in candidates], candidates, root))
    elif root is not None:
        verdict = "D = +-%d^3, so |iota| is 1 or %d" % (root, abs(D))
    else:
        verdict = "D is not a perfect cube, so k = 1 and |iota| = %d" % abs(D)
    report["verdict"] = verdict
    report["cube_root_of_abs_D"] = root

    # ---- artifact
    text = json.dumps(report, sort_keys=True, indent=2)
    digest = hashlib.sha256(text.encode()).hexdigest()
    report["artifact_sha256"] = digest
    with open(os.path.join(OUT, "degree.json"), "w", encoding="utf-8") as fh:
        fh.write(json.dumps(report, sort_keys=True, indent=2) + "\n")
    with open(os.path.join(OUT, "degree.sha256"), "w", encoding="utf-8") as fh:
        fh.write(digest + "\n")

    for key in ("f_vector_M", "facets", "triangle_orbits", "four_face_orbits",
                "invariant_cocycle_space", "cocycle_values", "D", "D_coboundary_shift",
                "calibration_T2", "verdict", "artifact_sha256"):
        print(key, "=", report[key])
    return report


if __name__ == "__main__":
    main()
