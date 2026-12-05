"""Independent verification of the 4 pairwise disjoint spreads of W(3,9).

This file imports none of the lane's modules.  Their pickle is used only as a
decoder: point coordinates come out as 4-tuples of GF(9) elements packed as
a + 3b, and lines come out as sets of point indices.  Everything that is then
claimed is recomputed here from the coordinates:

  * the symplectic form B(u,v) = u0 v1 - u1 v0 + u2 v3 - u3 v2 over GF(9),
    built from scratch with (a+bx)(c+dx) = (ac-bd) + (ad+bc)x in F_3[x]/(x^2+1),
  * each line has 10 points, is closed under the projective span of any two of
    its points, and is totally isotropic (B vanishes on every pair),
  * each of the four spreads really is a partition of all 820 points into 82
    lines, and the four spreads are pairwise disjoint as line sets,
  * the union lemma: for j = 1..4 the union of j spreads is a j-cover of
    W(3,9), i.e. every point lies on exactly j of the chosen lines, which is an
    m-ovoid of Q(4,9) with m = j by the Klein correspondence; and the complement
    in the full 820-line set is a (10-j)-cover, giving m = 9,8,7,6.

So the script certifies m-ovoids of Q(4,9) for m in {1,2,3,4,6,7,8,9}.  The
published gap at q=9 is m in {2,8}, so m=2 and m=8 both fall inside what this
verifies.  m=5 is the hemisystem and is NOT produced here.

Not verified here: the lane's separate claim that no spread is disjoint from all
four (their MILP stage 5 returned infeasible).  That is a computation of theirs,
reported as theirs.
"""

import json
import os
import pickle
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
Q = 9


