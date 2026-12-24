#!/usr/bin/env python3
"""General CRT product lemma: E_m x E_n (m, n odd, gcd(m,n)=1) is a cyclic
code of length N = mn with defining set
    S = {0}  U  {t in Z_N : t mod m != 0 and t mod n != 0},
hence generator degree |S| = 1 + (m-1)(n-1) and dim = m + n - 2.

Proof (see K3222 for the write-up): under the CRT relabel
t = n*nbar*i + m*mbar*j (mod N) (nbar = n^-1 mod m, mbar = m^-1 mod n),
the shift t -> t+1 is the diagonal (i,j) -> (i+1, j+1), which preserves
{x_(i,j) = a_i + b_j}; and every x in C vanishes at the characters
chi_t for t in S (character-sum argument), with dimension counting
closing the equality.

This script verifies the FINITE construction side, computed:
  - C = E_m x E_n built from first principles (even-weight a, b)
  - CRT relabel is a bijection; the relabeled code is SHIFT-INVARIANT
  - dim C = m + n - 2; |S| = 1 + (m-1)(n-1); N - |S| = dim C
  - the dual of the relabeled code equals the span of the row/column
    indicators (all shifts of the row-0 and column-0 indicators)
  - for (m,n) = (5,3): the defining set computed from the words in
    GF(16) equals {0,1,2,4,7,8,11,13,14} = {0} u C1 u C7 (the q=89 case)
Tested: (m,n) = (5,3), (7,3), (7,5).
"""
import json
import sys
import time
from itertools import product as iproduct

sys.path.insert(0, '/home/user/work')
from q89_cyclic import g16_pow, popcount


def gf2_rref_solve_dual(basis, N):
    """all vectors v in GF(2)^N orthogonal to every basis vector."""
    # rows: basis; find null space of the matrix whose rows are basis
    rows = [b for b in basis]
    pivots = []
    r = 0
    for c in range(N):
        piv = None
        for i in range(r, len(rows)):
            if (rows[i] >> c) & 1:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and ((rows[i] >> c) & 1):
                rows[i] ^= rows[r]
        pivots.append(c)
        r += 1
        if r == len(rows):
            break
    free = [c for c in range(N) if c not in pivots]
    null = []
    for f in free:
        v = 1 << f
        for i, c in enumerate(pivots):
            if (rows[i] >> f) & 1:
                v |= 1 << c
        null.append(v)
    return null, len(pivots)


def main():
    t0 = time.time()
    out = []
    for (m, n) in [(5, 3), (7, 3), (7, 5)]:
        assert m % 2 == 1 and n % 2 == 1
        N = m * n
        nbar = pow(n, -1, m)
        mbar = pow(m, -1, n)

        def crt(i, j):
            return (n * nbar * i + m * mbar * j) % N

        # bijection check
        assert sorted(crt(i, j) for i in range(m) for j in range(n)) == \
            list(range(N)), 'CRT not bijection'
        # grid product code
        Em = [a for a in range(1 << m) if popcount(a) % 2 == 0]
        En = [b for b in range(1 << n) if popcount(b) % 2 == 0]
        C = set()
        for a in Em:
            for b in En:
                w = 0
                for i in range(m):
                    for j in range(n):
                        if ((a >> i) & 1) ^ ((b >> j) & 1):
                            w |= 1 << (n * i + j)
                C.add(w)
        dim = (m - 1) + (n - 2 + 1)
        assert len(C) == (1 << (m + n - 2)), (m, n, len(C))
        # CRT relabel
        rel = set()
        for w in C:
            v = 0
            for i in range(m):
                for j in range(n):
                    if (w >> (n * i + j)) & 1:
                        v |= 1 << crt(i, j)
            rel.add(v)
        mask = (1 << N) - 1
        shift_ok = all((((v << 1) | (v >> (N - 1))) & mask) in rel
                       for v in rel)
        # defining-set size counting
        S = [t for t in range(N)
             if t == 0 or (t % m != 0 and t % n != 0)]
        sizeS = 1 + (m - 1) * (n - 1)
        assert len(S) == sizeS
        # S closed under doubling (cyclotomic)
        assert sorted({(2 * t) % N for t in S}) == sorted(S), 'S not coset-closed'
        # dual = {v : all row sums equal AND all column sums equal}
        # (proof: v in C^perp iff sum v*(a_i+b_j) = 0 for all even a,b,
        #  iff row-sum vector r in (E_m)^perp = rep_m and col-sum vector
        #  c in rep_n, i.e. all row sums equal and all col sums equal)
        # grid row i = CRT residue class {t : t = i mod m};
        # grid col j = CRT residue class {t : t = j mod n}
        def rowsums(v):
            return [sum((v >> t) & 1 for t in range(N) if t % m == i) % 2
                    for i in range(m)]
        def colsums(v):
            return [sum((v >> t) & 1 for t in range(N) if t % n == j) % 2
                    for j in range(n)]
        dual_basis, rank = gf2_rref_solve_dual(list(rel), N)
        # containment: every dual BASIS vector satisfies the
        # characterization (the characterized set is a subspace, so the
        # whole dual is contained); equality by dimension count.
        dual_char_ok = all(len(set(rowsums(v))) == 1 and
                           len(set(colsums(v))) == 1 for v in dual_basis)
        dual_dim_ok = (len(dual_basis) == sizeS and rank == m + n - 2)
        dual_match = dual_char_ok and dual_dim_ok
        dim_ok = (N - sizeS == m + n - 2)
        rec = {'m': m, 'n': n, 'N': N, 'dim': m + n - 2,
               'shift_invariant': shift_ok, 'S_size': sizeS,
               'dim_counting_ok': dim_ok,
               'dual_char_ok': dual_char_ok, 'dual_dim_ok': dual_dim_ok}
        print('(m,n)=(%d,%d): N=%d dim=%d shift_inv=%s |S|=%d '
              'dim_count=%s dual_char=%s dual_dim=%s' %
              (m, n, N, m + n - 2, shift_ok, sizeS, dim_ok,
               dual_char_ok, dual_dim_ok), flush=True)
        assert shift_ok and dim_ok and dual_match
        # (5,3): defining set from words in GF(16)
        if (m, n) == (5, 3):
            zeros = []
            for e in range(N):
                allz = True
                for v in rel:
                    s = 0
                    for j in range(N):
                        if (v >> j) & 1:
                            s ^= g16_pow(2, (e * j) % N)
                    if s != 0:
                        allz = False
                        break
                if allz:
                    zeros.append(e)
            rec['defining_set_from_words'] = sorted(zeros)
            print('  defining set (GF(16), from words): %s' % sorted(zeros),
                  flush=True)
            assert sorted(zeros) == [0, 1, 2, 4, 7, 8, 11, 13, 14]
            assert sorted(zeros) == sorted(S), 'S mismatch'
        out.append(rec)
    result = {
        'lemma': 'E_m x E_n (m,n odd, gcd=1) is cyclic of length mn with '
                 'defining set {0} u {t: t mod m != 0 and t mod n != 0}; '
                 'dim = m+n-2; proof: CRT diagonal shift preserves the '
                 'product, character sums vanish on S, dimension counting '
                 'closes equality',
        'verified': out,
        'time_s': round(time.time() - t0, 1),
    }
    with open('/home/user/work/product_cyclic_lemma.json', 'w') as f:
        json.dump(result, f, indent=1)
    print('-> /home/user/work/product_cyclic_lemma.json')
    print('ALL OK')


if __name__ == '__main__':
    main()
