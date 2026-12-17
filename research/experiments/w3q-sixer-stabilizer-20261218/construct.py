"""From a Galois-stable sixer to an explicit cubic equation over F_2.

Six Galois-stable points of PG(2) in general position span a 4-dimensional space of cubics;
the map PG(2) -> PG(3) they define is the anticanonical map, and the image is a smooth cubic
surface.  The cubic relation G(y_0, y_1, y_2, y_3) = 0 among four basis cubics is found by
imposing G(C(P)) = 0 at every point P of PG(2, F_{2^m}): a nonzero form of degree 9 cannot
vanish on all of PG(2, F_{2^m}) once 2^m > 9, so the conditions are exact.

Everything is F_2 linear algebra: in `fields.gf(2**m)` the base-2 digits of an element are its
coordinates in the polynomial basis, so one equation over F_{2^m} is m equations over F_2.
"""
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R130 = os.path.join(os.path.dirname(HERE), "w3q-arithmetic-defect-20261217")
for path in (R130, HERE):
    if path in sys.path:
        sys.path.remove(path)
    sys.path.insert(0, path)

import cubic  # noqa: E402
import orbits  # noqa: E402
import shapes  # noqa: E402

MONO3 = [(a, b, c) for a in range(4) for b in range(4) for c in range(4) if a + b + c == 3]
MONO_Y = [(a, b, c, d) for a in range(4) for b in range(4) for c in range(4) for d in range(4)
          if a + b + c + d == 3]


def bits(x, m):
    return [(x >> i) & 1 for i in range(m)]


def monomial_at(F, pt, exps):
    acc = F.one
    for coord, e in zip(pt, exps):
        for _ in range(e):
            acc = F.mul(acc, coord)
    return acc


def solve_f2(rows, ncols):
    """Nullspace over F_2 of a bit matrix."""
    m = [row[:] for row in rows]
    pivots = []
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, len(m)):
            if m[i][c]:
                piv = i
                break
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        for i in range(len(m)):
            if i != r and m[i][c]:
                m[i] = [m[i][k] ^ m[r][k] for k in range(ncols)]
        pivots.append(c)
        r += 1
        if r == len(m):
            break
    free = [c for c in range(ncols) if c not in pivots]
    basis = []
    for fc in free:
        v = [0] * ncols
        v[fc] = 1
        for i, pc in enumerate(pivots):
            v[pc] = m[i][fc]
        basis.append(v)
    return basis


def cubics_through(points, Fb, m):
    """Basis (over F_2) of the cubics through the points, as 10-bit vectors."""
    rows = []
    for pt in points:
        vals = [monomial_at(Fb, pt, e) for e in MONO3]
        for bit in range(m):
            rows.append([bits(v, m)[bit] for v in vals])
    return solve_f2(rows, len(MONO3))


def eval_field(coeffs, pt, Fb):
    acc = Fb.zero
    for c, e in zip(coeffs, MONO3):
        if c:
            acc = Fb.add(acc, monomial_at(Fb, pt, e))
    return acc


def relation(basis, Fb, m, r=4):
    """The cubic relation among four basis cubics, as 20 F_2 coefficients over MONO_Y.

    The identity G(C(P)) = 0 is a degree-9 form in (x, y, z); a nonzero such form cannot
    vanish on all of PG(2, F_{2^r}) once 2^r > 9, so r >= 4 makes the conditions exact.
    Evaluating at the configuration field alone is NOT enough (F_4 has only 21 points).
    """
    Fr = shapes.get_field(2 ** r)
    mr = r
    pts = shapes.pg2_points(Fr)
    rows = []
    for pt in pts:
        y = [eval_field(c, pt, Fr) for c in basis]
        vals = []
        for alpha in MONO_Y:
            prod = Fr.one
            for i, a in enumerate(alpha):
                for _ in range(a):
                    prod = Fr.mul(prod, y[i])
            vals.append(prod)
        for bit in range(mr):
            rows.append([bits(v, mr)[bit] for v in vals])
    kern = solve_f2(rows, len(MONO_Y))
    return kern


def construct(lam, q=2, seed=3):
    rec = orbits.realise(lam, q=q, seed=seed)
    if rec is None:
        return None
    m = rec["m"]
    Fb = shapes.get_field(q ** m)
    pts = [tuple(p) for p in rec["points"]]
    basis = cubics_through(pts, Fb, m)
    if len(basis) != 4:
        return {"lam": lam, "error": "cubic space dimension %d" % len(basis)}
    kern = relation(basis, Fb, m)
    if len(kern) != 1:
        return {"lam": lam, "error": "relation dimension %d" % len(kern)}
    coeffs = {MONO_Y[i]: kern[0][i] for i in range(len(MONO_Y)) if kern[0][i]}
    return {"lam": lam, "q": q, "m": m, "points": rec["points"],
            "basis": basis, "cubic": [[list(e), c] for e, c in coeffs.items()]}


if __name__ == "__main__":
    for lam in [(2, 2, 2), (2, 1, 1, 1, 1)]:
        out = construct(lam, seed=3)
        print(lam, "->", "error: " + out["error"] if out and "error" in out else "cubic found")
        if out and "cubic" in out:
            print("   ", out["cubic"])
