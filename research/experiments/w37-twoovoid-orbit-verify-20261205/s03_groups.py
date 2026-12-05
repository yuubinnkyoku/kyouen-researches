"""Step 3: group orders.

(a) |Sp(4,7)| by elementary counting (no group software): Sp(4,q) acts regularly
    on ordered symplectic bases, so |Sp(4,7)| = #{ordered symplectic bases}.
    Count #{(e,f) : B(e,f)=1} = 823200 by brute force over all 2400^2 pairs,
    and |Sp(2,7)| = #{(e,f) in F_7^2 : B(e,f)=1} = 336 by brute force.
    The complement of a symplectic pair is a 2-dimensional symplectic space, so
    |Sp(4,7)| = 823200 * 336 = 276595200.

(b) |PSp(4,7)| = |Sp(4,7)|/2: the centre of Sp(2n,q) for odd q is {+-I} (a scalar
    lambda*I is symplectic iff lambda^2 = 1), and a matrix acting trivially on all
    1-spaces is scalar.  Hence the point action has kernel {+-I} and order
    138297600.

(c) Both numbers are *recomputed* by this lane's own Schreier-Sims
    (`permgroup.Chain`), on the faithful action on the 2400 non-zero vectors
    (order |Sp|) and on the 400 points (order |PSp|), and the chains are
    certified by the deterministic Schreier test.

Run:  python s03_groups.py     (a few minutes)
Writes output/s03_groups.json
"""
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import board37 as B
import permgroup as P

OUT = os.path.join(HERE, "output", "s03_groups.json")

Q = 7
J = ((0, 1, 0, 0), (-1, 0, 0, 0), (0, 0, 0, 1), (0, 0, -1, 0))


# ---------------------------------------------------------------- matrices
def matmul(A, M):
    return tuple(tuple(sum(A[i][k] * M[k][j] for k in range(4)) % Q for j in range(4))
                 for i in range(4))


def transpose(A):
    return tuple(tuple(A[j][i] for j in range(4)) for i in range(4))


def is_symplectic(A):
    return matmul(matmul(transpose(A), J), A) == tuple(tuple(x % Q for x in r) for r in J)


def matvec(A, v):
    return tuple(sum(A[i][k] * v[k] for k in range(4)) % Q for i in range(4))


def transvection(v):
    """x -> x + B(x,v) v   (a symplectic transvection)."""
    return tuple(tuple(((1 if i == j else 0)
                        + v[i] * sum(J[j][k] * v[k] for k in range(4))) % Q
                       for j in range(4)) for i in range(4))


def diag_sympl(a, b):
    return ((a % Q, 0, 0, 0), (0, pow(a, -1, Q), 0, 0),
            (0, 0, b % Q, 0), (0, 0, 0, pow(b, -1, Q)))


def generator_matrices():
    """A generator set chosen independently of the lane under test.

    (That lane used 8 transvections + diag(2,3) + diag(3,2) + swap_blocks = 11
    matrices.  Here: 6 transvections in different directions, one diagonal torus
    element, the block swap, and J itself -- 9 matrices, and J is not in the
    other lane's list.)
    """
    e1, f1, e2, f2 = (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)
    vecs = [e1, f1, e2, f2,
            tuple((e1[k] + e2[k]) % Q for k in range(4)),
            tuple((f1[k] + f2[k]) % Q for k in range(4))]
    mats = [transvection(v) for v in vecs]
    mats.append(diag_sympl(3, 2))
    mats.append(((0, 0, 1, 0), (0, 0, 0, 1), (1, 0, 0, 0), (0, 1, 0, 0)))  # block swap
    mats.append(((0, 1, 0, 0), (-1, 0, 0, 0), (0, 0, 0, 1), (0, 0, -1, 0)))  # J
    return mats


# ------------------------------------------------------- counting |Sp(4,7)|
def count_symplectic_pairs():
    vecs = B.nonzero_vectors()
    V = np.array(vecs, dtype=np.int64)              # 2400 x 4
    Jm = np.array(J, dtype=np.int64)
    F = (V @ Jm @ V.T) % Q                          # F[i,j] = B(v_i, v_j)
    assert F.shape == (2400, 2400)
    n_one = int((F == 1).sum())
    # cross-check a few entries against the scalar implementation
    for (i, j) in [(0, 1), (0, 399), (7, 1234), (2399, 0)]:
        assert F[i, j] == B.form(vecs[i], vecs[j]), (i, j)
    return n_one, vecs, F


def count_sp2():
    """#ordered symplectic bases of F_7^2 = |Sp(2,7)|, by brute force."""
    vecs2 = [(a, b) for a in range(Q) for b in range(Q) if (a, b) != (0, 0)]

    def b2(x, y):
        return (x[0] * y[1] - x[1] * y[0]) % Q

    n = sum(1 for x in vecs2 for y in vecs2 if b2(x, y) == 1)
    return n


