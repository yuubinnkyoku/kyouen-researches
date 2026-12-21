"""Minimal exact integer certificates for  N^T u = 1  (points) and  N t = 1  (lines).

Context.  Let N be the 400x400 point-line incidence matrix of W(3,7).  A point
set S with every line meeting it in m points satisfies N^T 1_S = m*1, so
"m*1 in im_Z(N^T)" is a necessary condition for an m-ovoid.  This script proves
that the necessary condition holds for EVERY m by exhibiting one integer vector
u with N^T u = 1 (then m*u solves the system for m), and the same on the line
side.  Because the certificate is verified with exact integer arithmetic on all
400 line sums, the result is a proof and not solver output.

The search is performed inside the Singer-invariant sublattice (16 point orbits
of 25 points), so u = sum_i a_i 1_{O_i} is described by 16 small integers.  The
16x16 orbit matrix M is shown to have Smith normal form diag(1,...,1,0,...,0)
with nine 1s, i.e. the invariant lattice is *saturated*: solvability of M a = c
over Z is decided by solvability over Q, and c = 1 is rationally solvable.
"""

import json
import os
import sys

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

HERE = os.path.dirname(os.path.abspath(__file__))
R43 = os.path.normpath(os.path.join(HERE, "..", "w37-movoid-boolean-algebra-20261206"))
sys.path.insert(0, R43)

import boolean_algebra as BA  # noqa: E402
from geom import Geometry  # noqa: E402


def snf(M):
    D = smith_normal_form(Matrix(M.tolist()), domain=ZZ)
    n = min(D.rows, D.cols)
    return [abs(int(D[i, i])) for i in range(n)]


def minimax_solve(M, c):
    """Minimise t subject to M a = c, |a_i| <= t, a integral.  Returns (t, a)."""
    n = M.shape[1]
    # variables: a_0..a_{n-1}, t ; rows: M a = c ; a_i - t <= 0 ; -a_i - t <= 0
    A = np.zeros((n + 2 * n + 0, n + 1))
    A[:n, :n] = M
    A[:n, n] = 0.0
    for i in range(n):
        A[n + i, i] = 1.0
        A[n + i, n] = -1.0
        A[2 * n + i, i] = -1.0
        A[2 * n + i, n] = -1.0
    lo = np.concatenate([c.astype(float), np.full(2 * n, -np.inf)])
    hi = np.concatenate([c.astype(float), np.zeros(2 * n)])
    cost = np.zeros(n + 1)
    cost[n] = 1.0
    integ = np.concatenate([np.ones(n), np.zeros(1)])
    lb = np.concatenate([np.full(n, -1000.0), [0.0]])
    ub = np.concatenate([np.full(n, 1000.0), [1000.0]])
    res = milp(c=cost, constraints=[LinearConstraint(A, lo, hi)], integrality=integ,
               bounds=Bounds(lb, ub))
    if res.x is None:
        return None, None
    a = np.rint(res.x[:n]).astype(np.int64)
    return int(round(res.x[n])), a


def main():
    geo = Geometry()
    mat, perm = BA.find_element(geo, [25] * 16)
    porb = BA.orbits(perm, geo.n)
    lperm = [geo._line_of_points[frozenset(perm[p] for p in L)] for L in geo.lines]
    lorb = BA.orbits(lperm, len(geo.lines))
    assert len(porb) == 16 and all(len(o) == 25 for o in porb)
    assert len(lorb) == 16 and all(len(o) == 25 for o in lorb)

    M = np.zeros((16, 16), dtype=np.int64)
    for Li, orb in enumerate(lorb):
        L = geo.lines[orb[0]]
        for i, s in enumerate(porb):
            M[Li, i] = sum(1 for p in L if p in set(s))
    assert M.sum() == 16 * 8

    report = {"orbit_matrix_snf": snf(M), "point_side": {}, "line_side": {}}

    for label, mat16, unknown_type, orbits_for_u in (
        ("point_side", M, "points", porb),          # unknowns per point orbit
        ("line_side", M.T.copy(), "lines", lorb),   # unknowns per line orbit
    ):
        c = np.ones(16, dtype=np.int64)
        d1 = snf(mat16)
        d2 = snf(np.column_stack([mat16, c]))
        solvable = d1 == d2
        report[label]["snf"] = d1
        report[label]["snf_augmented"] = d2
        report[label]["solvable_over_Z"] = solvable
        print("%s: snf=%s augmented=%s solvable_over_Z=%s" % (label, d1, d2, solvable))
        if not solvable:
            continue
        for cap in (1, 2, 3):
            t, a = minimax_solve(mat16, c)
            if a is None:
                continue
            # verify the 16 equations exactly and then every one of the 400 rows
            assert np.array_equal(mat16 @ a, c), (a, mat16 @ a)
            u = np.zeros(400, dtype=np.int64)
            for i, o in enumerate(orbits_for_u):
                for p in o:
                    u[p] = a[i]
            bad = 0
            if unknown_type == "points":
                for L in geo.lines:
                    if sum(int(u[p]) for p in L) != 1:
                        bad += 1
            else:
                for x in range(400):
                    s = 0
                    for lid in range(400):
                        if u[lid] and x in set(geo.lines[lid]):
                            s += int(u[lid])
                    if s != 1:
                        bad += 1
            print("  minimax t=%d  a=%s  bad_rows=%d  sum(u)=%d  max|u|=%d  l1=%d" % (
                t, a.tolist(), bad, int(u.sum()), int(np.abs(u).max()), int(np.abs(u).sum())))
            assert bad == 0
            report[label]["certificate"] = {
                "minimax_bound": t, "a": [int(x) for x in a],
                "sum_u": int(u.sum()), "l1": int(np.abs(u).sum()),
                "value_set": sorted({int(x) for x in u}),
                "bad_rows": bad,
            }
            break
        # u for m=1 scales: m*1 = N^T (m u)
        report[label]["scaling"] = "m*1 = image of m*u for every integer m"

    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    with open(os.path.join(HERE, "output", "integral_certificates.json"), "w", newline="\n") as f:
        json.dump(report, f, indent=1, sort_keys=True)
        f.write("\n")
    print("wrote output/integral_certificates.json")


if __name__ == "__main__":
    main()
