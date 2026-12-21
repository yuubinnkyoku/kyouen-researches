"""Brute-force verification of eps_blocks on small complexes.

Everything here is built from the definition:
  * the signed permutation matrices M_k(h) of h on the k-cells of a concrete complex;
  * C^H_eps[k] = {x : M_k(h) x = eps(h) x for all h}   (integer kernel, checked as a
    saturated lattice: each claimed generator fixed, independence, SNF = 1s, rank);
  * C_{H,eps}[k] = Z^{cells} / sum_h (M_k(h) - eps(h)) Z^{cells}  (sympy SNF);
  * t_eps(sigma (x) 1) = sum_h eps(h) sgn(h,sigma) h sigma, computed literally.
Then the code's twist.eps_blocks + diamond output is compared with these.
"""
import importlib.util
import os
import sys

import sympy
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "tw", os.path.join(os.path.dirname(HERE), "twist.py"))
T = importlib.util.module_from_spec(spec)
sys.modules["tw"] = T
spec.loader.exec_module(T)
B = T.B


def bits(mask):
    return B.bits(mask)


def snf_chain(matrix):
    """Invariant factors (nonzero, sorted, divisibility) of an integer matrix."""
    if not matrix or not matrix[0]:
        return []
    S = smith_normal_form(Matrix(matrix), domain=ZZ)
    out = []
    for i in range(min(S.rows, S.cols)):
        v = abs(int(S[i, i]))
        if v not in (0, 1):
            out.append(v)
    # Smith form gives d_i | d_{i+1}; the 1s are dropped as trivial summands.
    return sorted(out)


def sature(matrix):
    """True iff the columns of ``matrix`` form a saturated sublattice of Z^rows."""
    return not snf_chain(matrix)


# ------------------------------------------------------------------ the complexes
def signed_matrices(level, elements):
    """M[h] = signed permutation matrix of h on ``level`` (cells x cells)."""
    index = {cell: i for i, cell in enumerate(sorted(level))}
    cells = sorted(level)
    out = {}
    for h in elements:
        M = [[0] * len(cells) for _ in cells]
        for cell in cells:
            image = B.shuffle(h, cell)
            assert image in index, "not a group action on this level"
            M[index[image]][index[cell]] = B.sign_of(h, cell)
        out[h] = M
    return cells, index, out


def matmul(A, Bm):
    return [[sum(A[i][k] * Bm[k][j] for k in range(len(Bm))) for j in range(len(Bm[0]))]
            for i in range(len(A))]


def matvec(A, v):
    return [sum(row[j] * v[j] for j in range(len(v))) for row in A]


def kernel_rank(blocks, n):
    """dim_Q of the common kernel of the integer matrices in ``blocks``."""
    rows = []
    for A in blocks:
        rows.extend(A)
    if not rows:
        return n
    return n - Matrix(rows).rank()


def coinvariants(blocks, n):
    """Invariant factors of Z^n / sum_h (M(h) - eps(h)) Z^n."""
    R = [[0] * (n * len(blocks)) for _ in range(n)]
    for b, A in enumerate(blocks):
        for i in range(n):
            for j in range(n):
                R[i][b * n + j] = A[i][j]
    factors = snf_chain(R)
    free = n - sum(1 for _ in range(0))  # placeholder; rank computed below
    if not blocks:
        return factors
    rank = Matrix(R).rank() if R and R[0] else 0
    return factors, n - rank


def transfer(level, index, perm_mats, elements, eps, sigma_mask):
    """sum_h eps(h) sgn(h,sigma) h.sigma, as a vector on the cells of ``level``."""
    vec = [0] * len(index)
    for h in elements:
        image = B.shuffle(h, sigma_mask)
        vec[index[image]] += eps[h] * B.sign_of(h, sigma_mask)
    return vec


