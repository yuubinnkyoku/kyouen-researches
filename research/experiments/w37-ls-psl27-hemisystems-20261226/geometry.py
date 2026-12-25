"""Explicit Q(4,7) model and the Lansdown--Niemeyer (arXiv:1908.08886) groups.

Everything here uses only the Python standard library and is deterministic.

Basis of V = F_7^5, in this order:
    (z, e0, f0, x, y)

Symmetric bilinear form beta (v^T G w):
    beta(z,z) = 1,
    beta(e0,f0) = beta(f0,e0) = 1, beta(e0,e0)=beta(f0,f0)=0,
    beta(x,x) = beta(y,y) = 2, beta(x,y)=beta(y,x)=0.
Thus G = diag( [[1,0,0],[0,0,1],[0,1,0]], [[2,0],[0,2]] ).

Quadratic form kappa(v) = beta(v,v)/2:
    kappa(v) = 4*z^2 + e0*f0 + x^2 + y^2   (mod 7).

W = <z,e0,f0> is the 3-dimensional parabolic subspace; U = <x,y> is an
anisotropic (elliptic) plane, since x^2 + y^2 = 0 has only the zero
solution over F_7 (-1 is a nonsquare).  V = W perp U.

The paper's tau is diag(-1,1,1,1,1); it fixes U pointwise and acts on W as
diag(-1,1,1).  B = Omega(W) is the derived subgroup of O(W) (acting as the
identity on U); A = <B, tau>.
"""

from __future__ import annotations

from collections import Counter
from itertools import product

MOD = 7
NONZERO = (1, 2, 3, 4, 5, 6)


# ---------------------------------------------------------------------------
# Quadratic / bilinear geometry on V = F_7^5
# ---------------------------------------------------------------------------

def kappa(v):
    z, e0, f0, x, y = v
    return (4 * z * z + e0 * f0 + x * x + y * y) % MOD


def beta(v, w):
    return (
        v[0] * w[0]
        + v[1] * w[2]
        + v[2] * w[1]
        + 2 * (v[3] * w[3] + v[4] * w[4])
    ) % MOD


def normalize(v):
    """Canonical representative of a projective point: first nonzero = 1."""
    for c in v:
        if c % MOD:
            inv = pow(c, MOD - 2, MOD)
            return tuple((a * inv) % MOD for a in v)
    raise ValueError("zero vector has no projective representative")


def add_vec(a, b, ka=1, kb=1):
    return tuple((ka * a[i] + kb * b[i]) % MOD for i in range(len(a)))


def build_points():
    """All 400 singular projective points of Q(4,7), in canonical coordinates."""
    pts = []
    for v in product(range(MOD), repeat=4):
        for last in range(MOD):
            w = v + (last,)
            if w == (0, 0, 0, 0, 0):
                continue
            first = next(c for c in w if c)
            if first != 1:
                continue
            if kappa(w) == 0:
                pts.append(w)
    return pts


def build_lines(points):
    """All 400 maximals (totally singular projective lines) as sorted 8-tuples of point indices."""
    n = len(points)
    index = {p: i for i, p in enumerate(points)}
    lines = {}
    for i in range(n):
        p = points[i]
        for j in range(i + 1, n):
            q = points[j]
            if beta(p, q) != 0:
                continue
            members = {i, j}
            for a in NONZERO:
                for b in NONZERO:
                    r = add_vec(p, q, a, b)
                    members.add(index[normalize(r)])
            key = tuple(sorted(members))
            if len(key) != 8:
                raise AssertionError(f"line from {i},{j} has {len(key)} points")
            lines[key] = True
    return sorted(lines)


def build_geometry():
    points = build_points()
    lines = build_lines(points)
    return points, lines


# ---------------------------------------------------------------------------
# 3x3 matrices over F_7 (flat row-major tuples), acting on W
# ---------------------------------------------------------------------------

G_W = (1, 0, 0,
       0, 0, 1,
       0, 1, 0)
IDENT3 = (1, 0, 0,
          0, 1, 0,
          0, 0, 1)


def mul3(a, b):
    return tuple(
        sum(a[3 * i + k] * b[3 * k + j] for k in range(3)) % MOD
        for i in range(3)
        for j in range(3)
    )


