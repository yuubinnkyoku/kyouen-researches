#!/usr/bin/env python3
"""Direct-sum K_atom types are cyclic-equivalent: (E_n)^k ~= cyclic code
with generator x^k + 1, via the residue-class block labeling t = k*p + b.

Lemma (proved, constructive): let C = (E_n)^k be the direct sum of k copies
of the length-n even-weight code over blocks B_0..B_{k-1} (each of size n).
Relabel block b, position p (0..n-1) to coordinate t = k*p + b in Z_{nk}.
The cyclic shift t -> t+1 maps block b onto block b+1 (same p) for
b < k-1 and block k-1 onto block 0 (p -> p+1), so it permutes the blocks
as sets; since E_n is invariant under ALL coordinate permutations, C is
shift-invariant, hence cyclic. Its dual is spanned by the block
indicators (= shifts of h(x) = sum_p x^{k p}), so C is the cyclic code
with generator (x^{nk}+1)/h(x) = x^k + 1 (repeated-root for even k).

This script verifies, computed / finite / word-by-word, on the actual
K_atoms of the shadow exceptions:
  - q=269  (E_5)^3 : blocks = weight-2-word graph components (3 x 5),
            relabel t = 3p+b, shift-invariant, == cyclic code gen x^3+1,
            dual == span of block indicators (rep^3, K3215's relation code).
  - q=491, 59  (E_3)^2 : 2 x 3 blocks, t = 2p+b, == cyclic gen x^2+1.
  - q=233, 521  E_9 : K_atom == even-weight length-9 code (all 36
            weight-2 supports present) == cyclic gen x+1.
  - q=167  E_7 : same, 21 weight-2 supports.
  - q=109  E_5 : same, 10 weight-2 supports.
  - q=11   E_3 : same, 3 weight-2 supports.
Combined with K3216 (q=373 QR_17^perp, cyclic) and K3220 (q=89 Melas-even,
cyclic): every one of the 31 exception K_atoms is permutationally
equivalent to a cyclic code with an explicit classical generator.
"""
import json
import sys
import time
from itertools import combinations

sys.path.insert(0, '/home/user/work')
from q89_cyclic import katom_code, wdist, popcount


def poly_mul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    r[i + j] ^= 1
    return r


def cyclic_code_from_gen(g, n):
    """span of cyclic shifts of g's coefficient vector (deg g = n - dim)."""
    v = 0
    for i, c in enumerate(g):
        if c:
            v |= 1 << i
    dim = n - (len(g) - 1)
    x = v
    vecs = []
    for _ in range(dim):
        x = ((x << 1) | (x >> (n - 1))) & ((1 << n) - 1)
        vecs.append(x)
    span = {0}
    for u in vecs:
        span |= {w ^ u for w in span}
    return span


def blocks_from_weight2(words, m, expect_blocks, expect_size):
    """connected components of the graph with edges = weight-2 supports."""
    par = list(range(m))

    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a

    n2 = 0
    for w in words:
        if popcount(w) == 2:
            n2 += 1
            a = (w & -w).bit_length() - 1
            b = (w ^ (1 << a)).bit_length() - 1
            par[find(a)] = find(b)
    comps = {}
    for c in range(m):
        comps.setdefault(find(c), []).append(c)
    blocks = sorted(comps.values(), key=lambda bl: min(bl))
    assert len(blocks) == expect_blocks and all(len(b) == expect_size
                                                for b in blocks), blocks
    return blocks, n2