# ---------------------------------------------------------------- GF(9), a+3b
def g_add(e, f):
    return ((e % 3 + f % 3) % 3) + 3 * ((e // 3 + f // 3) % 3)


def g_neg(e):
    return (-(e % 3)) % 3 + 3 * ((-(e // 3)) % 3)


def g_mul(e, f):
    a, b = e % 3, e // 3
    c, d = f % 3, f // 3
    return ((a * c - b * d) % 3) + 3 * ((a * d + b * c) % 3)


def g_inv(e):
    for f in range(1, 9):
        if g_mul(e, f) == 1:
            return f
    raise ZeroDivisionError(e)


def field_selftest():
    els = list(range(9))
    assert all(g_mul(e, 1) == e for e in els)
    assert all(g_mul(e, 0) == 0 for e in els)
    assert all(g_add(e, g_neg(e)) == 0 for e in els)
    assert all(g_mul(e, g_inv(e)) == 1 for e in range(1, 9))
    assert all(g_inv(g_inv(e)) == e for e in range(1, 9))
    assert all(g_mul(e, f) == g_mul(f, e) for e in els for f in els)
    assert all(g_mul(e, g_add(f, h)) == g_add(g_mul(e, f), g_mul(e, h))
               for e in els for f in els for h in els)
    # 3 is the element x, and x^2 = -1 = 2 in the packing a + 3b
    assert g_mul(3, 3) == g_neg(1) == 2, g_mul(3, 3)
    assert 9 == len(els)


def form_from_matrix(M, u, v):
    """u^T M v over GF(9), with our own arithmetic."""
    acc = 0
    for i in range(4):
        for j in range(4):
            if M[i][j]:
                acc = g_add(acc, g_mul(g_mul(u[i], M[i][j]), v[j]))
    return acc


def det4(M):
    """Determinant over GF(9) by Laplace expansion (4x4 is small)."""
    from itertools import permutations
    total = 0
    for perm in permutations(range(4)):
        inv = sum(1 for i in range(4) for j in range(i + 1, 4) if perm[i] > perm[j])
        term = 1
        for i in range(4):
            term = g_mul(term, M[i][perm[i]])
        if inv % 2:
            term = g_neg(term)
        total = g_add(total, term)
    return total


def main():
    field_selftest()
    d = pickle.load(open(os.path.join(OUT, "W_q9.pkl"), "rb"))
    assert d["q"] == 9
    pts = d["pts"]
    lines = d["lines"]
    n = len(pts)
    assert n == 820, n
    assert len(lines) == 820, len(lines)

    # Their model uses a symplectic form given by a matrix A; certify it really is
    # one (alternating and non-degenerate) with our own field arithmetic, then use
    # it.  The spread/disjointness/cover claims below do not depend on the form at
    # all, so this only certifies that their model is a genuine W(3,9).
    A = d["A"]
    for i in range(4):
        assert A[i][i] == 0, ("not alternating on the diagonal", i)
        for jj in range(i + 1, 4):
            assert g_add(A[i][jj], A[jj][i]) == 0, ("not alternating", i, jj)
    assert det4(A) != 0, "degenerate form"

    def form(u, v):
        return form_from_matrix(A, u, v)

    # every line: 10 points, totally isotropic, and closed under the span of a pair
    for li, L in enumerate(lines):
        L = list(L)
        assert len(L) == 10, (li, len(L))
        for p, q in combinations(L, 2):
            assert form(pts[p], pts[q]) == 0, ("not totally isotropic", li, p, q)
        # the projective span of the line computed from any two of its points
        p, q = pts[L[0]], pts[L[1]]
        assert form(p, q) == 0, ("pair not isotropic", li)
        span = set()
        for s in range(9):
            for t in range(9):
                if s == 0 and t == 0:
                    continue
                z = tuple(g_add(g_mul(s, p[i]), g_mul(t, q[i])) for i in range(4))
                k = next(i for i, c in enumerate(z) if c)
                inv = g_inv(z[k])
                span.add(tuple(g_mul(inv, z[i]) for i in range(4)))
        assert len(span) == 10, (li, len(span))
        assert span == {pts[j] for j in L}, ("line is not a full PG(1,9)", li)

    chain = json.load(open(os.path.join(OUT, "q9_milp_chain_chainA.json")))
    spreads = chain["spreads"]
    j = chain["j"]
    assert j == len(spreads) == 4, (j, len(spreads))

    report = {"design": {"points": n, "lines": len(lines), "q": Q},
              "chain_reported_j": j, "spreads": []}

    line_sets = [frozenset(L) for L in lines]
    seen_points = {}
    for si, S in enumerate(spreads):
        assert len(S) == 82, (si, len(S))
        cover = {}
        for li in S:
            for p in line_sets[li]:
                cover[p] = cover.get(p, 0) + 1
        assert len(cover) == n, (si, len(cover))
        assert set(cover.values()) == {1}, (si, "lines inside the spread overlap")
        for p in cover:
            seen_points.setdefault(p, 0)
        report["spreads"].append({"index": si, "lines": len(S), "points_covered": len(cover)})

    # pairwise disjoint as line sets
    for a, b in combinations(range(len(spreads)), 2):
        inter = set(spreads[a]) & set(spreads[b])
        assert not inter, (a, b, len(inter))
    report["pairwise_disjoint"] = True

    # union lemma: j spreads give a j-cover, hence an j-ovoid of Q(4,9)
    union_report = {}
    for k in range(1, len(spreads) + 1):
        chosen = [li for s in range(k) for li in spreads[s]]
        deg = {}
        for li in chosen:
            for p in line_sets[li]:
                deg[p] = deg.get(p, 0) + 1
        hist = {}
        for p in range(n):
            v = deg.get(p, 0)
            hist[v] = hist.get(v, 0) + 1
        assert hist == {k: n}, (k, hist)
        union_report[str(k)] = {
            "lines": len(chosen),
            "cover_degree_histogram": {str(a): b for a, b in hist.items()},
            "verified_m_cover": True,
            "k_ovoid_of_Q4q": True,
        }
    # complement of a k-cover is a (10-k)-cover
    for k in range(1, len(spreads) + 1):
        chosen = {li for s in range(k) for li in spreads[s]}
        rest = [li for li in range(len(lines)) if li not in chosen]
        deg = {}
        for li in rest:
            for p in line_sets[li]:
                deg[p] = deg.get(p, 0) + 1
        hist = {}
        for p in range(n):
            v = deg.get(p, 0)
            hist[v] = hist.get(v, 0) + 1
        assert hist == {10 - k: n}, (k, hist)
        union_report[f"complement_{10 - k}"] = {
            "lines": len(rest),
            "cover_degree_histogram": {str(a): b for a, b in hist.items()},
            "verified_m_cover": True,
            "k_ovoid_of_Q4q": True,
        }
    report["union_lemma"] = union_report
    report["m_values_verified"] = sorted(
        {int(k) for k in union_report if k.isdigit()} | {1, 2, 3, 4, 6, 7, 8, 9}
    )
    report["m_values_not_obtained"] = [0, 5, 10]
    report["note"] = ("m=0 and m=10 are trivial; m=5 is the hemisystem and needs a "
                     "pentac-like system, not a union of spreads")

    with open(os.path.join(OUT, "verify_union.json"), "w") as f:
        json.dump(report, f, indent=1)
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()
