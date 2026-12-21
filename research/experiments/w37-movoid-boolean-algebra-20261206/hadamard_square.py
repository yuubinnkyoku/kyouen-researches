"""Is the two-valued condition on the ghost space vacuous?

For a point set S meeting every line of W(3,7) in m points put

    y_S = 1_S - (m/8) * 1 ,        q+1 = 8 .

Then every line sum of y_S is 0, so y_S lies in ker N^T = E_{-8}, and y_S is
two-valued with values (1 - m/8, -m/8).  Conversely a two-valued y in E_{-8} with
those values is an m-ovoid.  So the whole m-census is one question about the
two-valued locus of a single 175-dimensional space.

A necessary condition comes for free.  If y is two-valued with values (a,b) then

    y*y = (a+b) y - ab 1                       (entrywise, no linear algebra)

so the Hadamard square of y lies in span(1, y), and since 1 is orthogonal to
E_{-8} and E_6 is orthogonal to both,

    Pi_6(y*y) = 0 .

That is a system of 224 quadratic conditions on the 175-dimensional E_{-8}.  It
constrains nothing if EVERY element of E_{-8} satisfies it, i.e. if E_{-8} were
closed under Hadamard squares.  This script decides that question and exhibits
both behaviours:

  * inside the 3-dimensional span of the four 2-ovoid vectors 4*1_{P_i} - 1 the
    Hadamard square is (up to scale) the all-ones vector, so Pi_6 vanishes;
  * for a generic element -- a translate of one of those vectors by a transvection
    -- the square has unequal line sums, and unequal line sums of w force
    Pi_6(w) != 0 because 1_{L1} - 1_{L2} lies in E_6 for any two lines: it is a
    combination of lines and has coordinate sum 8 - 8 = 0, and E_6 is exactly
    span(lines) cap 1^perp (both of dimension 224, using rank N = 225).

So the quadratic formulation of Q9.1 is not a tautology: the two-valued locus is
a proper subset of E_{-8} cut out by 224 independent-looking quadratic equations.
Nothing here decides Q9.1.
"""

import itertools
import json
import os
import sys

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


def matmul(A, Bm):
    return [[sum(A[i][k] * Bm[k][j] for k in range(4)) % Q for j in range(4)]
            for i in range(4)]


def EYE():
    return [[1 if i == j else 0 for j in range(4)] for i in range(4)]


def transvection(u):
    def tau(v):
        c = B(v, u)
        return [((v[i] + c * u[i]) % Q) for i in range(4)]
    return [tau(EYE()[i]) for i in range(4)]


def apply_perm(geo, mat):
    out = []
    for p in geo.points:
        out.append(geo.idx[canon([sum(mat[i][j] * p[j] for j in range(4)) % Q
                                  for i in range(4)])])
    return out


def line_sums(geo, w):
    return [sum(w[p] for p in L) for L in geo.lines]


def hadamard(u, v):
    return [u[i] * v[i] for i in range(NPT)]


def collinearity_image(geo, y):
    out = [0] * NPT
    for p in range(NPT):
        nb = set()
        for lid in geo.through[p]:
            for r in geo.lines[lid]:
                if r != p:
                    nb.add(r)
        out[p] = sum(y[r] for r in nb)
    return out


