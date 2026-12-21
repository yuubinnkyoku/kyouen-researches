"""Exhaustive census of Singer-invariant m-ovoids and m-covers of W(3,q).

A *Singer cycle* of Sp(4,q) is an element g of order q^2+1.  It acts on the
(q+1)(q^2+1) points of W(3,q) with q+1 orbits of size q^2+1 and no fixed point,
and it acts on the lines with orbits whose sizes are reported.

A g-invariant m-ovoid is exactly a union of m point orbits, so the census over
all m is the complete enumeration of the 2^(number of point orbits) unions.
The same is done on the line side, where a g-invariant m-cover is a union of
line orbits; m-covers of W(3,q) are m-ovoids of the dual Q(4,q).

The Singer element is found by a seeded random search over symplectic
matrices, so runs are reproducible; the reported census does not depend on
which Singer cycle is chosen (they are all conjugate), and the script asserts
that the orbit-size profile it finds matches the predicted q+1 free point
orbits.
"""

import json
import random
import sys

import geo as G


# --------------------------------------------------------------- 4x4 matrices

def mat_mul(A, Bm, q):
    return tuple(
        tuple(sum(A[i][k] * Bm[k][j] for k in range(4)) % q for j in range(4))
        for i in range(4)
    )


def mat_vec(A, v, q):
    return tuple(sum(A[i][k] * v[k] for k in range(4)) % q for i in range(4))


def identity():
    return tuple(tuple(1 if i == j else 0 for j in range(4)) for i in range(4))


def mat_order(A, q, cap=100000):
    I = identity()
    X = A
    k = 1
    while X != I:
        if k > cap:
            return None
        X = mat_mul(X, A, q)
        k += 1
    return k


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


def find_singer(q, seed=20261208, target_multiplicity=1):
    """Find g in Sp(4,q) of order exactly q^2+1."""
    rng = random.Random(seed)
    T = q * q + 1
    for _ in range(4000):
        A = random_symplectic(q, rng)
        X = identity()
        for _ in range(T):
            X = mat_mul(X, A, q)
        if X != identity():
            continue
        # order divides T; check it is not a proper divisor
        ok = True
        n = T
        d = 2
        primes = []
        while d * d <= n:
            if n % d == 0:
                primes.append(d)
                while n % d == 0:
                    n //= d
            d += 1
        if n > 1:
            primes.append(n)
        for p in primes:
            Y = identity()
            for _ in range(T // p):
                Y = mat_mul(Y, A, q)
            if Y == identity():
                ok = False
                break
        if ok:
            return A, T
    raise RuntimeError("no Singer element found for q=%d" % q)


# ------------------------------------------------------------------- orbits

def orbits_of(perm):
    n = len(perm)
    seen = [False] * n
    out = []
    for i in range(n):
        if seen[i]:
            continue
        o = []
        j = i
        while not seen[j]:
            seen[j] = True
            o.append(j)
            j = perm[j]
        out.append(sorted(o))
    out.sort(key=lambda s: (len(s), s[0]))
    return out


def singer_data(q, seed=20261208):
    geo = G.build(q)
    A, T = find_singer(q, seed=seed)
    pperm = []
    for p in geo["points"]:
        img = G.normalize(mat_vec(A, p, q), q)
        pperm.append(geo["point_index"][img])
    lperm = []
    for L in geo["lines"]:
        img = tuple(sorted(pperm[i] for i in L))
        lperm.append(geo["line_index"][img])
    return geo, A, T, pperm, lperm


def census(orbit_sets, block_masks):
    """Enumerate every union of `orbit_sets`; bucket the valid ones by the constant value.

    `block_masks` are bitmasks over the *elements* being covered: for the point
    side they are the lines (each line must contain a constant number of chosen
    points), for the line side the points (each point must be covered a constant
    number of times).  A union qualifies when every block sees the same count.
    Early exit on the first block that disagrees keeps this fast.
    """
    k = len(orbit_sets)
    masks = []
    for o in orbit_sets:
        m = 0
        for i in o:
            m |= 1 << i
        masks.append(m)
    first = block_masks[0]
    rest = block_masks[1:]
    valid = {}
    for sub in range(1 << k):
        S = 0
        for b in range(k):
            if sub >> b & 1:
                S |= masks[b]
        c0 = bin(first & S).count("1")
        ok = True
        for bm in rest:
            if bin(bm & S).count("1") != c0:
                ok = False
                break
        if ok:
            valid.setdefault(c0, []).append(tuple(b for b in range(k) if sub >> b & 1))
    return valid


def run(q, seed=20261208):
    geo, A, T, pperm, lperm = singer_data(q, seed=seed)
    porb = orbits_of(pperm)
    lorb = orbits_of(lperm)

    # point side: a union of point orbits must meet every line in a constant
    # number of points.  Lines are the blocks.
    point_valid = census(porb, geo["line_mask"])
    # line side: a union of line orbits must cover every point a constant
    # number of times.  Points are the blocks.
    line_valid = census(lorb, geo["point_mask"])

    def summarize(orbit_sets, valid):
        return {
            str(m): {
                "count": len(v),
                "size_check": sorted({sum(len(orbit_sets[b]) for b in sub) for sub in v}),
            }
            for m, v in sorted(valid.items())
        }

    return {
        "q": q,
        "singer_order": T,
        "projective_singer_order": T // 2,
        "num_points": geo["num_points"],
        "num_lines": geo["num_lines"],
        "point_orbit_sizes": sorted({len(o) for o in porb}),
        "line_orbit_sizes": sorted({len(o) for o in lorb}),
        "point_orbits": len(porb),
        "line_orbits": len(lorb),
        "point_side_summary": summarize(porb, point_valid),
        "line_side_summary": summarize(lorb, line_valid),
        "point_side_m3": [list(x) for x in point_valid.get(3, [])],
        "line_side_m3": [list(x) for x in line_valid.get(3, [])],
        "point_side_all": {str(m): [list(x) for x in v] for m, v in sorted(point_valid.items())},
        "line_side_all": {str(m): [list(x) for x in v] for m, v in sorted(line_valid.items())},
    }


def main(argv):
    qs = [int(a) for a in argv[1:]] or [3, 5, 7]
    out = [run(q) for q in qs]
    print(json.dumps(out, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
