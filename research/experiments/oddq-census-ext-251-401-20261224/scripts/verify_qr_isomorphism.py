#!/usr/bin/env python3
"""Constructive isomorphism test: is the q=373 relation code R (dim 9,
length 17) isomorphic to the binary quadratic-residue code QR_17?

R ≅ QR_17  iff  Aut(R) contains a 17-cycle (QR_17 is cyclic, so its
translation x->x+1 is an automorphism; conjugating gives a 17-cycle in
Aut(R); conversely a 17-cycle in Aut(R) makes R cyclic after relabeling,
and the only [17,9] cyclic codes are the two QR-defining-set codes,
which are equivalent via the multiplier x->a x, a a non-residue).

Any code automorphism preserves the co-degree graph G3 of the weight-5
words (pairs of points contained in exactly 3 weight-5 words), so we
search 17-cycles inside Aut(G3) via orbit backtracking with G3-pair
pruning, then test each candidate on the full code R.

If a 17-cycle sigma is found, we relabel, make R cyclic, and search a
multiplier x -> a x mapping R_cyclic onto QR_17 (constructed
independently from the residue set {1,2,4,8,9,13,15,16} + all-ones).
"""
import sys

sys.path.insert(0, '/home/user/work')
from light_cprime import extract_light
from atom_structure import build_E, gf2_kernel
from verify_relation_code import relation_code


def all_words(basis, n):
    out = set()
    for a in range(1 << len(basis)):
        w = tuple(sum(((a >> bi) & 1) * basis[bi][i] for bi in range(len(basis))) % 2
                  for i in range(n))
        out.add(w)
    return out


