#!/usr/bin/env python3
"""Relation-code verification for the new K_atom types.

The dual code K_atom^perp = { x in GF(2)^m : sum_{A: x_A=1} c(A) = 0 },
i.e. subsets of atoms whose patterns XOR to zero (computed from the
actual kernel patterns, no weight-distribution assumption).

Expected (classical identifications):
  q=269  (E_5)^3  -> dual = rep^3:  W = {0:1, 5:3, 10:3, 15:1}
                     and the three weight-5 words are DISJOINT supports
  q=373  QR_17^p  -> dual = QR_17:  W = {0:1, 5:34, 6:68, 7:68, 8:85,
                     9:85, 10:68, 11:68, 12:34, 17:1}
"""
import sys

sys.path.insert(0, '/home/user/work')
from light_cprime import extract_light
from atom_structure import build_E, gf2_kernel


def relation_code(q):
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
    # dual code: x with sum x_A c(A) = 0.  Solve via rref on pattern matrix.
    # columns = atoms, rows = pattern coordinates (dim rows x m cols)
    A = [[nz[A][i] for A in range(m)] for i in range(dim)]
    ncols = m
    R = [r[:] for r in A]
    pivots = []
    r0 = 0
    for c in range(ncols):
        pr = None
        for i in range(r0, len(R)):
            if R[i][c]:
                pr = i
                break
        if pr is None:
            continue
        R[r0], R[pr] = R[pr], R[r0]
        for i in range(len(R)):
            if i != r0 and R[i][c]:
                R[i] = [a ^ b for a, b in zip(R[i], R[r0])]
        pivots.append(c)
        r0 += 1
    free = [c for c in range(ncols) if c not in pivots]
    dual = []
    for f in free:
        x = [0] * ncols
        x[f] = 1
        for ridx, c in enumerate(pivots):
            if R[ridx][f]:
                x[c] = 1
        dual.append(x)
    W = {}
    for a in range(1 << len(dual)):
        w = 0
        for i in range(ncols):
            bit = 0
            for bi, dv in enumerate(dual):
                if (a >> bi) & 1 and dv[i]:
                    bit ^= 1
            w += bit
        W[w] = W.get(w, 0) + 1
    return dim, m, len(dual), W, dual


if __name__ == '__main__':
    for q, expect, name in [
        (269, {0: 1, 5: 3, 10: 3, 15: 1}, 'rep^3 (dual of (E_5)^3)'),
        (373, {0: 1, 5: 34, 6: 68, 7: 68, 8: 85, 9: 85, 10: 68, 11: 68,
               12: 34, 17: 1}, 'QR_17'),
    ]:
        dim, m, dd, W, dual = relation_code(q)
        ok = (W == expect)
        print('q=%d: dim=%d m=%d dual_dim=%d' % (q, dim, m, dd))
        print('  relation-code W =', dict(sorted(W.items())))
        print('  expected (%s) = %s  MATCH: %s' % (name, expect, ok))
        if q == 269 and ok:
            w5 = [v for v in dual if sum(v) == 5]
            # closure: all weight-5 dual words
            allw5 = []
            for a in range(1 << len(dual)):
                x = [0] * m
                for bi, dv in enumerate(dual):
                    if (a >> bi) & 1:
                        x = [p ^ q2 for p, q2 in zip(x, dv)]
                if sum(x) == 5:
                    allw5.append(tuple(x))
            sup = [set(i for i, v in enumerate(x) if v) for x in allw5]
            disjoint = (len(sup) == 3 and
                        len(sup[0] | sup[1] | sup[2]) == 15 and
                        all(len(sup[i] & sup[j]) == 0 for i in range(3)
                            for j in range(i)))
            print('  weight-5 words: 3 disjoint 5-blocks partitioning '
                  'the 15 atoms:', disjoint)
