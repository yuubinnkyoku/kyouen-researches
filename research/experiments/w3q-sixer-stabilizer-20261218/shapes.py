"""Six points in general position in PG(2,q): the sharp threshold.

A Galois-stable sixer blows down to six points of P^2 stable under F_q, and the blow-up is a
SMOOTH cubic surface exactly when no three of the six are collinear and no six lie on a conic
(Manin-Demazure).  Those two conditions turn out to be very restrictive for small q:

* for odd q the maximal arc in PG(2,q) has q+1 points and every (q+1)-arc is a conic, so a
  6-arc exists only for q >= 7, and for q = 5 every 6-arc IS a conic, so general position is
  impossible;
* for even q the maximal arc has q+2 points, so q = 4 does admit 6 points in general position
  (a hyperoval; there is no conic through 6 points because a conic has q+1 = 5 points).

This module verifies both facts by exhaustive enumeration (q = 2,3,4,5) and by random search
(q = 7,8,9,11,13), which is what pins the identity class C_1 to q not in {2,3,5}.
"""
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R130 = os.path.join(os.path.dirname(HERE), "w3q-arithmetic-defect-20261217")
for path in (R130, HERE):
    if path in sys.path:
        sys.path.remove(path)
    sys.path.insert(0, path)

import fields  # noqa: E402

FIELD_CACHE = {}


def get_field(q):
    if q not in FIELD_CACHE:
        FIELD_CACHE[q] = fields.gf(q)
    return FIELD_CACHE[q]


def finv(F, a):
    if a == 0:
        raise ZeroDivisionError
    return F.pow(a, F.q - 2)


def normalise(F, P):
    for c in P:
        if c:
            ci = finv(F, c)
            return tuple(F.mul(x, ci) for x in P)
    raise ValueError("zero vector")


_PG2_CACHE = {}


def pg2_points(F):
    """All points of PG(2,q) in normalised form (cached by q)."""
    if F.q in _PG2_CACHE:
        return _PG2_CACHE[F.q]
    pts = []
    for x in range(F.q):
        for y in range(F.q):
            for z in range(F.q):
                if x or y or z:
                    pts.append(normalise(F, (x, y, z)))
    out = sorted(set(pts))
    _PG2_CACHE[F.q] = out
    return out


def det3(F, A, B, C):
    a = F.sub(F.mul(B[1], C[2]), F.mul(B[2], C[1]))
    b = F.sub(F.mul(B[0], C[2]), F.mul(B[2], C[0]))
    c = F.sub(F.mul(B[0], C[1]), F.mul(B[1], C[0]))
    return F.add(F.sub(F.mul(A[0], a), F.mul(A[1], b)), F.mul(A[2], c))


def collinear(F, A, B, C):
    return det3(F, A, B, C) == 0


def conic_det(F, pts):
    if len(pts) != 6:
        raise ValueError("need six points")
    m = [[F.mul(x, x), F.mul(x, y), F.mul(x, z), F.mul(y, y), F.mul(y, z), F.mul(z, z)]
         for (x, y, z) in pts]
    det = F.one
    for c in range(6):
        piv = None
        for r in range(c, 6):
            if m[r][c] != 0:
                piv = r
                break
        if piv is None:
            return 0
        if piv != c:
            m[c], m[piv] = m[piv], m[c]
            det = F.neg(det)
        det = F.mul(det, m[c][c])
        ci = finv(F, m[c][c])
        for r in range(c + 1, 6):
            if m[r][c] != 0:
                f = F.mul(m[r][c], ci)
                for k in range(c, 6):
                    m[r][k] = F.sub(m[r][k], F.mul(f, m[c][k]))
    return det


def general_position(F, pts):
    n = len(pts)
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if collinear(F, pts[i], pts[j], pts[k]):
                    return False
    return conic_det(F, pts) != 0 if n == 6 else True


def arcs(F, size, limit=None):
    """All `size`-subsets of PG(2,q) with no three collinear (backtracking)."""
    pts = pg2_points(F)
    out = []

    def extend(chosen, start):
        if limit is not None and len(out) >= limit:
            return
        if len(chosen) == size:
            out.append(tuple(chosen))
            return
        for idx in range(start, len(pts)):
            p = pts[idx]
            if all(not collinear(F, a, b, p) for a in chosen for b in chosen if a is not b):
                chosen.append(p)
                extend(chosen, idx + 1)
                chosen.pop()

    extend([], 0)
    return out


def classify(q):
    """How many 6-arcs does PG(2,q) have, and how many are in general position?"""
    F = get_field(q)
    six = arcs(F, 6)
    gp = [s for s in six if conic_det(F, s) != 0]
    return {"q": q, "points": len(pg2_points(F)), "six_arcs": len(six),
            "general_position": len(gp)}


def random_general_position(q, seed=0, tries=4000):
    F = get_field(q)
    rng = random.Random(seed)
    pts = pg2_points(F)
    for _ in range(tries):
        sample = rng.sample(pts, 6)
        if general_position(F, sample):
            return [list(p) for p in sample]
    return None


def main():
    out = []
    for q in (2, 3, 4, 5):
        rec = classify(q)
        rec["method"] = "exhaustive"
        print(rec)
        out.append(rec)
    for q in (7, 8, 9, 11, 13):
        witness = random_general_position(q, seed=q)
        rec = {"q": q, "method": "random search", "found": witness is not None}
        print(rec)
        out.append(rec)
    return out


if __name__ == "__main__":
    main()