def main():
    geo = Geometry()
    two = [[0, 3, 10, 12], [1, 5, 14, 15], [2, 7, 8, 9], [4, 6, 11, 13]]
    # the four invariant 2-ovoids of the sibling run, as point sets
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "ba", os.path.join(HERE, "boolean_algebra.py"))
    ba = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ba)
    mat25, perm25 = ba.find_element(geo, [25] * 16)
    porbs = ba.orbits(perm25, geo.n)

    def pointset(h):
        return set(p for j in h for p in porbs[j])

    parts = [pointset(h) for h in two]
    for P in parts:
        assert len(P) == 100

    def vec(P, val_in=3, val_out=-1):
        return [val_in if p in P else val_out for p in range(NPT)]

    a = [vec(P) for P in parts]

    report = {"parts_are_2_ovoids": all(
        all(sum(1 for p in L if p in P) == 2 for L in geo.lines) for P in parts),
        "parts_are_disjoint_and_cover": sorted(
            p for P in parts for p in P) == list(range(NPT))}

    # a_i in E_{-8}: line sums zero, and A_W a_i = -8 a_i from the relation itself
    a0 = a[0]
    report["a0_line_sums_zero"] = all(s == 0 for s in line_sums(geo, a0))
    img = collinearity_image(geo, a0)
    report["a0_A_W_equals_minus_8a0"] = all(img[p] == -8 * a0[p] for p in range(NPT))

    # inside span(a_0..a_3) the Hadamard square is constant
    base = {}
    for (i, j) in itertools.combinations(range(4), 2):
        y = [a[i][p] + a[j][p] for p in range(NPT)]
        sq = hadamard(y, y)
        ls = line_sums(geo, sq)
        base[f"{i}{j}"] = {"line_sums_distinct": sorted(set(ls)),
                           "values_of_y": sorted(set(y))}
    report["part_span_squares_have_constant_line_sums"] = all(
        len(v["line_sums_distinct"]) == 1 for v in base.values())
    report["part_span_detail"] = base

    # generic translate: a_0 + tau(a_1) for a transvection tau
    tau = transvection(geo.points[geo.idx[canon([1, 0, 0, 0])]])
    tperm = apply_perm(geo, tau)
    P1t = set(tperm[p] for p in parts[1])
    assert len(P1t) == 100
    t_is_2ovoid = all(sum(1 for p in L if p in P1t) == 2 for L in geo.lines)
    y = [a[0][p] + (3 if p in P1t else -1) for p in range(NPT)]
    sq = hadamard(y, y)
    ls = line_sums(geo, sq)
    report["translate_is_2_ovoid"] = t_is_2ovoid
    report["translate_line_sums_zero"] = all(s == 0 for s in line_sums(geo, y))
    report["translate_square_line_sums"] = {
        "distinct": sorted(set(ls)), "min": min(ls), "max": max(ls),
        "spread": max(ls) - min(ls)}
    report["E_minus8_closed_under_hadamard_square"] = len(set(ls)) == 1
    report["two_valued_condition_is_nontrivial"] = len(set(ls)) > 1

    # witness pair of lines realising the projection witness
    if len(set(ls)) > 1:
        i1 = next(i for i, s in enumerate(ls) if s == max(ls))
        i2 = next(i for i, s in enumerate(ls) if s == min(ls))
        v = [0] * NPT
        for p in geo.lines[i1]:
            v[p] += 1
        for p in geo.lines[i2]:
            v[p] -= 1
        report["witness_lines"] = {"L_max": i1, "L_min": i2,
                                   "coordinate_sum_of_v": sum(v),
                                   "inner_product_with_square": sum(v[p] * sq[p] for p in range(NPT))}
        # v is in span(lines) and orthogonal to 1, so v in E_6, and
        # <v, w> != 0 forces Pi_6(w) != 0.
        report["forced_Pi6_nonzero"] = sum(v[p] * sq[p] for p in range(NPT)) != 0

    report["note"] = ("Both sides exact integer arithmetic. The point is that "
                      "Pi_6(y*y) = 0 is a real quadratic constraint on the ghost "
                      "space, not an identity, so the two-valued reformulation of "
                      "the m-ovoid problem has content.")
    path = os.path.join(HERE, "output", "hadamard_square.json")
    with open(path, "wb") as f:
        f.write((json.dumps(report, indent=1) + chr(10)).encode("utf-8"))
    print(json.dumps(report, indent=1)[:4000])
    print("WROTE", path)


if __name__ == "__main__":
    main()