def main():
    t0 = time.time()
    out = {"lane": "w37-twoovoid-orbit-verify-20261205", "step": "s03_groups"}

    # ---- (a) elementary counting ---------------------------------------
    n_pairs, vecs, F = count_symplectic_pairs()
    sp2 = count_sp2()
    out["elementary_count"] = {
        "nonzero_vectors_F7_4": len(vecs),
        "pairs_with_B_equals_1_bruteforce": n_pairs,
        "expected_2400_times_343": 2400 * 343,
        "alternating": bool(np.all(np.diag(F) == 0)),
        "antisymmetric": bool(np.all((F + F.T) % Q == 0)),
        "sp2_order_bruteforce": sp2,
        "expected_sp2_7_times_48": 7 * 48,
        "Sp47_order_from_counting": n_pairs * sp2,
        "formula_7^4*(7^2-1)*(7^4-1)": Q ** 4 * (Q * Q - 1) * (Q ** 4 - 1),
        "PSp47_order": n_pairs * sp2 // 2,
        "argument": ("Sp(4,q) acts regularly on ordered symplectic bases; a symplectic pair "
                     "spans a non-degenerate plane whose complement is again a 2-dim symplectic "
                     "space, so #bases = #{(e,f): B(e,f)=1} * |Sp(2,q)|."),
    }
    assert n_pairs == 2400 * 343, n_pairs
    assert sp2 == 336
    SP = n_pairs * sp2
    PSP = SP // 2
    out["elementary_count"]["Sp47_order"] = SP
    out["elementary_count"]["PSp47_order"] = PSP
    assert SP == Q ** 4 * (Q * Q - 1) * (Q ** 4 - 1) == 276595200
    assert PSP == 138297600
    print("elementary counting: |Sp(4,7)| =", SP, " |PSp(4,7)| =", PSP, flush=True)

    # ---- (b) generators and the two actions ----------------------------
    board = B.Board37()
    mats = generator_matrices()
    out["generators"] = {
        "count": len(mats),
        "all_symplectic": all(is_symplectic(M) for M in mats),
        "matrices": [[list(r) for r in M] for M in mats],
    }
    assert out["generators"]["all_symplectic"]
    lineset = {frozenset(L) for L in board.lines}

    # faithful action on the 2400 non-zero vectors
    vidx = {v: i for i, v in enumerate(vecs)}
    perms2400 = [tuple(vidx[B.reduce_scalar(matvec(M, v))] for v in vecs) for M in mats]
    # projective action on the 400 points
    pidx = {p: i for i, p in enumerate(board.points)}
    perms400 = [tuple(pidx[B.reduce_scalar(matvec(M, p))] for p in board.points) for M in mats]
    # both must preserve the isotropic line set
    for p in perms400:
        assert all(frozenset(p[x] for x in L) in lineset for L in board.lines)
    out["generators"]["all_preserve_the_400_isotropic_lines"] = True
    print("generator checks done at %.1fs" % (time.time() - t0), flush=True)

    # ---- (c) Schreier-Sims --------------------------------------------
    ch2400 = P.Chain(len(vecs)).build(perms2400)
    ok2400, why2400 = ch2400.verify()
    out["sp_on_2400_vectors"] = {
        "order": ch2400.order(),
        "expected": SP,
        "matches": ch2400.order() == SP,
        "schreier_certificate": ok2400,
        "certificate_failure": why2400,
        "base": list(ch2400.base),
        "level_orbit_sizes": ch2400.level_sizes(),
        "strong_generators_per_level": [len(x) for x in ch2400.lev],
        "seconds": None,
    }
    assert ok2400 and ch2400.order() == SP, out["sp_on_2400_vectors"]
    print("|Sp(4,7)| on 2400 vectors =", ch2400.order(), "at %.1fs" % (time.time() - t0), flush=True)

    t400 = time.time()
    ch400 = P.Chain(len(board.points)).build(perms400)
    ok400, why400 = ch400.verify()
    out["psp_on_400_points"] = {
        "order": ch400.order(),
        "expected": PSP,
        "matches": ch400.order() == PSP,
        "schreier_certificate": ok400,
        "certificate_failure": why400,
        "base": list(ch400.base),
        "level_orbit_sizes": ch400.level_sizes(),
        "strong_generators_per_level": [len(x) for x in ch400.lev],
        "seconds": round(time.time() - t400, 1),
    }
    assert ok400 and ch400.order() == PSP, out["psp_on_400_points"]
    print("|PSp(4,7)| on 400 points =", ch400.order(), "at %.1fs" % (time.time() - t0), flush=True)

    # transitivity sanity checks (exact orbit enumeration)
    orb_pts = P.orbit_of(0, perms400, 400)
    out["psp_on_400_points"]["point_orbit"] = len(orb_pts)
    assert len(orb_pts) == 400
    line_perms = []
    lindex = {frozenset(L): i for i, L in enumerate(board.lines)}
    for p in perms400:
        line_perms.append(tuple(lindex[frozenset(p[x] for x in L)] for L in board.lines))
    orb_lines = P.orbit_of(0, line_perms, 400)
    out["psp_on_400_points"]["line_orbit"] = len(orb_lines)
    assert len(orb_lines) == 400

    out["seconds_total"] = round(time.time() - t0, 1)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "generators"}, indent=1))
    print("total seconds", out["seconds_total"])


if __name__ == "__main__":
    main()
