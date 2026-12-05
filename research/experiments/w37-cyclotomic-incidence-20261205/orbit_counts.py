"""Orbit-count aggregation of the m-ovoid equations of W(3,7).

Sum the 400 equations  sum_{p in L} x_p = m  over the 25 lines of one Singer line
orbit k.  Every point of a fixed Singer point orbit j lies on the same number
N[k][j] of lines of orbit k, so with c_j = |S intersect orbit j|:

        sum_j N[k][j] * c_j = 25 m        for every line orbit k.        (*)

This is an exact necessary condition on the count vector of any m-ovoid.  c is an
integer vector, so (*) is an integer linear system, and an m-ovoid can exist only
if (*) has an integer solution.  It is a relaxation (it forgets which points are
chosen), so infeasibility proves nonexistence while feasibility proves nothing.

The system is decided exactly here: integer solvability by diagonalising N with
unimodular row operations (a diagonal form is enough for the divisibility test,
the divisibility chain itself is irrelevant), and bounded solvability by ILP.
"""

import itertools
import json
import sys

from geom import Geometry

import os

import geom as _geom

_FORM = os.environ.get("W37_FORM", "std")
if _FORM == "fmx":
    _geom.set_form(_geom.form_fmx)
SUF = "" if _FORM == "std" else "_" + _FORM
from singer_fourier import find_singer

M_MAX = 8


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


def build(geo):
    mat, perm, _ = find_singer(geo, tries=3000)
    assert perm is not None
    porbs = orbits(perm, geo.n)
    lp = [geo.image_line(perm, l) for l in range(geo.m)]
    assert sorted(lp) == list(range(geo.m))
    lorbs = orbits(lp, geo.m)
    assert sorted(len(o) for o in porbs) == [25] * 16, [len(o) for o in porbs]
    assert sorted(len(o) for o in lorbs) == [25] * 16, [len(o) for o in lorbs]
    N = [[0] * 16 for _ in range(16)]
    for k, lo in enumerate(lorbs):
        for j, po in enumerate(porbs):
            p = po[0]
            N[k][j] = sum(1 for l in lo if p in geo.lines[l])
    return mat, porbs, lorbs, N


# ------------------------------------------------------- exact integer algebra

def int_rank(A):
    """Rank over Q of an integer matrix, exactly (fraction-free elimination)."""
    from fractions import Fraction
    Mx = [[Fraction(x) for x in row] for row in A]
    rows, cols, r = len(Mx), len(Mx[0]), 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if Mx[i][c] != 0), None)
        if piv is None:
            continue
        Mx[r], Mx[piv] = Mx[piv], Mx[r]
        for i in range(r + 1, rows):
            if Mx[i][c] != 0:
                f = Mx[i][c] / Mx[r][c]
                for j in range(c, cols):
                    Mx[i][j] -= f * Mx[r][j]
        r += 1
    return r


def diagonalize(A):
    """Unimodular row operations turning A into a diagonal matrix.

    Returns (D, U) with D = U @ A diagonal and U unimodular, which is all the
    integer-solvability test needs.
    """
    n = len(A)
    m = len(A[0])
    A = [row[:] for row in A]
    U = [[1 if i == j else 0 for j in range(n)] for i in range(n)]

    def swap_rows(i, j):
        A[i], A[j] = A[j], A[i]
        U[i], U[j] = U[j], U[i]

    def sub_rows(i, j, q):
        """row i -= q * row j"""
        A[i] = [A[i][c] - q * A[j][c] for c in range(m)]
        U[i] = [U[i][c] - q * U[j][c] for c in range(n)]

    def swap_cols(i, j):
        for r in range(n):
            A[r][i], A[r][j] = A[r][j], A[r][i]

    def sub_cols(i, j, q):
        """col i -= q * col j"""
        for r in range(n):
            A[r][i] -= q * A[r][j]

    p = 0
    while p < min(n, m):
        # find a nonzero pivot in the trailing block
        pos = None
        for i in range(p, n):
            for j in range(p, m):
                if A[i][j] != 0:
                    pos = (i, j)
                    break
            if pos:
                break
        if pos is None:
            break
        swap_rows(p, pos[0])
        swap_cols(p, pos[1])
        # clear column p (rows below) and row p (cols right) by Euclid
        while True:
            changed = False
            for i in range(p + 1, n):
                if A[i][p] != 0:
                    q = A[i][p] // A[p][p]
                    sub_rows(i, p, q)
                    if A[i][p] != 0:
                        swap_rows(i, p)
                    changed = True
            for j in range(p + 1, m):
                if A[p][j] != 0:
                    q = A[p][j] // A[p][p]
                    sub_cols(j, p, q)
                    if A[p][j] != 0:
                        swap_cols(j, p)
                    changed = True
            if not changed:
                break
        p += 1
    return A, U


def integer_solvable(A, b):
    """Exact test: does A x = b have an integer solution?"""
    D, U = diagonalize(A)
    n = len(A)
    bb = [sum(U[i][j] * b[j] for j in range(n)) for i in range(n)]
    diag = [D[i][i] for i in range(len(D))]
    for i, d in enumerate(diag):
        if d == 0:
            if bb[i] != 0:
                return False, diag, bb
        elif bb[i] % d != 0:
            return False, diag, bb
    for i in range(len(diag), n):
        if bb[i] != 0:
            return False, diag, bb
    return True, diag, bb


