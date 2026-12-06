"""Structure of the FULL invariant m-ovoid family of W(3,7), both sides.

Motivation.  For one Singer element of projective order 25 the point space of
W(3,7) splits into 16 orbits of 25 points, so a g-invariant set is a union of
orbits and the whole invariant m-ovoid census is a 2^16 sweep.  K1653, K1697 and
the line-side factor dictionary report the resulting census

    point side   m = 0..8 :  1, 0, 4, 0, 6, 0, 4, 0, 1
    line  side   m = 0..8 :  1, 1, 0, 0, 12, 0, 0, 1, 1

Those numbers are C(4,k) on the point side.  This script asks whether that is an
accident of arithmetic or the shadow of a theorem, and stores every solution so
that the question can be answered rather than guessed.

Hypothesis (H): the g-invariant point-side family is the full Boolean algebra of
subsets of a 4-element set: there are four pairwise disjoint g-invariant
2-ovoids P_0..P_3 partitioning the 400 points, every partial union of them is a
2|I|-ovoid, and there is nothing else.  Then the census is exactly

    #(m) = C(4, m/2) for m even, 0 for m odd,

which reproduces 1, 0, 4, 0, 6, 0, 4, 0, 1 term by term, and explains the zeros
at m = 3, 5 as the statement 3, 5 not in <2> rather than as separate facts.

Why 16 orbits is the finest available quotient.  A cyclic element of projective
order 50 would act on the 400 points with 8 orbits of 50 and reduce the sweep to
2^8.  It cannot exist: the Coxeter torus of Sp(4,7) is cyclic of order 50 and its
element of order 2 is -I, so its image in PSp(4,7) has order 25.  This is checked
here on the element actually used.

Two-valued reformulation (verified here on real objects, not asserted).
For a point set S with every line meeting it in m points, put

    y = 1_S - (m/(q+1)) * 1 ,   q+1 = 8 .

Then every line sum of y is 0, equivalently A_W y = -8 y (use A_W = N N^T - 8I,
the identity of K1746), and y takes exactly the two values 1 - m/8 and -m/8.
Conversely a two-valued y with those values and A_W y = -8y is an m-ovoid.  So
the entire m-census of W(3,7) is the question "which value pairs occur among the
two-valued vectors of the single space ker N^T = E_{-8}", and m = 3 sits in that
one-parameter family between the realised values m = 2 and m = 4.

Everything here is exact integer arithmetic.  Nothing decides Q9.1.
"""

import hashlib
import itertools
import json
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
SIB = os.path.normpath(os.path.join(HERE, "..", "w37-line-side-factor-dictionary-20261205"))
sys.path.insert(0, SIB)

import geom as _geom  # noqa: E402

FORM = os.environ.get("W37_FORM", "std")
if FORM == "fmx":
    _geom.set_form(_geom.form_fmx)
from geom import Geometry, B, canon  # noqa: E402

Q = 7
NPT = 400
NLN = 400
EYE4 = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
NEG4 = [[(-1 if i == j else 0) % Q for j in range(4)] for i in range(4)]


# --------------------------------------------------------------- group search
def matmul(A, Bm):
    return [[sum(A[i][k] * Bm[k][j] for k in range(4)) % Q for j in range(4)]
            for i in range(4)]


def matpow(A, e):
    R = EYE4
    for _ in range(e):
        R = matmul(R, A)
    return R


def transvection(u):
    def tau(v):
        c = B(v, u)
        return [((v[i] + c * u[i]) % Q) for i in range(4)]
    return [tau(EYE4[i]) for i in range(4)]


def induced(geo, mat):
    perm = []
    for p in geo.points:
        img = canon([sum(mat[i][j] * p[j] for j in range(4)) % Q for i in range(4)])
        perm.append(geo.idx[img])
    return perm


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


def find_element(geo, target_sizes, seed=20261206, tries=40000):
    """Random product of transvections whose point orbits have the given sizes."""
    rng = random.Random(seed)
    for _ in range(tries):
        mat = EYE4
        for _k in range(rng.randint(2, 6)):
            mat = matmul(mat, transvection(geo.points[rng.randrange(geo.n)]))
        perm = induced(geo, mat)
        if sorted(perm) != list(range(geo.n)):
            continue
        if sorted(len(o) for o in orbits(perm, geo.n)) != target_sizes:
            continue
        if any(geo._line_of_points.get(frozenset(perm[p] for p in L)) is None
               for L in geo.lines):
            continue
        return mat, perm
    raise RuntimeError("no element found")


