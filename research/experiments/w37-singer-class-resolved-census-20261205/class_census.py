"""Class-resolved Singer census for W(3,7): all six classes of order-25 elements.

Why five.  An element g of order 25 has all eigenvalues of order exactly 25, so they
are PRIMITIVE 25th roots: the exponent a lies in (Z/25)^*, a group of order 20.  Its
eigenvalue set is the cyclotomic coset {a, 7a, 49a, 343a} = {a, 7a, -a, -7a} mod 25,
and ord_25(7) = 4, so the cosets have size 4 and there are 20/4 = 5 of them.  Because
x^25 - 1 factors over GF(7) into x - 1 plus quartics, the characteristic polynomial of
g is exactly one irreducible quartic, and the coset is a complete invariant of the
GL(4,7)-class.  Every one of the five cosets is closed under negation, so each carries
a g-invariant non-degenerate alternating form and is realisable in Sp(4,7).  Hence
exactly five classes.

(The coset {5,10,15,20} is NOT among them: its elements have order 5, and an element
of order 25 cannot have such an eigenvalue.)

This matters because a Singer-invariant census is a statement about ONE element.
K1697 reports no g-invariant line-side m-ovoid for any m; the previous round found a
g-invariant spread for a different element.  The table below settles which of those
zeros are properties of W(3,7) and which are properties of the element.

The summation index is the trap here.  For the POINT side, the number of points of
Y in orbit j must satisfy sum_{j in comb} N[k][j] = m for every LINE orbit k.  For
the LINE side it is sum_{k in comb} N[k][j] = m for every POINT orbit j.  The index
being summed swaps sides; mixing them makes one side reproduce the other's answer.
"""

import itertools
import json
import sys

Q = 7

# ------------------------------------------------------------------ GF(7) basics

def matmul(A, B, q=Q):
    n, m, p = len(A), len(B), len(B[0])
    return [[sum(A[i][k] * B[k][j] for k in range(m)) % q for j in range(p)]
            for i in range(n)]


def matpow(A, e, q=Q):
    n = len(A)
    R = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    while e:
        if e & 1:
            R = matmul(R, A, q)
        A = matmul(A, A, q)
        e >>= 1
    return R


def eye(n, q=Q):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def det4(M, q=Q):
    n = len(M)
    A = [row[:] for row in M]
    d = 1
    for c in range(n):
        piv = next((i for i in range(c, n) if A[i][c] % q), None)
        if piv is None:
            return 0
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
            d = -d
        d = (d * A[c][c]) % q
        inv = pow(A[c][c], q - 2, q)
        for i in range(c + 1, n):
            f = (A[i][c] * inv) % q
            if f:
                for j in range(c, n):
                    A[i][j] = (A[i][j] - f * A[c][j]) % q
    return d % q


def charpoly(M, q=Q):
    """Monic characteristic polynomial of a 4x4 matrix over GF(q), low to high.

    Faddeev-LeVerrier; the divisions by 1,2,3,4 are invertible mod 7.
    """
    n = len(M)
    I = eye(n, q)
    A = [row[:] for row in M]
    coeffs = [0] * (n + 1)
    coeffs[n] = 1
    for k in range(1, n + 1):
        # A_k = M * (A_{k-1} + c_{n-k+1} I)
        if k == 1:
            Ak = [row[:] for row in M]
        else:
            shifted = [[(A[i][j] + (coeffs[n - k + 2] if i == j else 0)) % q
                        for j in range(n)] for i in range(n)]
            Ak = matmul(M, shifted, q)
        A = Ak
        tr = sum(A[i][i] for i in range(n)) % q
        coeffs[n - k] = (-tr * pow(k, q - 2, q)) % q
    return coeffs


# ------------------------------------------------------------------- GF(7^4)

def poly_mulmod(a, b, f, q=Q):
    prod = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                prod[i + j] = (prod[i + j] + x * y) % q
    n = len(f)  # monic modulus of degree n, f holds the coefficients of x^0..x^(n-1)
    while len(prod) > n:
        c = prod.pop()
        if c:
            shift = len(prod) - n
            for k, fk in enumerate(f):
                prod[shift + k] = (prod[shift + k] - c * fk) % q
    return tuple(prod + [0] * (n - len(prod)))


def poly_powmod(a, e, f, q=Q):
    r = (1,) + (0,) * (len(f) - 1)
    b = a
    while e:
        if e & 1:
            r = poly_mulmod(r, b, f)
        b = poly_mulmod(b, b, f)
        e >>= 1
    return r


