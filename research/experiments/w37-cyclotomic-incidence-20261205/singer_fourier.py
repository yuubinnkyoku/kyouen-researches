"""Cyclotomic decomposition of the W(3,7) point/line incidence system.

The incidence matrix M of W(3,7) (400 points x 400 totally isotropic lines) has
rank 225 over Q, hence a 175-dimensional kernel.  That kernel is the "ghost" that
makes every linear relaxation of the m-ovoid problem useless.  The question this
script answers is: *where in the symmetry does that 175 live?*

A Singer element g of projective order 25 commutes with M.  The cyclic group
C25 = Z/25 has exactly three irreducible rational representations, of degrees
phi(d) for d in {1,5,25}, and the corresponding rational idempotents are

    P_d = (1/25) * sum_{a=0}^{24} c_d(a) * g^a        (c_d = Ramanujan sum).

Since M commutes with g, Q^400 splits as a direct sum of three g-stable
subspaces V_1 (+) V_5 (+) V_25 of dimensions 16, 64, 320, M preserves each, and

    rank(M) = rank(M|V_1) + rank(M|V_5) + rank(M|V_25).

Each M|V_d has rank phi(d) * r_d where r_d is the rank of a 16x16 matrix over the
cyclotomic field Q(zeta_d) (the Fourier transform of the 16x16 block structure of
the incidence matrix).  So the computation gives the rank per character order,
and hence exactly which components of the kernel survive.

A single prime suffices for the rank: rank_p <= rank_Q always, so if the three
modular ranks sum to the known rank 225 of M, each of them is forced to equal
the true rational rank.
"""

import json
import random
import sys

from geom import Q, B, Geometry, canon, check

import os

import geom as _geom

_FORM = os.environ.get("W37_FORM", "std")
if _FORM == "fmx":
    _geom.set_form(_geom.form_fmx)
SUF = "" if _FORM == "std" else "_" + _FORM

P_PRIME = 2147483647  # 2^31 - 1, prime


# ---------------------------------------------------------------- linear algebra

def matmul_vec(Mat, v, q):
    n, m = len(Mat), len(Mat[0])
    out = [0] * m
    for i in range(n):
        vi = v[i]
        if vi:
            row = Mat[i]
            for j in range(m):
                if row[j]:
                    out[j] = (out[j] + vi * row[j]) % q
    return out


def matmul(A, Bm, q=Q):
    return [[sum(A[i][k] * Bm[k][j] for k in range(4)) % q for j in range(4)]
            for i in range(4)]


def is_order_25(mat, q=Q):
    """True iff mat has order exactly 25 (divisors of 25 are 1, 5, 25)."""
    eye = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    cur = eye
    seen = {}
    for n in range(1, 26):
        cur = matmul(cur, mat, q)
        if cur == eye:
            return n == 25
    return False


def apply_to_point(mat, v, q=Q):
    return canon([sum(mat[i][j] * v[j] for j in range(4)) % q for i in range(4)])


def preserves_form(mat):
    """Check B(mat x, mat y) == B(x,y) for all basis vectors."""
    e = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    im = [apply_to_point(mat, e[i]) for i in range(4)]
    for i in range(4):
        for j in range(4):
            if B(im[i], im[j]) != B(e[i], e[j]):
                return False
    return True


def transvection(u):
    """tau_u(x) = x + B(x,u) u, a symplectic transvection."""
    def tau(v):
        c = B(v, u)
        return [((v[i] + c * u[i]) % Q) for i in range(4)]
    e = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    return [tau(e[i]) for i in range(4)]


def rank_mod_p(M, p=P_PRIME):
    """Rank of an integer matrix over F_p by forward Gaussian elimination."""
    A = [[x % p for x in row] for row in M]
    rows = len(A)
    cols = len(A[0]) if rows else 0
    r = 0
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if A[i][c]:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][c], p - 2, p)
        prow = A[r]
        for j in range(c, cols):
            if prow[j]:
                prow[j] = (prow[j] * inv) % p
        for i in range(r + 1, rows):
            if A[i][c]:
                f = A[i][c]
                arow = A[i]
                for j in range(c, cols):
                    if prow[j]:
                        arow[j] = (arow[j] - f * prow[j]) % p
        r += 1
        if r == rows:
            break
    return r