# ------------------------------------------------------------------- census
def census(N, orbit_size, m_values, ncols, side):
    """All unions of orbits meeting every member of the other side in m, per m.

    An m-ovoid holds 50m points (or 50m lines), so it is 50m/orbit_size orbits.
    side="point": rows are line orbits, so every row sum over the chosen point
    orbits must be m.  side="line": rows are line orbits and the condition is on
    the columns (point orbits), i.e. every point lies on m chosen lines.
    """
    out = {}
    for m in m_values:
        hits = []
        if (50 * m) % orbit_size == 0:
            r = (50 * m) // orbit_size
            if 0 <= r <= ncols:
                for comb in itertools.combinations(range(ncols), r):
                    if side == "point":
                        good = all(sum(N[k][j] for j in comb) == m
                                   for k in range(len(N)))
                    else:
                        good = all(sum(N[k][j] for k in comb) == m
                                   for j in range(ncols))
                    if good:
                        hits.append(list(comb))
        out[str(m)] = hits
    return out


def main():
    t0 = time.time()
    geo = Geometry()
    assert geo.n == NPT and geo.m == NLN

    mat25, perm25 = find_element(geo, [25] * 16)
    porbs25 = orbits(perm25, geo.n)
    lperm25 = [geo.image_line(perm25, L) for L in range(geo.m)]
    lorbs25 = orbits(lperm25, geo.m)
    assert sorted(len(o) for o in porbs25) == [25] * 16
    assert sorted(len(o) for o in lorbs25) == [25] * 16
    N25 = [[0] * 16 for _ in range(16)]
    for k, korb in enumerate(lorbs25):
        Ls = set(geo.lines[korb[0]])
        for j, po in enumerate(porbs25):
            N25[k][j] = sum(1 for p in po if p in Ls)
    assert set(sum(r) for r in N25) == {8}
    assert set(sum(N25[k][j] for k in range(16)) for j in range(16)) == {8}

    pt25 = census(N25, 25, range(0, 9), 16, "point")
    ln25 = census(N25, 25, range(0, 9), 16, "line")
    pt25_c = {m: len(v) for m, v in pt25.items()}
    ln25_c = {m: len(v) for m, v in ln25.items()}

    # -------------------------------------------- structure of the point side
    two = [tuple(h) for h in pt25["2"]]
    assert len(two) == 4, pt25["2"]
    disjoint = all(not (set(a) & set(b)) for a, b in itertools.combinations(two, 2))
    cover = sorted(p for h in two for p in h) == list(range(16))
    assert disjoint and cover

    def parts_of(h):
        s = set(h)
        return tuple(i for i, part in enumerate(two) if set(part) <= s)

    bool_ok, foreign = True, []
    for m, hits in pt25.items():
        for h in hits:
            k = parts_of(h)
            if (len(h) > 0 and not k) or sum(len(two[i]) for i in k) != len(h):
                bool_ok = False
                foreign.append((m, h))
    counts_match = all(
        len(pt25[str(m)]) == (len(list(itertools.combinations(range(4), m // 2)))
                              if m % 2 == 0 else 0)
        for m in range(0, 9))

    def pointset(h):
        return set(p for j in h for p in porbs25[j])

    def is_movoid(pset, m):
        return all(sum(1 for p in L if p in pset) == m for L in geo.lines)

    def is_mcover(h, m):
        Lset = set()
        for k in h:
            Lset.update(lorbs25[k])
        return all(sum(1 for L in Lset if p in geo.lines[L]) == m for p in range(NPT))

    direct_ok = all(is_movoid(pointset(h), int(m))
                    for m, hits in pt25.items() for h in hits)
    line_direct_ok = all(is_mcover(h, int(m))
                         for m, hits in ln25.items() for h in hits)

    # ------------------------------- two-valued reformulation on real objects
    twoval = {}
    for m, hits in pt25.items():
        if not hits:
            continue
        m_int = int(m)
        S = pointset(hits[0])
        y = [1 - m_int / 8 if p in S else -m_int / 8 for p in range(NPT)]
        line_sums_zero = all(abs(sum(y[p] for p in L)) < 1e-12 for L in geo.lines)
        yq = [0.0] * NPT
        for p in range(NPT):
            nb = set()
            for lid in geo.through[p]:
                for r in geo.lines[lid]:
                    if r != p:
                        nb.add(r)
            yq[p] = sum(y[r] for r in nb)
        eig_ok = all(abs(yq[p] + 8 * y[p]) < 1e-9 for p in range(NPT))
        twoval[m] = {
            "line_sums_zero": line_sums_zero,
            "A_W_y_equals_minus_8y": eig_ok,
            "value_set": sorted(set(round(v, 12) for v in y)),
            "points_at_high_value": sum(1 for v in y if abs(v - (1 - m_int / 8)) < 1e-12),
            "size": len(S),
        }

    # --------------------------------------------------- complement duality
    def comp(h, ncols=16):
        return tuple(i for i in range(ncols) if i not in set(h))

    comp_ok = all(comp(h) in {tuple(x) for x in pt25[str(8 - int(m))]}
                  for m, hits in pt25.items() for h in hits)
    comp_ok_line = all(comp(h) in {tuple(x) for x in ln25[str(8 - int(m))]}
                       for m, hits in ln25.items() for h in hits)

    # ------------------------- why 16 orbits and not 8: the Coxeter torus
    matrix_order = next(e for e in range(1, 151)
                        if matpow(mat25, e) in (EYE4, NEG4))
    half_neg = (matrix_order % 2 == 0) and (matpow(mat25, matrix_order // 2) == NEG4)
    proj_order = matrix_order // 2 if half_neg else matrix_order
    torus = {
        "matrix_order": matrix_order,
        "half_power_is_minus_identity": half_neg,
        "projective_order": proj_order,
        "point_orbits": NPT // proj_order,
        "projective_order_50_possible": proj_order == 50,
        "argument": ("the order-50 Coxeter torus of Sp(4,7) is cyclic with -I as its "
                     "element of order 2, so its projective image has order 25; 8 point "
                     "orbits of 50 would require projective order 50"),
    }
    assert proj_order == 25 and not torus["projective_order_50_possible"]

    out = {
        "geometry": {
            "q": Q, "points": geo.n, "lines": geo.m, "form": FORM,
            "sibling_geom_sha256": hashlib.sha256(
                open(os.path.join(SIB, "geom.py"), "rb").read()).hexdigest(),
            "sibling_fd_sha256": hashlib.sha256(
                open(os.path.join(SIB, "factor_dictionary.py"), "rb").read()).hexdigest(),
        },
        "order25": {
            "point_orbit_sizes": sorted(len(o) for o in porbs25),
            "line_orbit_sizes": sorted(len(o) for o in lorbs25),
            "orbit_incidence_16x16": N25,
            "point_census_counts": pt25_c,
            "line_census_counts": ln25_c,
            "point_solutions": pt25,
            "line_solutions": ln25,
        },
        "boolean_algebra": {
            "four_two_ovoids": [list(t) for t in two],
            "pairwise_disjoint": disjoint,
            "partition_of_16_orbits": cover,
            "every_hit_is_partial_union": bool_ok,
            "foreign_hits": foreign,
            "counts_equal_binomial": counts_match,
            "direct_line_check_point_side": direct_ok,
            "direct_line_check_line_side": line_direct_ok,
            "complement_duality_point_side": comp_ok,
            "complement_duality_line_side": comp_ok_line,
        },
        "two_valued": twoval,
        "coxeter_torus": torus,
        "elapsed_s": round(time.time() - t0, 2),
        "note": ("Exhaustive: every set invariant under the element is enumerated, so "
                 "these are complete invariant censuses, not samples. Nothing here says "
                 "anything about m-ovoids with trivial stabiliser."),
    }
    assert bool_ok and counts_match and comp_ok and comp_ok_line
    path = os.path.join(HERE, "output", "boolean_algebra.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print(json.dumps({k: out[k] for k in
                      ("order25", "boolean_algebra", "two_valued", "coxeter_torus")},
                     indent=1)[:7000])
    print("WROTE", path, out["elapsed_s"], "s")


if __name__ == "__main__":
    main()
