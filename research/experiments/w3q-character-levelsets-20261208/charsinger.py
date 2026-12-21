"""Multiplicative-character model of the Singer-invariant m-ovoids of W(3,q).

Background.  Let g in Sp(4,q) have order T = q^2+1 (a Singer cycle / Coxeter
torus) and let V = F_q^4 with the symplectic form of `geo.py`.  Because g has
the four distinct eigenvalues z, z^q, z^-1, z^-q it acts irreducibly, so the
F_q[g]-module V is isomorphic to the field

    R = F_q[x] / (f),      f = characteristic polynomial of g,

with g acting as multiplication by x.  Fixing a cyclic vector e turns
p(x) -> p(g)e into an F_q-linear isomorphism phi : R -> V that intertwines
multiplication by x with g.

Consequences used below:

 * the F_q^*-orbit (i.e. the projective point) of phi(p) is the set
   {phi(lambda*p) : lambda in F_q^*}, so two elements p, p' of R^* give the same
   point of W(3,q) iff p'/p lies in F_q^*;
 * the g-orbit of that point is {phi(x^j p)}, so Singer orbits on points are
   the cosets of H = <x> * F_q^* in R^*;
 * |R^*| = q^4-1 and |H| = (q^2+1)(q-1)/2, so R^*/H is cyclic of order
   d = 2(q+1) -- exactly the number 2(q+1) of Singer orbits observed in
   research/experiments/w3q-singer-ladder-20261208.

A multiplicative character of R^* that is trivial on H is therefore a
character of the cyclic group Z/d, and a character of order n has level sets
of d/n Singer orbits, i.e. of (q+1)(q^2+1)/n points.  Such a level set can be
an m-ovoid only when n divides q+1, and then m = (q+1)/n.  The case n =
(q+1)/2 gives level sets of d/n = 4 orbits = 2(q^2+1) points, which is the
size of a 2-ovoid.

This module tests, for each divisor n of q+1 and each character of order n,
whether the level sets really are m-ovoids, and whether the (q+1)/2
Singer-invariant 2-ovoids found by exhaustive census are exactly those level
sets.
"""

import json
import random
import sys

import geo as G


# --------------------------------------------------------------- 4x4 matrices


def mat_mul(A, B, q):
    return tuple(
        tuple(sum(A[i][k] * B[k][j] for k in range(4)) % q for j in range(4))
        for i in range(4)
    )


def mat_vec(A, v, q):
    return tuple(sum(A[i][k] * v[k] for k in range(4)) % q for i in range(4))


def identity():
    return tuple(tuple(1 if i == j else 0 for j in range(4)) for i in range(4))


def mat_pow(A, e, q):
    R = identity()
    X = A
    while e:
        if e & 1:
            R = mat_mul(R, X, q)
        X = mat_mul(X, X, q)
        e >>= 1
    return R


def factor(n):
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def random_symplectic(q, rng):
    """Random element of Sp(4,q) built from a random symplectic basis."""
    while True:
        v1 = tuple(rng.randrange(q) for _ in range(4))
        if not any(v1):
            continue
        found = None
        for _ in range(400):
            v2 = tuple(rng.randrange(q) for _ in range(4))
            if G.B(v1, v2, q) == 1:
                found = v2
                break
        if found is None:
            continue
        v2 = found
        v3 = None
        for _ in range(4000):
            w = tuple(rng.randrange(q) for _ in range(4))
            if not any(w):
                continue
            if G.B(v1, w, q) == 0 and G.B(v2, w, q) == 0:
                v3 = w
                break
        if v3 is None:
            continue
        v4 = None
        for _ in range(4000):
            w = tuple(rng.randrange(q) for _ in range(4))
            if not any(w):
                continue
            if G.B(v1, w, q) or G.B(v2, w, q):
                continue
            if G.B(v3, w, q) == 1:
                v4 = w
                break
        if v4 is None:
            continue
        return tuple(tuple(v[j] for v in (v1, v2, v3, v4)) for j in range(4))