def case(name, elements, gens, levels, eps_list, boundary_signs=None):
    print("=" * 78)
    print("CASE", name, "|H| =", len(elements))
    reports = {}
    for label, eps in eps_list:
        record = T.eps_blocks(levels, gens, eps)
        complexes, meta = T.D.diamond(record, len(elements))
        reports[label] = (record, complexes, meta, eps)
        print("-- eps =", label, " code: live", record["live_counts"],
              "dead", record["dead_counts"])
    for label, eps in eps_list:
        record, complexes, meta, _ = reports[label]
        for k, level in enumerate(levels):
            cells, index, M = signed_matrices(level, elements)
            n = len(cells)
            blocks = [[[M[h][i][j] - (eps[h] if i == j else 0) for j in range(n)]
                       for i in range(n)] for h in elements]
            # ---- invariants
            rankQ = kernel_rank(blocks, n)
            livevecs = []
            for orbit, is_dead in enumerate(record["per"][k]["dead"]):
                if is_dead:
                    continue
                coeff = record["per"][k]["coeffs"][orbit]
                v = [0] * n
                for cell, c in coeff.items():
                    v[index[cell]] = c
                for h in elements:                       # (i) genuinely invariant
                    assert matvec(M[h], v) == [eps[h] * x for x in v], (k, orbit, h)
                livevecs.append(v)
            expect_live = sum(1 for d in record["per"][k]["dead"] if not d)
            ok_rank = (rankQ == expect_live == len(livevecs))
            ok_sat = sature([[v[i] for v in livevecs] for i in range(n)]) if livevecs else True
            print("   deg %d: Q-rank C^H_eps = %d, code live = %d, invariant vectors = %d %s"
                  "  saturated=%s" % (k, rankQ, expect_live, len(livevecs),
                                      "OK" if ok_rank else "MISMATCH", ok_sat))
            # ---- coinvariants
            res = coinvariants(blocks, n)
            if isinstance(res, tuple):
                factors, free = res
            else:
                factors, free = res, n
            expect_dead = sum(1 for d in record["per"][k]["dead"] if d)
            want = [2] * expect_dead
            print("        C_{H,eps} = Z^%d + %s   code: Z^%d + Z/2 x %d  %s" %
                  (free, factors or "-", expect_live, expect_dead,
                   "OK" if (free == expect_live and factors == want) else "MISMATCH"))
            # ---- transfer formula on each orbit
            for orbit, rep in enumerate(record["per"][k]["reps"]):
                t = transfer(level, index, M, elements, eps, rep)
                if record["per"][k]["dead"][orbit]:
                    if any(t):
                        print("        TRANSFER: dead orbit %d has t = %r (want 0)"
                              % (orbit, t))
                else:
                    coeff = record["per"][k]["coeffs"][orbit]
                    stab = len(elements) // record["per"][k]["sizes"][orbit]
                    want_vec = [0] * n
                    for cell, c in coeff.items():
                        want_vec[index[cell]] = stab * c
                    print("        transfer on live orbit %d (|S|=%d): %s" %
                          (orbit, stab, "OK |S|.x_O" if t == want_vec
                           else "MISMATCH %r vs %r" % (t, want_vec)))
        # ---- degree-by-degree types from the code, for the record
        for cname in ("C^H", "C_H", "Q", "D", "L"):
            print("   code %-4s %s" % (cname, [T.D.type_string(complexes[cname][j])
                                              for j in sorted(complexes[cname])]))
    return reports


# ---------------------------------------------------------------------- the cases
def c4_square():
    rho = (1, 2, 3, 0)
    ident = (0, 1, 2, 3)
    e2 = T.C82.compose(rho, rho)
    e3 = T.C82.compose(rho, e2)
    elements = [ident, rho, e2, e3]
    gens = [rho]
    levels = [[1, 2, 4, 8], [3, 6, 12, 9]]
    eps_list = [("1", {h: 1 for h in elements}),
                ("nontriv", {ident: 1, rho: -1, e2: 1, e3: -1})]
    return case("C4 on a 4-cycle", elements, gens, levels, eps_list)


def v4_tetrahedron():
    a = (1, 0, 3, 2)      # (0 1)(2 3)
    b = (2, 3, 0, 1)      # (0 2)(1 3)
    ident = (0, 1, 2, 3)
    ab = T.C82.compose(a, b)
    elements = [ident, a, b, ab]
    gens = [a, b]
    verts = [1, 2, 4, 8]
    edges = [3, 5, 6, 9, 10, 12]
    triangles = [7, 11, 13, 14]
    levels = [verts, edges, triangles]
    eps_list = [("1", {h: 1 for h in elements}),
                ("eps(a)=-1", {ident: 1, a: -1, b: 1, ab: -1}),
                ("eps(a)=eps(b)=-1", {ident: 1, a: -1, b: -1, ab: 1})]
    return case("V4 on a tetrahedron", elements, gens, levels, eps_list)


def c2_triangle():
    swap = (1, 0, 2)
    ident = (0, 1, 2)
    elements = [ident, swap]
    gens = [swap]
    levels = [[1, 2, 4], [3, 5, 6], [7]]
    eps_list = [("1", {h: 1 for h in elements}),
                ("sign", {ident: 1, swap: -1})]
    return case("C2 on a triangle", elements, gens, levels, eps_list)


c4_square()
v4_tetrahedron()
c2_triangle()
