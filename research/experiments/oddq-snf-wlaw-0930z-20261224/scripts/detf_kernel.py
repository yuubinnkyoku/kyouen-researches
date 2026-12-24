"""det F kernel structure for q = 1 mod 4 (0930z addendum).

F = E with the tangent diagonal zeroed (cprime_full.build_F). For every
q = 1 mod 4 with saved extraction data (q = 5..61), compute det F exactly,
its 2-adic valuation, its squarefree kernel, and the GF(2) kernel of F mod 2.

Computed observations (8/8 primes q = 5,13,17,29,37,41,53,61):
  - dim ker2 F = 1 for ALL of them, and the kernel is spanned by the
    all-ones vector 1. PROVED (universal, q = 1 mod 4): dl and tang_D are
    +-1 (pipeline-asserted), so E is a +-1 matrix and E mod 2 = J; F has
    order h = (q+1)/2 odd, each row has one zero (at tau_j) and h-1
    entries +-1, so each row sum = h-1 = 0 (mod 2). The = 1 part (corank
    exactly 1, not more) is computed: proved for the six q = 5 mod 8
    primes via v2(det F) = 1, computed directly for q = 17, 41.
    Note: E mod 2 = J makes any mod-2 statement about E entries vacuous.
  - v2(det F_q) = 1 if q = 5 mod 8, v2(det F_q) = 2 if q = 1 mod 8.
    Combined with dim ker2 F = 1 this pins the 2-part of SNF(F) to
    [2] (q = 5 mod 8) resp. [4] (q = 1 mod 8): exactly one even invariant
    factor. Conjecture (2 data points on the q = 1 mod 8 side): the even
    invariant factor is 2 if chi(2) = -1, 4 if chi(2) = +1.
  - odd(det F_q) = +-(square) or +-3*(square); the squarefree kernel of
    det F is supported on {2, 3} only (contrast: det C kernels are
    {1, 3, 5, 7}). The 3-kernel occurs at q = 37, 61 so far (not at
    q = 13); all three have 3 | h, so 3 | h is necessary but not
    sufficient in the current data.

Outputs: outputs/detf_kernel.json
"""
import json
import math
import sys
from fractions import Fraction

sys.path.insert(0, 'scripts')
from cprime_full import build_F
from cprime_shadow_kernel import gf2_kernel


def det_exact(M):
    n = len(M)
    A = [[Fraction(x) for x in row] for row in M]
    det = Fraction(1)
    for c in range(n):
        piv = None
        for i in range(c, n):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            return Fraction(0)
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
            det = -det
        det *= A[c][c]
        pv = A[c][c]
        for i in range(c + 1, n):
            if A[i][c] != 0:
                f = A[i][c] / pv
                for j in range(c, n):
                    A[i][j] -= f * A[c][j]
    return det


def factorize(x):
    x = abs(int(x))
    f = {}
    p = 2
    while p * p <= x:
        while x % p == 0:
            f[p] = f.get(p, 0) + 1
            x //= p
        p += 1
    if x > 1:
        f[x] = f.get(x, 0) + 1
    return f


def main():
    datasets = []
    for fn in ['cprime_small.json', 'cprime_big.json', 'cprime_q37.json']:
        datasets += json.load(open('outputs/' + fn))
    datasets += json.load(open('outputs/ext_seq.json'))
    for fn in ['cprime_data_q53.json', 'cprime_data_q61.json']:
        datasets.append(json.load(open('outputs/' + fn)))
    out = []
    for D in datasets:
        q = D['q']
        if q % 4 != 1:
            continue
        F, _p, _u, _r, _s = build_F(D)
        n = len(F)
        B = [[int(x) % 2 for x in row] for row in F]
        basis = gf2_kernel(B, n)
        dim_ker2 = len(basis)
        ones_in_kernel = (dim_ker2 == 1 and basis[0] == [1] * n)
        dF = det_exact(F)
        assert dF.denominator == 1
        dF = int(dF)
        f = factorize(dF)
        v2 = f.get(2, 0)
        m = 1
        for p, e in f.items():
            if p != 2 and e % 2:
                m *= p
        rest = abs(dF) // (2 ** v2) // m
        s = math.isqrt(rest)
        rec = {'q': q, 'q_mod8': q % 8, 'n': n, 'detF': str(dF),
               'v2_detF': v2,
               'dim_ker2_F': dim_ker2,
               'ker2_F_is_all_ones': ones_in_kernel,
               'odd_kernel': m, 'odd_part_is_square': s * s == rest,
               'factorization': {str(p): e for p, e in f.items()}}
        out.append(rec)
        print(f"q={q:3d} (mod 8 = {q % 8}): det F = {dF}, v2 = {v2}, "
              f"dim ker2 F = {dim_ker2} (all-ones: {ones_in_kernel}), "
              f"odd kernel = {m}, odd part square = {rec['odd_part_is_square']}")
    json.dump(out, open('outputs/detf_kernel.json', 'w'), indent=1)
    print('saved outputs/detf_kernel.json')


if __name__ == '__main__':
    main()
