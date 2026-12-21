"""Independent re-derivation of CLAIM C: the table of Galois-stable 6-point sets in PG(2, F_2bar)
by Frobenius orbit type, over char 2.  No repository modules are imported.

Conventions (as stated in the claim):
  * points of PG(2, F_{2^m}) are normalised triples (first non-zero coordinate = 1);
  * Frobenius is x -> x^2 on coordinates; a "Galois-stable set of orbit type lambda" is a
    6-element set of points whose Frobenius orbits have sizes exactly the parts of lambda;
    all its points lie in F_{2^k} with k | lambda_i, so it is enough to work inside
    F_{2^m} with m = lcm(lambda);
  * general position = no 3 points collinear AND the 6 points are not on any conic, tested by
    the vanishing of the 6x6 determinant of (x^2, xy, xz, y^2, yz, z^2) at the six points.
"""

import itertools
import json
from collections import Counter, defaultdict
from math import gcd

# x^m + ... + 1, one irreducible per degree 1..6 (irreducibility checked below)
MODS = {1: 0b11, 2: 0b111, 3: 0b1011, 4: 0b10011, 5: 0b100101, 6: 0b1000011}


def poly_rem(a, b):
    """Remainder of a modulo b, both as bit patterns over F_2."""
    db = b.bit_length() - 1
    while a and a.bit_length() - 1 >= db:
        a ^= b << (a.bit_length() - 1 - db)
    return a


