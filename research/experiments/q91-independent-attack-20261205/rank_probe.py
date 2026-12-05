"""rank_probe.py -- the linear relaxations of the 3-ovoid conditions.

The 400x400 point-line incidence matrix A of W(3,7) has rank 225 over F_7 and over F_2,
so {x : A x = 3*1} is a 175-dimensional affine subspace over either field (and over Q,
where A A^T = 8I + M and M is the srg(400,56,6,8) point graph with eigenvalues
56, 6, -8 of multiplicities 1, 224, 175 -- so ker A has dimension 175).
Hence the fractional point x = (3/8)*1 satisfies all 400 line equations, no purely linear
argument can decide Q9.1, and an LP-based infeasibility certificate cannot exist.

Usage: python rank_probe.py
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
Q = 7


def main():
    geo = json.load(open(os.path.join(HERE, "data", "w3_7.json")))
    lines = [tuple(l) for l in geo["lines"]]
    n, nl = 400, len(lines)
    rows = [0] * n
    for li, L in enumerate(lines):
        for p in L:
            rows[p] |= 1 << li

    def rank2(rs):
        piv, r = {}, 0
        for x in rs:
            while x:
                h = x.bit_length() - 1
                if h in piv:
                    x ^= piv[h]
                else:
                    piv[h] = x
                    r += 1
                    break
        return r

    print("F2 rank:", rank2(rows), "-> affine solution dim", nl - rank2(rows))

    # rank over F_7 by Gaussian elimination
    import numpy as np
    B = np.zeros((n, nl), dtype=np.int64)
    for p in range(n):
        for li in range(nl):
            if rows[p] >> li & 1:
                B[p, li] = 1
    r = 0
    for col in range(nl):
        piv = None
        for i in range(r, n):
            if B[i, col] % Q:
                piv = i
                break
        if piv is None:
            continue
        B[[r, piv]] = B[[piv, r]]
        inv = pow(int(B[r, col]), Q - 2, Q)
        B[r] = (B[r] * inv) % Q
        for i in range(n):
            if i != r and B[i, col] % Q:
                B[i] = (B[i] - B[i, col] * B[r]) % Q
        r += 1
    print("F7 rank:", r, "-> kernel dim", nl - r)
    print("fractional 3-ovoid 3/8*1 has all line sums", 8 * 3 / 8, "= 3 -> LP feasible")


if __name__ == "__main__":
    main()
