#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Independent re-verification of output/three_ovoid.json and output/w37_dual.json.

This script shares no code with fmx_q47.py and uses deliberately different
representations:

  * a projective point is represented by the frozenset of its 6 non-zero GF(7)
    multiples (instead of a "first non-zero coordinate = 1" normal form);
  * the polar form is recomputed from the quadratic form every time as
    B(x,y) = f(x+y) - f(x) - f(y)  (the closed formula is never used);
  * the lines of Q(4,7) are enumerated as *all* two-dimensional subspaces of GF(7)^5
    written in reduced row echelon form (140050 of them), and the totally isotropic
    ones are selected -- the "span two quadric points" method is not used at all;
  * GF(49) arithmetic is done with a generic polynomial multiplication reduced
    modulo X^2 - 3.

It checks, from the JSON files alone:
  1. the 150 listed points are distinct projective points with f = 0;
  2. the independently enumerated line set agrees with the 400 lines in the JSON;
  3. every one of the 400 lines contains exactly 3 of the 150 points;
  4. the 150 lines in w37_dual.json are 150 distinct totally isotropic lines of
     W(3,7) and every point of PG(3,7) lies on exactly 3 of them.

Usage:  python independent_verify.py [--dir ../output]
"""

import argparse
import itertools
import json
import os
import sys
from collections import Counter

Q = 7

# ---------------------------------------------------------------- GF(49) arithmetic
# element = (u, v) meaning u + v X in GF(7)[X]/(X^2 - 3)


def poly_mul_mod(a, b):
    """Multiply two polynomials given as coefficient lists, reduce mod X^2-3 over GF(7)."""
    prod = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            prod[i + j] = (prod[i + j] + ai * bj) % 7
    # reduce: X^2 = 3
    for k in range(len(prod) - 1, 1, -1):
        c = prod[k]
        if c:
            prod[k] = 0
            prod[k - 2] = (prod[k - 2] + 3 * c) % 7
    return (prod[0] % 7, prod[1] % 7)


def f49_mul(x, y):
    return poly_mul_mod([x[0], x[1]], [y[0], y[1]])


def f49_eval_norm(x):
    """(u + v t)(u - v t) with t^2 = 3."""
    return f49_mul(x, (x[0], (-x[1]) % 7))[0]


# ---------------------------------------------------------------- the quadric
def f_quad(v):
    x1, x2, u, vv, z = v
    y = (u, vv)
    n = f49_eval_norm(y)              # y^(q+1) = y*y^7 = y^8
    return (x1 * x2 + n - z * z) % 7


def B(p, q):
    """Recomputed from f every time; the closed formula is not used."""
    s = tuple((a + b) % 7 for a, b in zip(p, q))
    return (f_quad(s) - f_quad(p) - f_quad(q)) % 7


def point_of(v):
    """The projective point as the frozenset of the 6 non-zero GF(7) multiples."""
    return frozenset(tuple((l * c) % 7 for c in v) for l in range(1, 7))

# ---------------------------------------------------------------- the group A, rebuilt
# (an independent implementation: matrices as lists of rows, closure by BFS,
#  points compared through the frozenset representation, no normal form involved)

def f49_inv2(x):
    n = f49_eval_norm(x)
    ninv = pow(n, 5, 7)                     # n^5 = n^{-1} in GF(7)
    return ((x[0] * ninv) % 7, (-x[1] * ninv) % 7)


def f49_pow2(x, k):
    r = (1, 0)
    for _ in range(k):
        r = f49_mul(r, x)
    return r


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(5)) % 7 for j in range(5)] for i in range(5)]


def apply_mat(A, v):
    return tuple(sum(A[i][j] * v[j] for j in range(5)) % 7 for i in range(5))


def build_A():
    ident = [[1 if i == j else 0 for j in range(5)] for i in range(5)]
    gens = []
    for beta in (1, 2, 4):
        for w in [(u, v) for u in range(7) for v in range(7) if (u, v) != (0, 0)]:
            if f49_pow2(w, 8) != (1, 0):
                continue
            a, b = w
            w4 = f49_pow2(w, 4)
            assert w4[1] == 0
            M = [[0] * 5 for _ in range(5)]
            M[0][0] = beta
            M[1][1] = f49_inv2((beta, 0))[0]
            M[2][2] = a
            M[2][3] = (3 * b) % 7
            M[3][2] = b
            M[3][3] = a
            M[4][4] = w4[0]
            gens.append(M)
    S = [[1 if i == j else 0 for j in range(5)] for i in range(5)]
    S[2][2] = 6                       # y |-> -y^7 = -u + v t
    gens.append(S)
    T = [[1 if i == j else 0 for j in range(5)] for i in range(5)]
    T[0][0] = 0
    T[1][1] = 0
    T[0][1] = 1
    T[1][0] = 1
    T[4][4] = 6                       # z |-> -z
    gens.append(T)
    closure = {tuple(tuple(r) for r in ident)}
    frontier = [ident]
    while frontier:
        nxt = []
        for g in frontier:
            for h in gens:
                gh = matmul(g, h)
                key = tuple(tuple(r) for r in gh)
                if key not in closure:
                    closure.add(key)
                    nxt.append(gh)
        frontier = nxt
    return [[list(r) for r in g] for g in closure]


def build_M_independent():
    A = build_A()
    reps = [(1, 0, 1, 0, 1),                    # (1,0,1,1)
            (1, 1, 3, 1, 0),                    # (1,1,mu,0), mu = 3 + t
            (1, 1, 0, 0, 1),                    # (1,1,0,1)
            (6, 1, 3, 0, 1)]                    # (-1,1,ad,a), a = 1, d = 3
    Spts = set()
    for x1 in range(1, 7):
        for x2 in range(1, 7):
            if (1 + x1 * x2) % 7 not in (1, 2, 4):
                continue
            for u in range(7):
                for v in range(7):
                    if (u, v) == (0, 0):
                        continue
                    p = (x1, x2, u, v, 1)
                    if f_quad(p) == 0:
                        Spts.add(point_of(p))
    orbits = []
    for r in reps:
        orbits.append({point_of(apply_mat(g, r)) for g in A})
    union = set(Spts)
    for o in orbits:
        union |= o
    return Spts, orbits, union, len(A)



def two_spaces_rref(n=5):
    """All 2-dimensional subspaces of GF(7)^n, once each, in reduced row echelon form."""
    for i in range(n):
        for j in range(i + 1, n):
            free0 = [k for k in range(i + 1, n) if k != j]
            free1 = [k for k in range(j + 1, n)]
            for vals in itertools.product(range(7), repeat=len(free0) + len(free1)):
                r0 = [0] * n
                r0[i] = 1
                for k, val in zip(free0, vals[:len(free0)]):
                    r0[k] = val
                r1 = [0] * n
                r1[j] = 1
                for k, val in zip(free1, vals[len(free0):]):
                    r1[k] = val
                yield (tuple(r0), tuple(r1))


def gaussian_binomial(n, k, q):
    num = den = 1
    for i in range(k):
        num *= q ** (n - i) - 1
        den *= q ** (i + 1) - 1
    return num // den


def main():
    ap = argparse.ArgumentParser()
    here = os.path.dirname(os.path.abspath(__file__))
    ap.add_argument("--dir", default=os.path.join(os.path.dirname(here), "output"))
    args = ap.parse_args()

    ok = True
    problems = []

    def chk(name, cond, detail=""):
        nonlocal ok
        print(("[PASS] " if cond else "[FAIL] ") + name + (f"   -> {detail}" if detail != "" else ""))
        if not cond:
            ok = False
            problems.append(name)

    with open(os.path.join(args.dir, "three_ovoid.json"), encoding="utf-8") as fh:
        data = json.load(fh)

    # ---------------------------------------------------------------- 1. the point set
    # ------------------------------------------------- 0. is M the FMX set at all?
    S_ind, orbits_ind, M_ind, orderA = build_M_independent()
    chk("the group A rebuilt independently has order 96", orderA == 96, orderA)
    chk("|S| recomputed independently from the stated conditions (with f = 0) is 48",
        len(S_ind) == 48, len(S_ind))
    chk("the four independently rebuilt orbit lengths are 48, 24, 6, 24",
        [len(o) for o in orbits_ind] == [48, 24, 6, 24], [len(o) for o in orbits_ind])
    chk("the four orbits are pairwise disjoint and disjoint from S",
        len(set().union(*orbits_ind)) == 102 and len(S_ind & set().union(*orbits_ind)) == 0)
    chk("the independently rebuilt set M (S + 4 orbits) has 150 points",
        len(M_ind) == 150, len(M_ind))
    chk("the 150 points in the JSON are EXACTLY the independently rebuilt FMX set",
        {point_of(tuple(p)) for p in data["M"]} == M_ind,
        f"{len({point_of(tuple(p)) for p in data['M']} ^ M_ind)} symmetric difference")

    M = [tuple(p) for p in data["M"]]
    chk("the JSON lists 150 points", len(M) == 150, len(M))
    chk("all 150 are distinct projective points", len({point_of(p) for p in M}) == 150)
    chk("all 150 satisfy f = 0, recomputed independently from the definition of f",
        all(f_quad(p) == 0 for p in M))

    # ---------------------------------------------------------------- 2. the line set
    total = gaussian_binomial(5, 2, 7)
    chk("the number of 2-spaces of GF(7)^5 is the Gaussian binomial [5 choose 2]_7 = 140050",
        total == 140050, total)
    cnt, lines_indep = 0, set()
    for r0, r1 in two_spaces_rref(5):
        cnt += 1
        if f_quad(r0) or f_quad(r1) or B(r0, r1):
            continue
        pts = {point_of(r0), point_of(r1)}
        for lam in range(1, 7):
            pts.add(point_of(tuple((r0[k] + lam * r1[k]) % 7 for k in range(5))))
        lines_indep.add(frozenset(pts))
    chk("exactly 140050 2-spaces were enumerated", cnt == 140050, cnt)
    chk("exactly 400 of them are totally isotropic, i.e. |lines of Q(4,7)| = 400",
        len(lines_indep) == 400, len(lines_indep))
    chk("each such line consists of 8 points", all(len(L) == 8 for L in lines_indep))

    json_pts = [tuple(p) for p in data["incidence"]["point_list"]]
    chk("the JSON point_list has 400 entries", len(json_pts) == 400, len(json_pts))
    chk("the JSON point_list is exactly the set of points lying on the 400 independent lines",
        {point_of(p) for p in json_pts} == {p for L in lines_indep for p in L},
        len({point_of(p) for p in json_pts}))
    json_lines = {frozenset(point_of(json_pts[i]) for i in L)
                  for L in data["incidence"]["line_list"]}
    chk("the JSON line_list agrees with the independently enumerated 400 lines",
        json_lines == lines_indep, f"{len(json_lines)} vs {len(lines_indep)}")

    # ---------------------------------------------------------------- 3. the 3-ovoid
    Mpts = {point_of(p) for p in M}
    hist = Counter(len(L & Mpts) for L in lines_indep)
    print(f"       independent line-intersection histogram: {dict(sorted(hist.items()))}")
    chk("every one of the 400 lines meets the 150 points in exactly 3 points",
        dict(hist) == {3: 400}, dict(sorted(hist.items())))
    chk("the JSON histogram agrees", data["line_intersection_histogram"] == {"3": 400},
        data["line_intersection_histogram"])
    chk("150 * 8 = 400 * 3 incidences", 150 * 8 == 400 * 3)

    # ---------------------------------------------------------------- 4. the W(3,7) dual
    p2 = os.path.join(args.dir, "w37_dual.json")
    if os.path.exists(p2):
        with open(p2, encoding="utf-8") as fh:
            dual = json.load(fh)

        def symp4(x, y):
            return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % 7

        Wpts = {point_of4(v) for v in itertools.product(range(7), repeat=4) if any(v)}
        chk("|PG(3,7)| = 400", len(Wpts) == 400, len(Wpts))
        cover = [(tuple(u), tuple(v)) for u, v in dual["cover_lines"]]
        chk("the dual file lists 150 lines", len(cover) == 150, len(cover))
        chk("they are all totally isotropic for <x,y> = x1y2-x2y1+x3y4-x4y3",
            all(symp4(u, v) == 0 for u, v in cover))
        chk("they are pairwise distinct", len({(point_of4(u), point_of4(v)) for u, v in cover}) == 150)
        ptsets = []
        for u, v in cover:
            s = set()
            for lam in range(7):
                for mu in range(7):
                    if lam == 0 and mu == 0:
                        continue
                    s.add(point_of4(tuple((lam * u[i] + mu * v[i]) % 7 for i in range(4))))
            ptsets.append(frozenset(s))
        chk("every one of the 150 W-lines carries q+1 = 8 points",
            all(len(s) == 8 for s in ptsets))
        wcount = Counter(p for s in ptsets for p in s)
        whist = Counter(wcount.values())
        print(f"       independent W(3,7) point-cover histogram: {dict(sorted(whist.items()))}")
        chk("every point of W(3,7) lies on exactly 3 of the 150 lines (a 3-cover)",
            len(wcount) == 400 and dict(whist) == {3: 400}, dict(sorted(whist.items())))
        chk("the point sets recorded in the dual file agree with the recomputation",
            {frozenset(point_of4(p) for p in s) for s in dual["cover_lines_point_sets"]}
            == set(ptsets))
    else:
        print("[SKIP] w37_dual.json not found")

    print()
    if ok:
        print("INDEPENDENT VERIFICATION: ALL CHECKS PASSED")
        return 0
    print("INDEPENDENT VERIFICATION FAILED:", problems)
    return 1


def point_of4(v):
    return frozenset(tuple((l * c) % 7 for c in v) for l in range(1, 7))


if __name__ == "__main__":
    sys.exit(main())