def transpose3(a):
    return tuple(a[3 * j + i] for i in range(3) for j in range(3))


def det3(a):
    return (
        a[0] * (a[4] * a[8] - a[5] * a[7])
        - a[1] * (a[3] * a[8] - a[5] * a[6])
        + a[2] * (a[3] * a[7] - a[4] * a[6])
    ) % MOD


def inv3(a):
    d = det3(a)
    if d == 0:
        raise ZeroDivisionError("singular 3x3 matrix")
    co = (
        (a[4] * a[8] - a[5] * a[7]),
        -(a[3] * a[8] - a[5] * a[6]),
        (a[3] * a[7] - a[4] * a[6]),
        -(a[1] * a[8] - a[2] * a[7]),
        (a[0] * a[8] - a[2] * a[6]),
        -(a[0] * a[7] - a[1] * a[6]),
        (a[1] * a[5] - a[2] * a[4]),
        -(a[0] * a[5] - a[2] * a[3]),
        (a[0] * a[4] - a[1] * a[3]),
    )
    # inverse = adjugate / det ; adjugate is transpose of cofactor matrix
    invd = pow(d, MOD - 2, MOD)
    return tuple((co[3 * j + i] * invd) % MOD for i in range(3) for j in range(3))


def apply3(a, v):
    return tuple(sum(a[3 * i + j] * v[j] for j in range(3)) % MOD for i in range(3))


def beta_W(u, v):
    """u^T G_W v = u0 v0 + u1 v2 + u2 v1."""
    return (u[0] * v[0] + u[1] * v[2] + u[2] * v[1]) % MOD


def order_of(g):
    k = 1
    cur = g
    while cur != IDENT3:
        cur = mul3(cur, g)
        k += 1
    return k


def isometry3_holds(g):
    return mul3(mul3(transpose3(g), G_W), g) == G_W


def enumerate_OW():
    """All g in GL(3,7) with g^T G_W g = G_W, via their columns.

    Columns c0,c1,c2 (images of z,e0,f0) must satisfy
    c_i^T G_W c_j = (G_W)_{ij}.
    """
    vecs = list(product(range(MOD), repeat=3))
    c0s = [u for u in vecs if beta_W(u, u) == 1]
    out = set()
    for c0 in c0s:
        for c1 in vecs:
            if c1 == (0, 0, 0):
                continue
            if beta_W(c1, c1) != 0 or beta_W(c0, c1) != 0:
                continue
            for c2 in vecs:
                if beta_W(c2, c2) != 0 or beta_W(c0, c2) != 0 or beta_W(c1, c2) != 1:
                    continue
                g = (c0[0], c1[0], c2[0],
                     c0[1], c1[1], c2[1],
                     c0[2], c1[2], c2[2])
                out.add(g)
    return out


def closure(gens, identity=IDENT3):
    seen = {identity}
    frontier = [identity]
    while frontier:
        new = []
        for x in frontier:
            for g in gens:
                y = mul3(x, g)
                if y not in seen:
                    seen.add(y)
                    new.append(y)
        frontier = new
    return seen


def derived_subgroup(group):
    invs = {g: inv3(g) for g in group}
    comms = set()
    for a in group:
        for b in group:
            c = mul3(mul3(a, b), mul3(invs[a], invs[b]))
            comms.add(c)
    return closure(sorted(comms))


def build_groups():
    """Return dict with O, SO, B=Omega(W), tau, A=<B,tau>."""
    OW = enumerate_OW()
    if len(OW) != 672:
        raise AssertionError(f"|O(W)| = {len(OW)}, expected 672")
    if not all(det3(g) in (1, MOD - 1) for g in OW):
        raise AssertionError("orthogonal matrix with determinant not +-1")
    if not all(isometry3_holds(g) for g in OW):
        raise AssertionError("enumerated matrix does not preserve G_W")
    SOW = {g for g in OW if det3(g) == 1}
    if len(SOW) != 336:
        raise AssertionError(f"|SO(W)| = {len(SOW)}, expected 336")
    B = derived_subgroup(SOW)
    if len(B) != 168:
        raise AssertionError(f"|Omega(W)| = {len(B)}, expected 168")
    tau = (MOD - 1, 0, 0,
           0, 1, 0,
           0, 0, 1)
    if det3(tau) != MOD - 1 or isometry3_holds(tau) is False or mul3(tau, tau) != IDENT3:
        raise AssertionError("tau is not the expected involution")
    A = closure(sorted(B) + [tau])
    if len(A) != 336:
        raise AssertionError(f"|<B,tau>| = {len(A)}, expected 336")
    # Sanity: B is normal in SO and in A, and is exactly the derived subgroup of SO.
    invs = {g: inv3(g) for g in OW}
    if any(mul3(mul3(s, b), invs[s]) not in B for s in SOW for b in B):
        raise AssertionError("B not normal in SO")
    if any(mul3(mul3(a, b), invs[a]) not in B for a in A for b in B):
        raise AssertionError("B not normal in A")
    return {"OW": OW, "SOW": SOW, "B": B, "tau": tau, "A": A}