def find_singer(q, seed=20261208):
    """Find g in Sp(4,q) of order exactly q^2+1 (deterministic in `seed`)."""
    rng = random.Random(seed)
    T = q * q + 1
    primes = factor(T)
    for _ in range(4000):
        A = random_symplectic(q, rng)
        if mat_pow(A, T, q) != identity():
            continue
        if all(mat_pow(A, T // p, q) != identity() for p in primes):
            return A, T
    raise RuntimeError("no Singer element found for q=%d" % q)


# ------------------------------------------------------- characteristic polynomial


def poly_trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return tuple(p)


def poly_mul(a, b, q):
    out = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai % q:
            for j, bj in enumerate(b):
                if bj % q:
                    out[i + j] = (out[i + j] + ai * bj) % q
    return poly_trim(out)


def poly_sub(a, b, q):
    n = max(len(a), len(b))
    out = [0] * n
    for i in range(n):
        x = a[i] if i < len(a) else 0
        y = b[i] if i < len(b) else 0
        out[i] = (x - y) % q
    return poly_trim(out)


def det_poly(M, q):
    """Determinant of a square matrix whose entries are polynomials (mod q)."""
    n = len(M)
    if n == 1:
        return poly_trim(M[0][0])
    total = (0,)
    for j in range(n):
        minor = [[M[i][k] for k in range(n) if k != j] for i in range(1, n)]
        term = poly_mul(M[0][j], det_poly(minor, q), q)
        total = poly_sub(total, term, q) if j % 2 else poly_add(total, term, q)
    return total


def poly_add(a, b, q):
    n = max(len(a), len(b))
    out = [0] * n
    for i in range(n):
        x = a[i] if i < len(a) else 0
        y = b[i] if i < len(b) else 0
        out[i] = (x + y) % q
    return poly_trim(out)


def charpoly(A, q):
    """det(x*I - A) as a monic coefficient list, lowest degree first."""
    M = []
    for i in range(4):
        row = []
        for j in range(4):
            c = (-A[i][j]) % q
            if i == j:
                row.append(poly_trim((c, 1)))
            else:
                row.append(poly_trim((c,)))
        M.append(row)
    f = det_poly(M, q)
    assert len(f) == 5 and f[4] % q == 1, "characteristic polynomial not monic quartic"
    return f


# ------------------------------------------------------------------- ring R


class Ring:
    """F_q[x]/(f) for a monic irreducible quartic f, elements are 4-tuples."""

    def __init__(self, q, f):
        self.q = q
        self.f = tuple(c % q for c in f)

    def mul(self, a, b):
        q = self.q
        prod = [0] * 7
        for i in range(4):
            if a[i]:
                for j in range(4):
                    if b[j]:
                        prod[i + j] = (prod[i + j] + a[i] * b[j]) % q
        for d in range(6, 3, -1):
            c = prod[d]
            if c:
                prod[d] = 0
                for i in range(4):
                    prod[d - 4 + i] = (prod[d - 4 + i] - c * self.f[i]) % q
        return tuple(prod[:4])

    def one(self):
        return (1, 0, 0, 0)

    def x(self):
        return (0, 1, 0, 0)

    def pow(self, a, e):
        r = self.one()
        base = a
        while e:
            if e & 1:
                r = self.mul(r, base)
            base = self.mul(base, base)
            e >>= 1
        return r

    def order(self, a, N):
        """Order of a, given that a^N = 1."""
        assert self.pow(a, N) == self.one(), "element does not have order dividing N"
        o = N
        for p in factor(N):
            while o % p == 0 and self.pow(a, o // p) == self.one():
                o //= p
        return o

    def elements(self):
        q = self.q
        return [
            (a, b, c, d)
            for a in range(q)
            for b in range(q)
            for c in range(q)
            for d in range(q)
        ]


# ------------------------------------------------------------------- the model


def build_model(q, seed=20261208):
    """Return geo, the Singer element, the ring model and the isomorphism phi."""
    geo = G.build(q)
    A, T = find_singer(q, seed=seed)
    f = charpoly(A, q)
    R = Ring(q, f)

    # Pick a cyclic vector e: {e, A e, A^2 e, A^3 e} must be a basis.
    basis = None
    for e in [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)] + [
        (1, 1, 0, 0),
        (1, 0, 1, 0),
        (1, 0, 0, 1),
        (1, 1, 1, 0),
        (1, 1, 0, 1),
        (1, 0, 1, 1),
        (1, 1, 1, 1),
    ]:
        cand = [e]
        for _ in range(3):
            cand.append(mat_vec(A, cand[-1], q))
        if det_int(cand, q) % q:
            basis = cand
            break
    assert basis is not None, "no cyclic vector found"

    def phi(p):
        v = [0, 0, 0, 0]
        for i in range(4):
            c = p[i] % q
            if c:
                for k in range(4):
                    v[k] = (v[k] + c * basis[i][k]) % q
        return tuple(v)

    # x must have order exactly T in R^*, and f must be irreducible (R a field).
    assert R.order(R.x(), q ** 4 - 1) == T, "x does not have order q^2+1"
    N = q ** 4 - 1
    for r in R.elements():
        if r == (0, 0, 0, 0):
            continue
        if R.pow(r, N) != R.one():
            raise AssertionError("char poly reducible: nonzero non-unit in R")

    # A generator of R^* and the discrete logarithm table.
    gen = None
    for r in R.elements():
        if r == (0, 0, 0, 0):
            continue
        if R.order(r, N) == N:
            gen = r
            break
    assert gen is not None, "R^* is cyclic, a generator must exist"
    log = {}
    cur = R.one()
    for k in range(N):
        log[cur] = k
        cur = R.mul(cur, gen)
    assert cur == R.one() and len(log) == N

    # H = <x> * F_q^*, and R^*/H should be Z/d with H the multiples of d.
    # For q odd |H| = (q^2+1)(q-1)/2 and d = 2(q+1); for q even the two factors
    # meet trivially and d = q+1 (then a Singer orbit is already an ovoid).
    H = set()
    xp = R.one()
    for _ in range(T):
        for a in range(1, q):
            H.add(log[R.mul(xp, (a, 0, 0, 0))])
        xp = R.mul(xp, R.x())
    d = N // len(H)
    if q % 2:
        assert len(H) == (T * (q - 1)) // 2, "H has the wrong order"
        assert d == 2 * (q + 1), "unexpected index for odd q"
    else:
        assert len(H) == T, "unexpected index for even q"
        assert d == q + 1, "unexpected index for even q"
    assert H == set(range(0, N, d)), "H is not the subgroup of index d"

    # point -> coset index in Z/d
    point_of = geo["point_index"]
    coset = [None] * geo["num_points"]
    for r in R.elements():
        if r == (0, 0, 0, 0):
            continue
        p = point_of[G.normalize(phi(r), q)]
        i = log[r] % d
        if coset[p] is None:
            coset[p] = i
        else:
            assert coset[p] == i, "coset index not well defined on points"
    assert all(c is not None for c in coset)

    return {
        "geo": geo,
        "A": A,
        "T": T,
        "f": f,
        "R": R,
        "phi": phi,
        "log": log,
        "gen": gen,
        "d": d,
        "coset": coset,
        "N": N,
    }


def det_int(M, q):
    n = len(M)
    if n == 1:
        return M[0][0] % q
    total = 0
    for j in range(n):
        minor = [[M[i][k] for k in range(n) if k != j] for i in range(1, n)]
        term = M[0][j] * det_int(minor, q)
        total = total - term if j % 2 else total + term
    return total % q


# ------------------------------------------------------------------- geometry


def singer_orbits(geo, A, q):
    """Singer orbits on the points, as lists of point indices."""
    perm = []
    for p in geo["points"]:
        perm.append(geo["point_index"][G.normalize(mat_vec(A, p, q), q)])
    seen = [False] * len(perm)
    out = []
    for i in range(len(perm)):
        if seen[i]:
            continue
        o = []
        j = i
        while not seen[j]:
            seen[j] = True
            o.append(j)
            j = perm[j]
        out.append(sorted(o))
    out.sort(key=lambda s: s[0])
    return out


def mask_of(pts):
    m = 0
    for p in pts:
        m |= 1 << p
    return m


def ovoid_value(geo, mask):
    """The constant number of chosen points per line, or None if not constant."""
    val = None
    for lm in geo["line_mask"]:
        c = bin(mask & lm).count("1")
        if val is None:
            val = c
        elif val != c:
            return None
    return val


def all_blocks_of_size(orbit_sets, size, geo, target):
    """All unions of exactly `size` Singer orbits that are `target`-ovoids."""
    from itertools import combinations

    masks = [mask_of(o) for o in orbit_sets]
    out = []
    for comb in combinations(range(len(orbit_sets)), size):
        m = 0
        for i in comb:
            m |= masks[i]
        if ovoid_value(geo, m) == target:
            out.append(comb)
    return out


# --------------------------------------------------------------------- report


def run_q(q, verbose=True):
    model = build_model(q)
    geo = model["geo"]
    d = model["d"]
    coset = model["coset"]
    R = model["R"]
    orbits = singer_orbits(geo, model["A"], q)
    n_orb = len(orbits)
    assert n_orb == d, "orbit count %d != d %d" % (n_orb, d)
    orbit_of = [None] * geo["num_points"]
    for oi, o in enumerate(orbits):
        for p in o:
            orbit_of[p] = oi
    # every orbit is a single coset class
    orbit_coset = []
    for oi, o in enumerate(orbits):
        vals = {coset[p] for p in o}
        assert len(vals) == 1, "orbit %d spans several cosets" % oi
        orbit_coset.append(vals.pop())

    rec = {
        "q": q,
        "num_points": geo["num_points"],
        "num_lines": geo["num_lines"],
        "singer_order_T": model["T"],
        "charpoly": list(model["f"]),
        "point_orbits": n_orb,
        "orbit_size": len(orbits[0]),
        "orbit_size_expected": (q * q + 1) // 2,
        "index_d": d,
        "ring_unit_group": model["N"],
        "H_order": (model["T"] * (q - 1)) // 2,
        "levels": [],
        "block_census": None,
    }

    # ---- Sweep every divisor n of q+1 and every character of order n.
    for n in [e for e in range(1, q + 2) if (q + 1) % e == 0]:
        m = (q + 1) // n
        units = [c for c in range(n) if gcd(c, n) == 1]
        for c in units:
            levels = []
            ok = True
            for k in range(n):
                pts = [p for p in range(geo["num_points"]) if (c * coset[p]) % n == k]
                mask = mask_of(pts)
                val = ovoid_value(geo, mask)
                if val != m:
                    ok = False
                levels.append(val)
            rec["levels"].append(
                {
                    "n": n,
                    "m_expected": m,
                    "c": c,
                    "level_ovoid_values": levels,
                    "all_level_sets_are_m_ovoids": ok,
                    "num_orbits_per_level": d // n,
                }
            )

    # ---- Are the exhaustive 2-ovoid blocks exactly the n=(q+1)/2 level sets?
    half = (q + 1) // 2
    char_blocks = []
    for k in range(half):
        char_blocks.append(
            frozenset(oi for oi in range(n_orb) if orbit_coset[oi] % half == k)
        )
    char_ok = all(
        ovoid_value(geo, mask_of([p for p in range(geo["num_points"]) if orbit_of[p] in b]))
        == 2
        for b in char_blocks
    )
    disjoint = all(
        not (char_blocks[i] & char_blocks[j])
        for i in range(half)
        for j in range(i + 1, half)
    )
    rec["n_half_character_blocks"] = {
        "half": half,
        "count": len(char_blocks),
        "all_are_2_ovoids": char_ok,
        "pairwise_disjoint": disjoint,
        "union_size": sum(len(b) for b in char_blocks),
        "sizes": sorted(len(b) for b in char_blocks),
    }

    # ---- Exhaustive census of 2-ovoids as unions of 4 orbits (feasible q<=11)
    if n_orb <= 24:
        blocks = all_blocks_of_size(orbits, 4, geo, 2)
        rec["block_census"] = {
            "exhaustive": True,
            "num_2_ovoid_unions_of_4_orbits": len(blocks),
            "equals_character_blocks": sorted(frozenset(b) for b in blocks)
            == sorted(char_blocks),
        }
    else:
        rec["block_census"] = {
            "exhaustive": False,
            "reason": "C(%d,4) unions too slow here; the round-49 census "
            "(K1822) already counts exactly (q+1)/2 of them" % n_orb,
            "num_2_ovoid_unions_of_4_orbits": None,
            "equals_character_blocks": None,
        }

    if verbose:
        print(json.dumps(rec, sort_keys=True))
    return rec


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def main(argv):
    qs = [int(a) for a in argv[1:]] or [3, 5, 7, 11, 13]
    out = [run_q(q, verbose=False) for q in qs]
    print(json.dumps(out, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