def is_irreducible(m, mod):
    for d in range(1, m // 2 + 1):
        for f in range(1 << d, 1 << (d + 1)):
            if poly_rem(mod, f) == 0:
                return False, bin(f)
    return True, None


class GF(object):
    """GF(2^m) with elements as ints < 2^m; addition is XOR."""

    def __init__(self, m):
        self.m = m
        self.q = 1 << m
        self.mod = MODS[m]
        ok, witness = is_irreducible(m, self.mod)
        if not ok:
            raise ValueError("modulus for m=%d is reducible (factor %s)" % (m, witness))

    def add(self, a, b):
        return a ^ b

    def mul(self, a, b):
        r = 0
        x, y = a, b
        while y:
            if y & 1:
                r ^= x
            y >>= 1
            x <<= 1
        for d in range(2 * self.m - 2, self.m - 1, -1):
            if (r >> d) & 1:
                r ^= self.mod << (d - self.m)
        return r

    def pw(self, a, e):
        r = 1
        while e:
            if e & 1:
                r = self.mul(r, a)
            a = self.mul(a, a)
            e >>= 1
        return r

    def inv(self, a):
        if a == 0:
            raise ZeroDivisionError
        return self.pw(a, self.q - 2) if self.q > 2 else 1


def normalise(f, P):
    a, b, c = P
    if a:
        ia = f.inv(a)
        return (1, f.mul(b, ia), f.mul(c, ia))
    if b:
        ib = f.inv(b)
        return (0, 1, f.mul(c, ib))
    return (0, 0, 1)


def pg2(f):
    out = set()
    for a in range(f.q):
        for b in range(f.q):
            for c in range(f.q):
                if not (a or b or c):
                    continue
                out.add(normalise(f, (a, b, c)))
    return sorted(out)


def frob(f, P):
    return normalise(f, (f.mul(P[0], P[0]), f.mul(P[1], P[1]), f.mul(P[2], P[2])))


def orbit(f, P):
    o = [P]
    cur = frob(f, P)
    while cur != P:
        o.append(cur)
        cur = frob(f, cur)
    return o


def det(f, M):
    """Determinant over GF(2^m); signs are trivial in characteristic 2."""
    n = len(M)
    A = [row[:] for row in M]
    d = 1
    for c in range(n):
        piv = None
        for r in range(c, n):
            if A[r][c]:
                piv = r
                break
        if piv is None:
            return 0
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
        d = f.mul(d, A[c][c])
        ia = f.inv(A[c][c])
        Ac = [f.mul(x, ia) for x in A[c]]
        A[c] = Ac
        for r in range(c + 1, n):
            if A[r][c]:
                fac = A[r][c]
                A[r] = [A[r][k] ^ f.mul(fac, Ac[k]) for k in range(n)]
    return d


def collinear(f, P, Q, R):
    return det(f, [list(P), list(Q), list(R)]) == 0


def conic_det(f, ps):
    M = []
    for (x, y, z) in ps:
        M.append([f.mul(x, x), f.mul(x, y), f.mul(x, z),
                  f.mul(y, y), f.mul(y, z), f.mul(z, z)])
    return det(f, M)


def general_position(f, ps):
    for tri in itertools.combinations(range(6), 3):
        i, j, k = tri
        if collinear(f, ps[i], ps[j], ps[k]):
            return False
    return conic_det(f, ps) != 0


def has_collinear_triple(f, ps):
    for i, j, k in itertools.combinations(range(6), 3):
        if collinear(f, ps[i], ps[j], ps[k]):
            return True
    return False


TYPES = [(6,), (5, 1), (4, 2), (4, 1, 1), (3, 3), (3, 2, 1),
         (3, 1, 1, 1), (2, 2, 2), (2, 2, 1, 1), (2, 1, 1, 1, 1), (1, 1, 1, 1, 1, 1)]


def lcm_of(parts):
    m = 1
    for p in parts:
        m = m * p // gcd(m, p)
    return m


def orbit_pools(m):
    """{orbit size: [sorted tuple of points, ...]} for PG(2, F_{2^m})."""
    f = GF(m)
    pts = pg2(f)
    pools = defaultdict(list)
    seen = set()
    for P in pts:
        if P in seen:
            continue
        o = orbit(f, P)
        seen.update(o)
        pools[len(o)].append(tuple(sorted(o)))
    return f, pools, len(pts)


def type_census(lam):
    m = lcm_of(lam)
    f, pools, npts = orbit_pools(m)
    need = Counter(lam)
    sizes = sorted(need)
    for k in sizes:
        if len(pools[k]) < need[k]:
            return {"type": list(lam), "m": m, "points": npts,
                    "orbits": {str(k): len(pools[k]) for k in sorted(pools)},
                    "sets": 0, "general_position": 0, "note": "too few orbits"}
    groups = [list(itertools.combinations(pools[k], need[k])) for k in sizes]
    total = nocoll = gp = 0
    for combo in itertools.product(*groups):
        ps = [p for grp in combo for o in grp for p in o]
        if len(ps) != 6 or len(set(ps)) != 6:
            continue
        total += 1
        if has_collinear_triple(f, ps):
            continue
        nocoll += 1
        if conic_det(f, ps) != 0:
            gp += 1
    return {"type": list(lam), "m": m, "points": npts,
            "orbits": {str(k): len(pools[k]) for k in sorted(pools)},
            "sets": total, "no_three_collinear": nocoll, "general_position": gp}


CLAIMED = {(6,): (679, 224), (5, 1): (1470, 672), (4, 2): (441, 0), (4, 1, 1): (1323, 378),
           (3, 3): (231, 0), (3, 2, 1): (1078, 56), (3, 1, 1, 1): (770, 168),
           (2, 2, 2): (35, 7), (2, 2, 1, 1): (441, 0), (2, 1, 1, 1, 1): (245, 7),
           (1, 1, 1, 1, 1, 1): (7, 0)}


def main():
    print("modulus irreducibility:", {m: is_irreducible(m, MODS[m])[0] for m in MODS})
    print("point counts of PG(2, F_2^m):",
          {m: (2 ** (2 * m) + 2 ** m + 1) for m in range(1, 7)})
    rows = []
    for lam in TYPES:
        r = type_census(lam)
        c = CLAIMED[lam]
        r["claimed"] = list(c)
        r["sets_ok"] = (r["sets"] == c[0])
        r["gp_ok"] = (r["general_position"] == c[1])
        rows.append(r)
        print("%-16s m=%d  orbits=%-32s sets=%5d (claim %5d) %s  gp=%4d (claim %4d) %s"
              % (str(lam), r["m"],
                 ",".join("%s:%d" % (k, v) for k, v in r["orbits"].items()),
                 r["sets"], c[0], "OK " if r["sets_ok"] else "MISMATCH",
                 r["general_position"], c[1], "OK " if r["gp_ok"] else "MISMATCH"))
    out = {"irreducible": {str(m): is_irreducible(m, MODS[m])[0] for m in MODS},
           "rows": rows,
           "all_sets_ok": all(r["sets_ok"] for r in rows),
           "all_gp_ok": all(r["gp_ok"] for r in rows)}
    with open("out_c.json", "w") as fh:
        json.dump(out, fh, indent=1)
    print()
    print("all total-set counts match:", out["all_sets_ok"],
          "| all general-position counts match:", out["all_gp_ok"])
    return out


if __name__ == "__main__":
    main()