# ---------------------------------------------------------------------------
# 5x5 action on V = W perp U (embedding g |-> diag(g, I_2))
# ---------------------------------------------------------------------------

IDENT5 = tuple(1 if i == j else 0 for i in range(5) for j in range(5))


def embed5(g3):
    rows = []
    for i in range(5):
        for j in range(5):
            if i < 3 and j < 3:
                rows.append(g3[3 * i + j])
            elif i == j and i >= 3:
                rows.append(1)
            else:
                rows.append(0)
    return tuple(rows)


def apply5(g5, v):
    return tuple(sum(g5[5 * i + j] * v[j] for j in range(5)) % MOD for i in range(5))


def point_permutation(g5, points, index):
    perm = []
    for p in points:
        w = apply5(g5, p)
        if kappa(w) != 0:
            raise AssertionError("isometry left the singular point set")
        perm.append(index[normalize(w)])
    return tuple(perm)


def induced_line_permutation(point_perm, lines, line_index):
    out = []
    for line in lines:
        img = tuple(sorted(point_perm[p] for p in line))
        out.append(line_index[img])
    return tuple(out)


def orbit_partition(group_perms, n):
    """Orbits as sorted list of sorted tuples, for a full group given by permutations."""
    unseen = set(range(n))
    orbits = []
    while unseen:
        start = min(unseen)
        orb = {perm[start] for perm in group_perms}
        orb.add(start)
        unseen -= orb
        orbits.append(tuple(sorted(orb)))
    orbits.sort(key=lambda o: o[0])
    return orbits


def build_action():
    """Build geometry, groups, induced permutations, and the A/B orbit partitions."""
    points, lines = build_geometry()
    point_index = {p: i for i, p in enumerate(points)}
    line_index = {l: i for i, l in enumerate(lines)}
    groups = build_groups()
    B = sorted(groups["B"])
    A = sorted(groups["A"])
    tau = groups["tau"]
    perms_B_points = [
        point_permutation(embed5(g), points, point_index) for g in B
    ]
    perms_A_points = [
        point_permutation(embed5(g), points, point_index) for g in A
    ]
    tau_point_perm = point_permutation(embed5(tau), points, point_index)
    perms_B_lines = [
        induced_line_permutation(pp, lines, line_index) for pp in perms_B_points
    ]
    perms_A_lines = [
        induced_line_permutation(pp, lines, line_index) for pp in perms_A_points
    ]
    tau_line_perm = induced_line_permutation(tau_point_perm, lines, line_index)
    orbits_B_points = orbit_partition(perms_B_points, len(points))
    orbits_A_points = orbit_partition(perms_A_points, len(points))
    orbits_B_lines = orbit_partition(perms_B_lines, len(lines))
    orbits_A_lines = orbit_partition(perms_A_lines, len(lines))
    return {
        "points": points,
        "lines": lines,
        "point_index": point_index,
        "line_index": line_index,
        "groups": groups,
        "B_sorted": B,
        "A_sorted": A,
        "tau": tau,
        "perms_B_points": perms_B_points,
        "perms_A_points": perms_A_points,
        "tau_point_perm": tau_point_perm,
        "perms_B_lines": perms_B_lines,
        "perms_A_lines": perms_A_lines,
        "tau_line_perm": tau_line_perm,
        "orbits_B_points": orbits_B_points,
        "orbits_A_points": orbits_A_points,
        "orbits_B_lines": orbits_B_lines,
        "orbits_A_lines": orbits_A_lines,
    }
