"""Rank scan of the point-line incidence matrix N of W(3,7) modulo primes.

N is 400x400 with eight ones in each row and column.  Its rational rank is 225
(<= 225 because N N^T = A_W + 8 I and A_W has eigenvalue -8 with multiplicity
175; >= 225 because the ranks below reach 225).  The Smith normal form of N is
therefore  diag(d_1..d_225, 0..0)  and the primes p with rank_{F_p} N < 225 are
exactly the primes dividing some invariant factor.  Those are the only primes at
which the lattice  im(N^T)  can fail to be p-saturated, i.e. the only primes at
which "m*1 in im(N^T) over Z_p" can be strictly stronger than the mod p test.
"""

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SIB = os.path.normpath(os.path.join(HERE, "..", "w37-line-side-factor-dictionary-20261205"))
sys.path.insert(0, SIB)

from geom import Geometry  # noqa: E402


def incidence():
    geo = Geometry()
    pts, lns = geo.points, geo.lines
    assert len(pts) == 400 and len(lns) == 400
    N = np.zeros((400, 400), dtype=np.int64)
    for lid, L in enumerate(lns):
        for x in L:
            N[x, lid] = 1
    assert N.sum() == 400 * 8
    assert (N.sum(axis=0) == 8).all() and (N.sum(axis=1) == 8).all()
    return N


def rank_mod_p(A, p):
    A = (A % p).copy()
    rows, cols = A.shape
    r = 0
    for c in range(cols):
        if r >= rows:
            break
        nz = np.nonzero(A[r:, c])[0]
        if nz.size == 0:
            continue
        piv = r + int(nz[0])
        if piv != r:
            A[[r, piv]] = A[[piv, r]]
        A[r] = (A[r] * pow(int(A[r, c]), -1, p)) % p
        below = A[r + 1:, c].copy()
        idx = np.nonzero(below)[0]
        if idx.size:
            A[r + 1 + idx] = (A[r + 1 + idx] - np.outer(below[idx], A[r])) % p
        r += 1
    return r


def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return [i for i in range(n + 1) if sieve[i]]


def main():
    N = incidence()
    out = {"n": 400, "rational_rank": 225, "primes": {}}
    drops = []
    for p in primes_upto(300):
        r = rank_mod_p(N, p)
        out["primes"][str(p)] = r
        if r != 225:
            drops.append((p, r))
        print("p=%3d rank=%d %s" % (p, r, "" if r == 225 else "<-- DROP"))
    out["drop_primes"] = drops
    print("drops:", drops)
    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    with open(os.path.join(HERE, "output", "rank_scan.json"), "w", newline="\n") as f:
        json.dump(out, f, indent=1, sort_keys=True)
        f.write("\n")


if __name__ == "__main__":
    main()