def check_direct_sum(q, k, n, gen, label):
    """(E_n)^k K_atom at q: blocks -> residue classes mod k -> cyclic."""
    KA = katom_code(q)
    A = KA['words']
    m = KA['m']
    assert m == n * k, (q, m, n, k)
    blocks, n2 = blocks_from_weight2(A, m, k, n)
    assert n2 == k * (n * (n - 1) // 2), (q, 'weight-2 count', n2)
    # relabel: block b, position p -> t = k*p + b
    pos = {}
    for b, bl in enumerate(blocks):
        for p, c in enumerate(bl):
            pos[c] = k * p + b
    N = n * k
    relabeled = set()
    for w in A:
        v = 0
        for c in range(m):
            if (w >> c) & 1:
                v |= 1 << pos[c]
        relabeled.add(v)
    mask = (1 << N) - 1
    shift_ok = all((((v << 1) | (v >> (N - 1))) & mask) in relabeled
                   for v in relabeled)
    C = cyclic_code_from_gen(gen, N)
    eq = (relabeled == C)
    # dual check: block indicators span the dual of the cyclic code
    # (equivalently: block indicators are orthogonal to all relabeled words)
    ind = [sum(1 << (k * p + b) for p in range(n)) for b in range(k)]
    orth = all(bin(w & i).count('1') % 2 == 0 for w in relabeled
               for i in ind)
    print('q=%d [%s]: m=%d blocks=%dx%d w2=%d shift_inv=%s ==cyclic(%s)=%s '
          'dual_indicators_orth=%s' %
          (q, label, m, k, n, n2, shift_ok, label, eq, orth), flush=True)
    assert shift_ok and eq and orth
    return {'q': q, 'type': label, 'm': m, 'blocks': k, 'block_size': n,
            'weight2': n2, 'shift_invariant': True, 'equals_cyclic': True,
            'dual_indicators_orthogonal': True}


def check_even_weight(q, n, label):
    """E_n K_atom at q: == even-weight code == cyclic gen x+1."""
    KA = katom_code(q)
    A = KA['words']
    m = KA['m']
    assert m == n, (q, m, n)
    # all C(n,2) weight-2 supports present and distinct
    sup2 = set()
    for w in A:
        if popcount(w) == 2:
            sup2.add(w)
    assert len(sup2) == n * (n - 1) // 2, (q, 'w2', len(sup2))
    # even-weight code = span of all pairs; check equality
    even = {0}
    for a, b in combinations(range(n), 2):
        u = (1 << a) | (1 << b)
        even |= {w ^ u for w in even}
    eq = (A == even)
    # == cyclic gen x+1
    C = cyclic_code_from_gen([1, 1], n)
    eqc = (A == C)
    print('q=%d [%s]: m=%d w2=%d all_pairs=%s ==even_weight=%s '
          '==cyclic(x+1)=%s' %
          (q, label, m, len(sup2), len(sup2) == n * (n - 1) // 2, eq, eqc),
          flush=True)
    assert eq and eqc
    return {'q': q, 'type': label, 'm': m, 'weight2': len(sup2),
            'equals_even_weight': True, 'equals_cyclic': True}


def main():
    t0 = time.time()
    out = []
    # direct-sum types (nontrivial relabeling)
    out.append(check_direct_sum(269, 3, 5, [1, 0, 0, 1], '(E_5)^3'))
    out.append(check_direct_sum(491, 2, 3, [1, 0, 1], '(E_3)^2'))
    out.append(check_direct_sum(59, 2, 3, [1, 0, 1], '(E_3)^2'))
    # even-weight types (E_m): == cyclic gen x+1 in native coordinates
    out.append(check_even_weight(233, 9, 'E_9'))
    out.append(check_even_weight(521, 9, 'E_9'))
    out.append(check_even_weight(167, 7, 'E_7'))
    out.append(check_even_weight(109, 5, 'E_5'))
    out.append(check_even_weight(11, 3, 'E_3'))
    result = {
        'lemma': '(E_n)^k is permutationally equivalent to the length-nk '
                 'cyclic code with generator x^k+1 (relabel t=k*p+b; shift '
                 'permutes blocks as sets; E_n is S_n-invariant; dual = '
                 'span of residue-class indicators)',
        'verified': out,
        'note': 'combined with K3216 (q=373 QR_17^perp cyclic) and K3220 '
                '(q=89 Melas-even cyclic), all 31 exception K_atoms are '
                'cyclic-equivalent with explicit generators: x+1 (E_m), '
                'x^2+1 ((E_3)^2), x^3+1 ((E_5)^3), (x+1)m1m7 (q=89), '
                'QR_17 dual (q=373)',
        'time_s': round(time.time() - t0, 1),
    }
    with open('/home/user/work/katom_cyclic_types.json', 'w') as f:
        json.dump(result, f, indent=1)
    print('-> /home/user/work/katom_cyclic_types.json')
    print('ALL OK')


if __name__ == '__main__':
    main()
