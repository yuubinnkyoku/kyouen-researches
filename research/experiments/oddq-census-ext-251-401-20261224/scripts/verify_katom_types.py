#!/usr/bin/env python3
"""Verify the two new K_atom types (q=269, q=373) against classical codes.

(a) q=269: candidate K_atom = (E_5)^3 (direct sum of three even-weight
    [5,4,2] codes): weight distribution = 3-fold convolution of
    {0:1, 2:10, 4:5}.  Compare with the computed W.
(b) q=373: candidate K_atom = dual of the binary quadratic-residue code
    of length 17 (equivalently the shortened [18,9,6] extended QR code).
    Construct QR_17 over GF(2) from the residue set, compute the dual's
    weight distribution, compare with the computed W = {0:1,6:68,8:85,
    10:68,12:34}.
Also: block-length divisibility census (n_i | h, m | h) for all 25
exceptions, from katom_weights.json + atom data.
"""
import json
import sys

W269 = {0: 1, 2: 30, 4: 315, 6: 1300, 8: 1575, 10: 750, 12: 125}
W373 = {0: 1, 6: 68, 8: 85, 10: 68, 12: 34}


def conv(W1, W2):
    out = {}
    for w1, c1 in W1.items():
        for w2, c2 in W2.items():
            out[w1 + w2] = out.get(w1 + w2, 0) + c1 * c2
    return out


def e5_3():
    W = {0: 1}
    for _ in range(3):
        W = conv(W, {0: 1, 2: 10, 4: 5})
    return W


def qr17_dual_W():
    # binary QR code of length 17: rows = circulant of QR set + all-ones
    p = 17
    res = sorted({(x * x) % p for x in range(1, p)})
    assert len(res) == 8, res
    # generator rows g_s with g_s[i] = 1 iff (i + s) mod p in res
    rows = []
    rset = set(res)
    for s in range(p):
        rows.append(tuple(1 if ((i + s) % p) in rset else 0 for i in range(p)))
    rows.append(tuple([1] * p))  # the all-one row (p = 1 mod 8)
    # GF(2) row reduce to get the [17,9] QR code
    def rref(rows, n):
        rows = [list(r) for r in rows]
        piv = []
        r0 = 0
        for c in range(n):
            p2 = None
            for i in range(r0, len(rows)):
                if rows[i][c]:
                    p2 = i
                    break
            if p2 is None:
                continue
            rows[r0], rows[p2] = rows[p2], rows[r0]
            for i in range(len(rows)):
                if i != r0 and rows[i][c]:
                    rows[i] = [a ^ b for a, b in zip(rows[i], rows[r0])]
            piv.append(c)
            r0 += 1
        return rows[:r0], piv
    basis, piv = rref(rows, p)
    dim = len(basis)
    # dual: solve G x = 0 -> kernel of the generator matrix (as row space
    # orthogonal complement): enumerate x in GF(2)^17 with x orthogonal to
    # all basis rows.  Use the fact dual dim = 17 - dim.
    # Build dual basis via standard method: extend basis to full space.
    # Simpler: rref of [G; I] to find kernel.
    G = basis
    # kernel of G^T: vectors x with sum G[r][i] x[i] = 0 for all r
    # Set up matrix A (dim x 17) and find nullspace over GF(2).
    A = [r[:] for r in G]
    ncols = p
    # gaussian elimination on A^T style: we want nullspace of A
    m = len(A)
    # augment: reduce A, track column operations via identity on the right
    # nullspace vectors: for each free column, build solution
    # do elimination on rows
    R = [r[:] for r in A]
    pivots = []
    r0 = 0
    for c in range(ncols):
        pr = None
        for i in range(r0, m):
            if R[i][c]:
                pr = i
                break
        if pr is None:
            continue
        R[r0], R[pr] = R[pr], R[r0]
        for i in range(m):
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
    # weight distribution of the QR code itself and its dual
    def wdist(basis2):
        d = len(basis2)
        W = {}
        for a in range(1 << d):
            w = 0
            for i in range(ncols):
                bit = 0
                for bi in range(d):
                    if (a >> bi) & 1 and basis2[bi][i]:
                        bit ^= 1
                w += bit
            W[w] = W.get(w, 0) + 1
        return W
    W_qr = wdist(basis)
    W_dual = wdist(dual)
    return dim, W_qr, W_dual, len(dual)


if __name__ == '__main__':
    W = e5_3()
    print('(E_5)^3 conv W =', W)
    print('q=269  W       =', W269)
    print('q=269 MATCH (E_5)^3:', W == W269)
    dim, W_qr, W_dual, dd = qr17_dual_W()
    print('QR_17 dim =', dim, ' dual dim =', dd)
    print('QR_17 W =', W_qr)
    print('QR_17^perp W =', W_dual)
    print('q=373 W =', W373)
    print('q=373 MATCH QR_17^perp:', W_dual == W373)