def main():
    dim, m, dd, W, dual = relation_code(373)
    print('q=373: dim=%d m=%d relation-dim=%d' % (dim, m, dd))
    assert m == 17 and dd == 9
    n = 17
    # all codewords of R
    R = all_words(dual, n)
    assert len(R) == 512
    # weight-5 supports
    w5 = [tuple(i for i in range(n) if c[i]) for c in R
          if sum(c) == 5]
    print('weight-5 words:', len(w5))
    # co-degree matrix
    co = [[0] * n for _ in range(n)]
    for sup in w5:
        for ii in range(len(sup)):
            for jj in range(ii + 1, len(sup)):
                i, j = sup[ii], sup[jj]
                co[i][j] += 1
                co[j][i] += 1
    degs = sorted(set(co[i][j] for i in range(n) for j in range(i + 1, n)))
    print('co-degree values:', {v: sum(1 for i in range(n) for j in range(i+1, n)
                                       if co[i][j] == v) for v in degs})
    G3 = [[bool(co[i][j] == 3) if i != j else False for j in range(n)]
          for i in range(n)]
    # adjacency as bitmasks
    adj = [sum(1 << j for j in range(n) if G3[i][j]) for i in range(n)]
    print('G3 degrees:', sorted(bin(a).count('1') for a in adj))

    # orbit backtracking for a 17-cycle sigma with sigma in Aut(G3):
    # orbit = [v0, sigma(v0), sigma^2(v0), ...]
    # constraint: (v_i, v_j) in G3 <=> (v_{i+1}, v_{j+1}) in G3
    # checkable whenever i+1, j+1 are within the current prefix.
    used = [False] * n
    orbit = []

    def pairs_ok(prefix, x):
        # adding x as sigma^k(v0) where k = len(prefix);
        # new checkable pairs: (v_i, v_{k-1}) has image (v_{i+1}, x)
        k = len(prefix)
        for i in range(k - 1):
            if G3[prefix[i]][prefix[k - 1]] != G3[prefix[i + 1]][x]:
                return False
        return True

    found = []

    def dfs():
        if len(orbit) == n:
            # close the cycle: sigma(v_16) = v_0; check remaining pairs
            ok = True
            for i in range(n):
                for j in range(i + 1, n):
                    a, b = orbit[i], orbit[j]
                    ia, ib = orbit[(i + 1) % n], orbit[(j + 1) % n]
                    if G3[a][b] != G3[ia][ib]:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                found.append(list(orbit))
            return
        for x in range(n):
            if used[x]:
                continue
            if len(orbit) > 0 and not pairs_ok(orbit, x):
                continue
            used[x] = True
            orbit.append(x)
            dfs()
            orbit.pop()
            used[x] = False
            if len(found) >= 4:
                return

    # fix v0 = 0 WLOG (sigma conjugated by any relabeling still 17-cycle;
    # but we need the actual sigma on these labels, so try all starts)
    for start in range(n):
        used[start] = True
        orbit.append(start)
        dfs()
        orbit.pop()
        used[start] = False
        if found:
            break
    print('17-cycles in Aut(G3) preserving check (found %d):' % len(found))
    if not found:
        print('NONE -> R is not cyclic; R is NOT isomorphic to QR_17'
              ' (weight distribution match is coincidental at the'
              ' automorphism level)')
        return
    sigma = found[0]
    print('sigma orbit:', sigma)
    # sigma as permutation: sigma[sigma[k]] = sigma[k+1]
    perm = [0] * n
    for k in range(n):
        perm[sigma[k]] = sigma[(k + 1) % n]
    # test on full code R
    def permute_word(c, p):
        return tuple(c[p[i]] for i in range(n))
    stable = all(permute_word(c, perm) in R for c in R)
    print('sigma(R) == R:', stable)
    if not stable:
        print('G3-preserving 17-cycle is not a code automorphism;'
              ' continue search would be needed')
        return
    # relabel: point sigma[k] -> k  => sigma becomes x -> x+1
    relabel = {sigma[k]: k for k in range(n)}
    Rcyc = {tuple(c[sigma[k]] for k in range(n)) for c in R}
    # verify cyclic: shift-invariant
    def shift(c):
        return tuple(c[(i - 1) % n] for i in range(n))
    is_cyclic = all(shift(c) in Rcyc for c in Rcyc)
    print('R relabeled is cyclic:', is_cyclic)
    # construct QR_17 and the NQR variant
    p = 17
    rset = {1, 2, 4, 8, 9, 13, 15, 16}
    nset = {x for x in range(1, 17)} - rset
    def build_code(S):
        rows = [tuple(1 if ((i + s) % p) in S else 0 for i in range(p))
                for s in range(p)] + [tuple([1] * p)]
        # rref
        Rm = [list(r) for r in rows]
        piv = []
        r0 = 0
        for c in range(p):
            pr = None
            for i in range(r0, len(Rm)):
                if Rm[i][c]:
                    pr = i
                    break
            if pr is None:
                continue
            Rm[r0], Rm[pr] = Rm[pr], Rm[r0]
            for i in range(len(Rm)):
                if i != r0 and Rm[i][c]:
                    Rm[i] = [a ^ b for a, b in zip(Rm[i], Rm[r0])]
            piv.append(c)
            r0 += 1
        return r0, Rm[:r0]
    d1, B1 = build_code(rset)
    d2, B2 = build_code(nset)
    QR = all_words(B1, n)
    NQR = all_words(B2, n)
    print('QR_17 size:', len(QR), ' NQR_17 size:', len(NQR))
    print('R_cyclic == QR_17:', Rcyc == QR)
    print('R_cyclic == NQR_17:', Rcyc == NQR)
    # try multipliers
    for a in range(1, 17):
        Rm_ = {tuple(c[(a * i) % p] for i in range(p)) for c in Rcyc}
        if Rm_ == QR:
            print('MULTIPLIER FOUND: x -> %d x maps R_cyclic onto QR_17'
                  ' -> R is isomorphic to QR_17 (constructive)' % a)
            break
    else:
        print('no multiplier found (unexpected)')


if __name__ == '__main__':
    main()