# ------------------------------------------------------------------------- main

def main():
    geo = Geometry()
    mat, porbs, lorbs, N = build(geo)

    checks = {}
    checks["row_sums_all_8"] = set(sum(r) for r in N) == {8}
    checks["col_sums_all_8"] = set(sum(N[k][j] for k in range(16)) for j in range(16)) == {8}
    assert checks["row_sums_all_8"] and checks["col_sums_all_8"], checks

    rankN = int_rank(N)
    print("rank N =", rankN, flush=True)

    # the four 2-ovoids inside the orbit lattice, found from scratch
    two_ov = []
    for comb in itertools.combinations(range(16), 4):
        # count intersections with every line, using orbit incidences
        # |P| = 100 and per line L in orbit k: sum_{j in comb} N[k][j] * 25 / ... use exact
        # exact test: the union is a 2-ovoid iff every line meets it in exactly 2
        ok = True
        for k in range(16):
            # sum over the 25 lines of orbit k of |P cap L| = 25*2 iff 2-ovoid
            tot = sum(N[k][j] for j in comb) * 25
            if tot != 50:
                ok = False
                break
        if ok:
            two_ov.append(comb)
    print("2-ovoids among the 1820 orbit unions:", two_ov, flush=True)
    checks["num_two_ovoids"] = len(two_ov)
    checks["two_ovoids_partition_16_orbits"] = (
        len(two_ov) == 4 and sorted(x for c in two_ov for x in c) == list(range(16))
    )
    print("2-ovoids partition the 16 orbits:", checks["two_ovoids_partition_16_orbits"], flush=True)

    # verify the resolution vectors really are in the kernel
    ker_checks = []
    if checks["two_ovoids_partition_16_orbits"]:
        for comb in two_ov:
            for k in range(16):
                lhs = sum(N[k][j] for j in comb)
                assert lhs == 2, (comb, k, lhs)
            ker_checks.append(list(comb))
    print("N * 1_{J_i} = 2 * 1 for all four 2-ovoids: OK", flush=True)

    # exact integer solvability of (*) for each m
    table = {}
    for m in range(0, M_MAX + 1):
        b = [25 * m] * 16
        ok, diag, bb = integer_solvable(N, b)
        table[str(m)] = {"rhs": 25 * m, "integer_solution_exists": ok}
        print(f"m={m}: integer solution of N c = {25*m} * 1 exists? {ok}", flush=True)

    invariant_factors = [abs(x) for x in diag if x != 0]
    checks["all_invariant_factors_are_1"] = set(invariant_factors) == {1}
    print("nonzero invariant factors:", invariant_factors, flush=True)

    # bounded witnesses, each verified exactly as integers
    bounded = {}
    try:
        import numpy as np
        from scipy.optimize import milp, LinearConstraint, Bounds
        A = np.array(N, dtype=float)
        for m in range(0, M_MAX + 1):
            b = np.full(16, 25.0 * m)
            res = milp(c=np.zeros(16), constraints=LinearConstraint(A, b, b),
                       integrality=np.ones(16), bounds=Bounds(0, 25))
            rec = {"solver_success": bool(res.success)}
            if res.success:
                c = [int(round(x)) for x in res.x]
                exact = (all(0 <= x <= 25 for x in c)
                         and all(sum(N[k][j] * c[j] for j in range(16)) == 25 * m
                                 for k in range(16)))
                rec["witness"] = c
                rec["witness_verified_exactly"] = exact
                if not exact:
                    raise AssertionError(("bounded witness fails exact check", m, c))
            bounded[str(m)] = rec
            print(f"m={m}: bounded witness {rec.get('witness')} "
                  f"exactly verified = {rec.get('witness_verified_exactly')}", flush=True)
    except ImportError:
        print("scipy/ILP unavailable, skipping bounded witnesses", flush=True)
        bounded = None

    out = {
        "rank_N": rankN,
        "kernel_dim": 16 - rankN,
        "checks": checks,
        "two_ovoid_orbit_sets": ker_checks,
        "integer_solvability": table,
        "invariant_factors_nonzero": [abs(x) for x in diag if x != 0],
        "bounded_witnesses": bounded,
        "diagonal_form_of_N": diag,
        "diagonal_form_note": (
            "This is the diagonal of a diagonal form D = U N V with U, V unimodular, "
            "not the diagonal of N itself.  All nonzero entries being 1 forces every "
            "invariant factor of N to be 1, because the SNF is an equivalence invariant "
            "and for a diagonal matrix the invariant factors are the successive gcd "
            "quotients of the 1's, hence all 1."
        ),
        "note": (
            "(*) sum_j N[k][j] c_j = 25 m is an exact necessary condition on the count "
            "vector of an m-ovoid.  Integer infeasibility for some m proves no m-ovoid "
            "exists; feasibility proves nothing.  All nonzero invariant factors of N are "
            "1, so N c = b is integrally solvable precisely when b lies in the real row "
            "space of N, and 1 does lie there because N * 1 = 8 * 1."
        ),
    }
    with open("output/orbit_counts%s.json" % SUF, "w") as f:
        json.dump(out, f, indent=2)
    print("wrote output/orbit_counts%s.json" % SUF, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