def is_irreducible_quartic(f, q=Q):
    """No roots in GF(q) and x^(q^2) = x mod f implies irreducible for degree 4."""
    for x in range(q):
        val = 1                      # leading coefficient of the monic quartic
        for c in reversed(f):        # then c3, c2, c1, c0
            val = (val * x + c) % q
        if val == 0:
            return False
    # f is irreducible of degree 4 iff it has no root in GF(q) and does NOT divide
    # x^(q^2) - x.  Dividing x^(q^2)-x means f is a product of two quadratics (every
    # element of GF(q^2) satisfies that equation), so the test is r != x.
    x = (0, 1, 0, 0)
    r = poly_powmod(x, q * q, f)
    if r == x:
        return False
    # also exclude f = g^2 for an irreducible quadratic g.  Such an f has no root in
    # GF(q) and is not squarefree, so x^(q^2) - x does NOT vanish on it and it would
    # slip through the divisor test above.
    for c0 in range(q):
        for c1 in range(q):
            g = (c0, c1, 1)                      # monic quadratic x^2 + c1 x + c0
            prod = [0] * 5
            for i in range(3):
                for j in range(3):
                    prod[i + j] = (prod[i + j] + g[i] * g[j]) % q
            if prod[4] % q == 1 and tuple(prod[:4]) == tuple(f):
                return False
    return True