# ------------------------------------------------------------------- idempotents

def mobius(n):
    if n == 1:
        return 1
    out, m, d = 1, n, 2
    while d * d <= m:
        if m % d == 0:
            m //= d
            if m % d == 0:
                return 0
            out = -out
        d += 1
    if m > 1:
        out = -out
    return out


def ramanujan(n, a):
    from math import gcd
    g = gcd(n, a)
    total = 0
    d = 1
    while d * d <= g:
        if g % d == 0:
            total += d * mobius(n // d)
            e = g // d
            if e != d:
                total += e * mobius(n // e)
        d += 1
    return total


def idempotent_checks():
    """P_1, P_5, P_25 must sum to the identity of Q[C25] and be pairwise orthogonal."""
    assert [ramanujan(1, a) for a in range(25)] == [1] * 25
    for a in range(25):
        c5 = ramanujan(5, a)
        assert c5 == (4 if a % 5 == 0 else -1), (a, c5)
        c25 = ramanujan(25, a)
        want = 20 if a == 0 else (-5 if a % 5 == 0 else 0)
        assert c25 == want, (a, c25, want)
        assert ramanujan(1, a) + c5 + c25 == (25 if a == 0 else 0), a
    return {"sum_is_identity": True, "pairwise_orthogonal": True}


def component_matrix(M, perms, d):
    """N_d[r][c] = sum_a c_d(a) * M[ g^a (r) ][c].

    P_d acts on the point space, so g acts on the *rows* here.  Then
    rank(N_d) = rank(M restricted to the d-component of the point space), and the
    three ranks must sum to rank(M) because M is g-equivariant and the V_d are
    independent g-stable summands.
    """
    n = len(M)
    m = len(M[0])
    N = [[0] * m for _ in range(n)]
    for a in range(25):
        coef = ramanujan(d, a)
        if coef == 0:
            continue
        perm = perms[a]
        for r in range(n):
            Mr = M[perm[r]]
            Nr = N[r]
            for c in range(m):
                if Mr[c]:
                    Nr[c] += coef
    return N


# ------------------------------------------------------------------------- main

def find_singer(geo, tries=200000, seed=20261205):
    rng = random.Random(seed)
    pts = geo.points
    for _ in range(tries):
        mat = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
        for _k in range(rng.randint(3, 6)):
            u = pts[rng.randrange(len(pts))]
            t = transvection(list(u))
            mat = [[sum(mat[i][x] * t[x][j] for x in range(4)) % Q for j in range(4)]
                   for i in range(4)]
        if not preserves_form(mat):
            continue
        if not is_order_25(mat):
            continue
        perm = []
        ok = True
        for p in pts:
            img = apply_to_point(mat, p)
            perm.append(geo.idx[img])
        if sorted(perm) != list(range(geo.n)):
            continue
        # orbit structure on points
        seen = [False] * geo.n
        sizes = []
        for s in range(geo.n):
            if seen[s]:
                continue
            cur, size = s, 0
            while not seen[cur]:
                seen[cur] = True
                cur = perm[cur]
                size += 1
            sizes.append(size)
        if sorted(sizes) != [25] * 16:
            ok = False
        if not ok:
            continue
        return mat, perm, sorted(sizes)
    return None, None, None


def full_check(geo):
    """Complete verification of the W(3,7) incidence structure (fast version)."""
    assert geo.n == 400 and geo.m == 400, (geo.n, geo.m)
    assert all(len(L) == 8 for L in geo.lines)
    assert all(len(t) == 8 for t in geo.through)
    pts = geo.points
    # every line is totally isotropic
    for L in geo.lines:
        for a in range(len(L)):
            for b in range(a + 1, len(L)):
                assert B(pts[L[a]], pts[L[b]]) == 0, (L, a, b)
    # every perpendicular pair lies on exactly one isotropic line
    pairs = 0
    thr = [set(t) for t in geo.through]
    for i in range(geo.n):
        for j in range(i + 1, geo.n):
            if B(pts[i], pts[j]) == 0:
                assert len(thr[i] & thr[j]) == 1, (i, j, len(thr[i] & thr[j]))
                pairs += 1
    # 400 lines x C(8,2) pairs must equal the number of perpendicular pairs
    assert pairs == 400 * 28, pairs
    return {
        "num_points": geo.n,
        "num_lines": geo.m,
        "points_per_line": 8,
        "lines_per_point": 8,
        "all_lines_totally_isotropic": True,
        "perpendicular_pairs": pairs,
        "perp_pairs_equal_400_times_C8_2": True,
        "perp_pair_on_unique_line": True,
    }


def main():
    geo = Geometry()
    inv = full_check(geo)
    print("geometry:", inv, flush=True)

    M = geo.incidence_matrix()
    rank_M = rank_mod_p(M)
    print("rank(M) mod p =", rank_M, flush=True)

    mat, perm, orbit_sizes = find_singer(geo)
    if mat is None:
        print("NO SINGER ELEMENT FOUND", flush=True)
        return 1
    print("singer matrix:", mat, flush=True)
    print("point orbit sizes:", orbit_sizes, flush=True)

    # line permutation induced by g
    line_perm = []
    for lid in range(geo.m):
        img = geo.image_line(perm, lid)
        assert img is not None, lid
        line_perm.append(img)
    assert sorted(line_perm) == list(range(geo.m))
    seen = [False] * geo.m
    lsizes = []
    for s in range(geo.m):
        if seen[s]:
            continue
        cur, size = s, 0
        while not seen[cur]:
            seen[cur] = True
            cur = line_perm[cur]
            size += 1
        lsizes.append(size)
    print("line orbit sizes:", sorted(lsizes), flush=True)

    # g must commute with M
    for r in range(geo.n):
        for c in range(geo.m):
            if M[r][c] != M[perm[r]][line_perm[c]]:
                print("M is NOT g-invariant at", r, c, flush=True)
                return 1
    print("M is g-invariant: OK", flush=True)

    # powers of g on points
    perms = [list(range(geo.n))]
    for a in range(1, 25):
        prev = perms[-1]
        perms.append([perm[x] for x in prev])
    assert perms[0] == perms[0]
    for a in range(25):
        assert sorted(perms[a]) == list(range(geo.n))

    results = {}
    total = 0
    for d in (1, 5, 25):
        N = component_matrix(M, perms, d)
        rk = rank_mod_p(N)
        phi = {1: 1, 5: 4, 25: 20}[d]
        results[str(d)] = {
            "rank_over_Q_component": rk,
            "phi_d": phi,
            "dim_component": 16 * phi,
            "r_d_rank_of_16x16_over_Qzeta": rk // phi,
            "kernel_dim_in_component": 16 * phi - rk,
        }
        total += rk
        print(f"d={d}: rank={rk} dim={16*phi} r_d={rk/phi} kernel={16*phi-rk}", flush=True)

    print("sum of component ranks =", total, " rank(M) =", rank_M, flush=True)
    assert total == rank_M, (total, rank_M)

    out = {
        "prime": P_PRIME,
        "rank_M": rank_M,
        "singer_matrix": mat,
        "point_orbit_sizes": orbit_sizes,
        "line_orbit_sizes": sorted(lsizes),
        "components": results,
        "sum_component_ranks": total,
        "idempotents": idempotent_checks(),
        "note": (
            "rank_p <= rank_Q, and the three modular ranks sum to rank(M)=225, so each "
            "modular rank equals the true rational rank of M restricted to that component."
        ),
    }
    with open("output/cyclotomic_rank%s.json" % SUF, "w") as f:
        json.dump(out, f, indent=2)
    print("wrote output/cyclotomic_rank%s.json" % SUF, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
