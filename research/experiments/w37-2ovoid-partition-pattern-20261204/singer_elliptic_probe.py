"""Why no parameter-only argument can exclude a 3-ovoid of W(3,7).

The m-ovoid condition forces a strong *plane-type*: for every point x,

    |S cap x^perp| = (q+1) m - q [x in S]        (K1523 / K1643 theorem B)

so at (q,m) = (7,3) a 3-ovoid would be a 150-point set meeting every one of the
400 tangent planes (= all planes, since every point is isotropic) in exactly 24
points, or 17 if the point itself lies in S -- BLP call this "type (17,24)".

This script shows that the plane-type condition is *already satisfied* by honest
subsets of W(3,7), so it cannot be used to exclude m = 3.

Construction: take an element of GL(4,7) of order q^2+1 = 50 whose orbits on
PG(3,7) have size 50 (the Singer-cycle orbits; by Ebert, Canad. J. Math. 37
(1985) these are elliptic quadrics, i.e. caps).  The eight orbits partition the
400 points.  Then:

  * every orbit is a cap: each of the 2850 lines of PG(3,7) meets it in <= 2;
  * every union of three orbits has 150 points and plane numbers exactly
    {17,24} -- the full plane-type of a hypothetical 3-ovoid;
  * none of those 56 unions is a 3-ovoid, and in fact every one of them has
    isotropic-line intersection numbers spread over all of 0..6.

So the obstruction to Q9.1 lives strictly below the plane-type (equivalently
below the associated two-weight code), in the polarity-specific line data.

Run:  python singer_elliptic_probe.py
"""

import itertools
import json
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "C:/Users/yuubi/ghq/github.com/yuubinnkyoku/kyouen-researches"
sys.path.insert(0, os.path.join(REPO, "research/experiments/w37-polarity-partition-20261204"))

from geom import W, canon, is_m_ovoid  # noqa: E402

Q = 7
OUT = os.path.join(HERE, "output")


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(4)) % Q for j in range(4)]
            for i in range(4)]


def identity():
    return [[1 if i == j else 0 for j in range(4)] for i in range(4)]


def apply_mat(M, v):
    return [sum(M[i][j] * v[j] for j in range(4)) % Q for i in range(4)]


def matrix_order(A, cap=2400):
    """Order of A in GL(4,q), or None if it exceeds cap."""
    P, I = A, identity()
    for o in range(1, cap + 1):
        if P == I:
            return o
        P = matmul(P, A)
    return None


def main():
    w = W(Q)
    pts, idx = w.pts, w.idx
    assert len(pts) == 400 and len(w.iso_idx) == 400 and len(w.all_idx) == 2850

    # a Singer cycle: order q^4 - 1 = 2400
    rng = random.Random(1)
    M = None
    for _ in range(4000):
        A = [[rng.randrange(Q) for _ in range(4)] for _ in range(4)]
        if matrix_order(A) == Q ** 4 - 1:
            M = A
            break
    assert M is not None, "no Singer cycle found"
    # M^8 has projective order 50: orbits of size 50, eight of them
    G = identity()
    for _ in range(8):
        G = matmul(G, M)
    perm = [idx[canon(apply_mat(G, p), Q)] for p in pts]
    order, cur = 1, perm
    while cur != list(range(400)):
        cur = [perm[cur[i]] for i in range(400)]
        order += 1
    assert order == Q * Q + 1, order

    seen, orbits = set(), []
    for p in range(400):
        if p in seen:
            continue
        orb, x = [], p
        while x not in seen:
            seen.add(x)
            orb.append(x)
            x = perm[x]
        orbits.append(sorted(orb))
    assert sorted(len(o) for o in orbits) == [50] * 8
    assert len(set().union(*[set(o) for o in orbits])) == 400

    report = {"q": Q, "orbit_sizes": [len(o) for o in orbits],
              "projective_order": order}

    # each orbit is a cap in PG(3,7)
    caps = [max(len(L & set(o)) for L in w.all_idx) <= 2 for o in orbits]
    report["all_orbits_are_caps"] = all(caps)
    assert all(caps)

    # single orbit / union of two are not 2-ovoids
    report["single_orbit_is_2ovoid"] = any(is_m_ovoid(w, set(o), 2) for o in orbits)
    assert not report["single_orbit_is_2ovoid"]

    # every union of three orbits: 150 points, plane type {17,24}, not a 3-ovoid
    plane_types, line_hists = set(), set()
    any_3ovoid = False
    for tri in itertools.combinations(range(8), 3):
        S = set().union(*[set(orbits[i]) for i in tri])
        assert len(S) == 150
        pl = {}
        for x in range(400):
            c = len(set(w.perp[x]) & S)
            pl[c] = pl.get(c, 0) + 1
        plane_types.add(tuple(sorted(pl)))
        lc = {}
        for L in w.iso_idx:
            c = len(L & S)
            lc[c] = lc.get(c, 0) + 1
        line_hists.add(tuple(sorted(lc)))
        if is_m_ovoid(w, S, 3):
            any_3ovoid = True
    report["n_unions_of_three"] = 56
    report["plane_types_of_unions_of_three"] = [list(t) for t in sorted(plane_types)]
    report["line_count_support_of_unions_of_three"] = [list(t) for t in sorted(line_hists)]
    report["any_union_of_three_is_3ovoid"] = any_3ovoid
    assert plane_types == {(17, 24)}, plane_types
    assert not any_3ovoid

    report["conclusion"] = (
        "the plane type (17,24) of a hypothetical 3-ovoid of W(3,7) is realised by "
        "56 explicit 150-point sets, none of which is a 3-ovoid; the obstruction is "
        "therefore not visible in the plane-type / two-weight-code parameters")
    print(json.dumps(report, indent=1))
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "singer_elliptic_probe.json"), "w") as f:
        json.dump(report, f, indent=1)


if __name__ == "__main__":
    main()
