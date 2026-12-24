#!/usr/bin/env python3
"""Constructive isomorphism proof: K_atom(q=89) = [15,6,6] is the
5x3-grid product code  C_grid = { x : x(phi(i,j)) = a_i XOR b_j,
a in E_5, b in E_3 }  where E_n is the even-weight code of length n.

Discovery path (all verified below):
  - K_atom(q=89) has 5 words of weight 12; their zero-sets T_1..T_5
    (3 points each) PARTITION the 15 coordinates.
  - It has 3 words of weight 10; their zero-sets Q_1..Q_3 (5 points
    each) PARTITION the 15 coordinates.
  - |T_i cap Q_j| = 1 for all i, j  ->  the 15 coordinates form a
    5x3 grid via phi(i,j) = the unique point in T_i cap Q_j.
  - Under this relabeling the code is exactly
    { a(x) 1_3 + 1_5 b(x) } = { x_{ij} = a_i + b_j }.
Weight enumerator check: 1 + 25x^6 + 30x^8 + 3x^10 + 5x^12.
Everything computed, finite, no universal claims.
"""
import sys
import json
from collections import Counter
from itertools import combinations

sys.path.insert(0, '/home/user/work')
from light_cprime import extract_light
from atom_structure import build_E, gf2_kernel


def katom_words(q):
    D = extract_light(q, verbose=False)
    E, pairs = build_E(D)
    h = D['h']
    B = [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)]
                     for i in range(1, h)]
    basis = gf2_kernel(B, h)
    dim = len(basis)
    pats = {}
    for j, P in enumerate(pairs):
        c = tuple((b >> j) & 1 for b in basis)
        pats.setdefault(c, []).append(P)
    nz = [p for p in pats if any(p)]
    m = len(nz)
    assert m == 15 and dim == 6, (m, dim)
    words = set()
    for a in range(1 << dim):
        w = tuple(sum(((a >> i) & 1) and p[i] for i in range(dim)) % 2
                  for p in nz)
        words.add(w)
    assert len(words) == 64
    return words


def main():
    q = 89
    n = 15
    K = katom_words(q)
    W = dict(Counter(sum(w) for w in K))
    print('K_atom(q=89) W =', dict(sorted(W.items())))
    assert W == {0: 1, 6: 25, 8: 30, 10: 3, 12: 5}

    # --- step 1: weight-12 words -> zero-sets T_i --------------------------
    w12 = sorted([w for w in K if sum(w) == 12])
    T = [tuple(i for i, x in enumerate(w) if x == 0) for w in w12]
    print('T_i (zero-sets of the 5 weight-12 words):')
    for t in T:
        print('   ', t)
    flat = sorted(x for t in T for x in t)
    assert flat == list(range(n)), 'T_i do not partition the coordinates'
    print('[1] T_1..T_5 partition the 15 coordinates: True')

    # --- step 2: weight-10 words -> zero-sets Q_j --------------------------
    w10 = sorted([w for w in K if sum(w) == 10])
    Q = [tuple(i for i, x in enumerate(w) if x == 0) for w in w10]
    print('Q_j (zero-sets of the 3 weight-10 words):')
    for t in Q:
        print('   ', t)
    flat = sorted(x for t in Q for x in t)
    assert flat == list(range(n)), 'Q_j do not partition'
    print('[2] Q_1..Q_3 partition the 15 coordinates: True')

    # --- step 3: grid property ---------------------------------------------
    for i, t in enumerate(T):
        for j, qq in enumerate(Q):
            cap = set(t) & set(qq)
            assert len(cap) == 1, (i, j, cap)
    print('[3] |T_i & Q_j| = 1 for all 15 pairs: True')
    phi = {}
    for i, t in enumerate(T):
        for j, qq in enumerate(Q):
            phi[(i, j)] = (set(t) & set(qq)).pop()
    assert sorted(phi.values()) == list(range(n))

    # --- step 4: candidate grid code ----------------------------------------
    E5 = [tuple((a >> i) & 1 for i in range(5)) for a in range(32)
          if bin(a).count('1') % 2 == 0]
    E3 = [tuple((b >> j) & 1 for j in range(3)) for b in range(8)
          if bin(b).count('1') % 2 == 0]
    assert len(E5) == 16 and len(E3) == 4
    Cgrid = set()
    for a in E5:
        for b in E3:
            w = [0] * n
            for i in range(5):
                for j in range(3):
                    w[phi[(i, j)]] = a[i] ^ b[j]
            Cgrid.add(tuple(w))
    assert len(Cgrid) == 64, len(Cgrid)
    print('[4] |C_grid| = 16*4 = 64: True')

    # --- step 5: set equality ------------------------------------------------
    same = (Cgrid == K)
    print('[5] C_grid == K_atom(q=89) as sets of 64 words:', same)
    WC = dict(Counter(sum(w) for w in Cgrid))
    print('    C_grid W =', dict(sorted(WC.items())))

    if same:
        print()
        print('CONCLUSION (computed, constructive): K_atom(q=89) is '
              'explicitly isomorphic to the 5x3-grid product code')
        print('  C_grid = { x_{(i,j)} = a_i XOR b_j : a in E_5, b in E_3 },')
        print('i.e. E_5 (x) 1_3  +  1_5 (x) E_3, via the explicit '
              'coordinate bijection')
        print('  phi(i,j) = the unique coordinate in T_i & Q_j.')
        print('This is NOT the cyclic (x+1)*BCH[15,7,5] subcode (its '
              'weight enumerator is 1+30x^6+15x^8+18x^10).')
        # automorphism sanity: S_5 x S_3 acts on the grid; all 5!*3! = 720
        # permutations preserve the code (verified word-by-word)
        inv = {}
        for (i, j), c in phi.items():
            inv[c] = (i, j)
        aut = 0
        import itertools as it
        for sp in it.permutations(range(5)):
            for sq in it.permutations(range(3)):
                sigma = [0] * n
                for c in range(n):
                    i, j = inv[c]
                    sigma[c] = phi[(sp[i], sq[j])]
                img = set()
                for w in K:
                    wp = [0] * n
                    for c in range(n):
                        wp[sigma[c]] = w[c]
                    img.add(tuple(wp))
                if img == K:
                    aut += 1
        print('    grid-type automorphisms (S_5 x S_3):', aut, '/ 720')


if __name__ == '__main__':
    main()