def find_zeta(f):
    """An element of order exactly 25 in GF(7^4)^* = GF(7)[t]/(f), |.| = 2400."""
    one = (1, 0, 0, 0)
    cands = [(a, b, c, d) for a in range(7) for b in range(7)
             for c in range(7) for d in range(7) if (a, b, c, d) != (0, 0, 0, 0)]
    for cand in cands:
        z = poly_powmod(cand, 2400 // 25, f)
        if z == one:
            continue
        if poly_powmod(z, 25, f) != one:
            continue
        if poly_powmod(z, 5, f) == one:
            continue
        return z
    return None


def mult_matrix(h, f):
    """4x4 matrix over GF(7) of multiplication by h in GF(7)[t]/(f)."""
    cols = []
    for i in range(4):
        e = tuple(1 if k == i else 0 for k in range(4))
        cols.append(poly_mulmod(h, e, f))
    return [[cols[j][i] for j in range(4)] for i in range(4)]


# ------------------------------------------------------- invariant symplectic form

def invariant_form(g):
    """Solve B(gx,gy) = B(x,y) for an alternating 4x4 B; return a nondegenerate one."""
    pairs = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    idx = {p: k for k, p in enumerate(pairs)}
    xI = eye(4)
    cols = [matmul(g, [[xI[i][j]] for i in range(4)]) for j in range(4)]
    # gx[a] must be the vector g * e_a, i.e. the a-th COLUMN of g: (g e_a)_i = g[i][a].
    gx = [[cols[j][i][0] for i in range(4)] for j in range(4)]

    def Bcol(u, v, c):
        i, j = pairs[c]
        return (u[i] * v[j] - u[j] * v[i]) % Q

    rows = []
    for (a, b) in pairs:                       # equation from basis pair (a,b)
        row = [0] * 6
        for c in range(6):
            row[c] = (Bcol(gx[a], gx[b], c) - Bcol(xI[a], xI[b], c)) % Q
        rows.append(row)
    # nullspace over GF(7)
    A = [r[:] for r in rows]
    piv = []
    r = 0
    for c in range(6):
        p = next((i for i in range(r, len(A)) if A[i][c] % Q), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        inv = pow(A[r][c], Q - 2, Q)
        A[r] = [(x * inv) % Q for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] % Q:
                f = A[i][c]
                A[i] = [(A[i][k] - f * A[r][k]) % Q for k in range(6)]
        piv.append(c)
        r += 1
    free = [c for c in range(6) if c not in piv]
    sols = []
    for fc in free:
        v = [0] * 6
        v[fc] = 1
        for i, pc in enumerate(piv):
            v[pc] = (-A[i][fc]) % Q
        sols.append(v)
    for v in sols:
        J = [[0] * 4 for _ in range(4)]
        for k, (i, j) in enumerate(pairs):
            J[i][j] = v[k] % Q
            J[j][i] = (-v[k]) % Q
        if det4(J) % Q:
            return J, len(sols)
    return None, len(sols)


# ------------------------------------------------------------------- geometry

def build_geometry(J):
    pts = set()
    for a in range(Q):
        for b in range(Q):
            for c in range(Q):
                for d in range(Q):
                    v = (a, b, c, d)
                    if v == (0, 0, 0, 0):
                        continue
                    for x in v:
                        if x:
                            inv = pow(x, Q - 2, Q)
                            pts.add(tuple((inv * y) % Q for y in v))
                            break
    points = sorted(pts)
    idx = {p: i for i, p in enumerate(points)}

    def B(u, v):
        return sum(J[i][j] * u[i] * v[j] for i in range(4) for j in range(4)) % Q

    lines = {}
    for i, p in enumerate(points):
        for j in range(i + 1, len(points)):
            q = points[j]
            if B(p, q) % Q:
                continue
            mem = set()
            for a in range(Q):
                for b in range(Q):
                    if a == 0 and b == 0:
                        continue
                    w = [(a * p[k] + b * q[k]) % Q for k in range(4)]
                    for x in w:
                        if x:
                            inv = pow(x, Q - 2, Q)
                            mem.add(tuple((inv * y) % Q for y in w))
                            break
            lines[frozenset(mem)] = sorted(idx[m] for m in mem)
    lines = sorted(lines.values())
    through = [[] for _ in points]
    for lid, L in enumerate(lines):
        for p in L:
            through[p].append(lid)
    return points, lines, through, B


def orbits(perm, n):
    seen = [False] * n
    out = []
    for s in range(n):
        if seen[s]:
            continue
        cur, o = s, []
        while not seen[cur]:
            seen[cur] = True
            o.append(cur)
            cur = perm[cur]
        out.append(o)
    return out


def main():
    # an irreducible quartic over GF(7)
    f = None
    for c0 in range(7):
        for c1 in range(7):
            for c2 in range(7):
                for c3 in range(7):
                    cand = (c0, c1, c2, c3)
                    if is_irreducible_quartic(cand):
                        f = cand
                        break
                if f:
                    break
            if f:
                break
        if f:
            break
    assert f is not None, "no irreducible quartic found"
    print("irreducible quartic f =", f, flush=True)
    z = find_zeta(f)
    assert z is not None, "no element of order 25"
    print("zeta of order 25:", z, flush=True)

    coset_reps = [1, 2, 3, 6, 9]   # one per orbit of x -> 7x on (Z/25)^*
    results = {}
    charpolys = {}
    for a in coset_reps:
        h = poly_powmod(z, a, f)
        g = mult_matrix(h, f)
        assert matpow(g, 25) == eye(4), (a, "order is not 25")
        assert matpow(g, 5) != eye(4)
        cp = charpoly(g)
        charpolys[a] = cp
        J, soldim = invariant_form(g)
        assert J is not None, (a, "no nondegenerate invariant form")
        points, lines, through, B = build_geometry(J)
        assert len(points) == 400, len(points)
        assert len(lines) == 400, len(lines)
        assert all(len(t) == 8 for t in through)
        assert all(len(L) == 8 for L in lines)

        idx = {p: i for i, p in enumerate(points)}

        def apply(v):
            w = [sum(g[i][j] * v[j] for j in range(4)) % Q for i in range(4)]
            for x in w:
                if x:
                    inv = pow(x, Q - 2, Q)
                    return tuple((inv * y) % Q for y in w)
            raise ValueError

        perm = [idx[apply(p)] for p in points]
        assert sorted(perm) == list(range(400))
        porbs = orbits(perm, 400)
        lmap = {frozenset(L): i for i, L in enumerate(lines)}
        lperm = []
        for L in lines:
            img = lmap.get(frozenset(perm[p] for p in L))
            assert img is not None
            lperm.append(img)
        lorbs = orbits(lperm, 400)
        psizes = sorted(len(o) for o in porbs)
        lsizes = sorted(len(o) for o in lorbs)
        print(f"class {a}: chars {cp} orbit sizes P{set(psizes)} L{set(lsizes)} "
              f"nP {len(porbs)} nL {len(lorbs)} form-sol-dim {soldim}", flush=True)
        if psizes != [25] * 16 or lsizes != [25] * 16:
            results[a] = {"charpoly": cp, "orbit_sizes": [psizes, lsizes],
                          "skip": "orbits are not 16x25"}
            continue

        N = [[0] * 16 for _ in range(16)]
        for k, korb in enumerate(lorbs):
            for j, po in enumerate(porbs):
                N[k][j] = sum(1 for L in korb if po[0] in lines[L])
        assert set(sum(r) for r in N) == {8}
        assert set(sum(N[k][j] for k in range(16)) for j in range(16)) == {8}

        point_side, line_side = {}, {}
        for m in range(0, 9):
            r = 2 * m
            pc = sum(1 for comb in itertools.combinations(range(16), r)
                     if all(sum(N[k][j] for j in comb) == m for k in range(16)))
            lc = sum(1 for comb in itertools.combinations(range(16), r)
                     if all(sum(N[k][j] for k in comb) == m for j in range(16)))
            point_side[str(m)] = pc
            line_side[str(m)] = lc
        print(f"  point {[point_side[str(m)] for m in range(9)]}", flush=True)
        print(f"  line  {[line_side[str(m)] for m in range(9)]}", flush=True)
        results[a] = {"charpoly": cp, "form_solution_dim": soldim,
                      "point_side": point_side, "line_side": line_side, "N": N}

    cps = [tuple(v) for v in charpolys.values()]
    assert len(set(cps)) == 5, cps
    print("five distinct irreducible characteristic polynomials: OK", flush=True)
    with open("output/class_resolved_census.json", "w") as fh:
        json.dump({"quartic": list(f), "zeta": list(z),
                   "charpolys": {str(k): v for k, v in charpolys.items()},
                   "results": {str(k): v for k, v in results.items()}}, fh, indent=2)
    print("wrote output/class_resolved_census.json", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
