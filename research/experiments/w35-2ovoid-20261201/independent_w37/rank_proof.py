"""Exact rank/corank certificate for the W(3,7) point-line incidence matrix.

Goal: rank_Q(N) = 225, i.e. dim_Q ker(N^T) = 175 (N = point x line incidence).

  * Lower bound: rank over F_p is a lower bound for rank over Q  ->  rank_Q >= 225.
  * Upper bound: exhibit 175 linearly independent vectors in ker_Q(N^T), i.e. 175
    +/-1-vectors with every line sum 0 (one 4-ovoid), together with their images
    under Sp(4,7) transvections tau_a(x) = x + B(x,a) a  (tau_a preserves B, so it
    permutes points and lines of W(3,7) and maps solutions to solutions).
    The F_p-rank of that integer vector set is a lower bound for its Q-rank.

Both bounds together give rank_Q = 225 exactly.  Incremental echelon basis mod p.

usage: python rank_proof.py
"""
import itertools
import json
import os
import sys

import numpy as np

Q = 7
HERE = os.path.dirname(os.path.abspath(__file__))
P = 2147483647
TARGET = 175


def canon(v):
    for c in v:
        c %= Q
        if c:
            inv = pow(c, -1, Q)
            return tuple((x * inv) % Q for x in v)
    return None


def Bform(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def build():
    points = sorted({c for c in (canon(v) for v in itertools.product(range(Q), repeat=4))
                     if c is not None})
    idx = {p: i for i, p in enumerate(points)}
    spans = set()
    for i, j in itertools.combinations(range(len(points)), 2):
        if Bform(points[i], points[j]) == 0:
            u, v = points[i], points[j]
            spans.add(frozenset(idx[canon(tuple((a * u[k] + b * v[k]) % Q for k in range(4)))]
                                for a in range(Q) for b in range(Q) if (a, b) != (0, 0)))
    lines = sorted(sorted(s) for s in spans)
    return points, idx, lines


def rank_mod_p(A, p=P):
    A = np.asarray(A, dtype=np.int64) % p
    A = A.copy()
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
        f = A[:, c].copy()
        f[r] = 0
        keep = np.nonzero(f)[0]
        if keep.size:
            A[keep] = (A[keep] - np.outer(f[keep], A[r])) % p
        r += 1
    return r


class Span:
    """Incremental echelon basis of integer vectors over F_p."""

    def __init__(self, n, p=P):
        self.n = n
        self.p = p
        self.rows = {}          # pivot column -> reduced vector (numpy int64, mod p)
        self.dim = 0

    def add(self, v):
        # stored rows are echelon (first nonzero entry == its pivot, normalised);
        # reduce in INCREASING pivot order so cleared pivots stay cleared.
        v = np.asarray(v, dtype=np.int64) % self.p
        for piv in sorted(self.rows):
            c = v[piv]
            if c:
                v = (v - c * self.rows[piv]) % self.p
        nz = np.nonzero(v)[0]
        if nz.size == 0:
            return False
        piv = int(nz[0])
        v = (v * pow(int(v[piv]), -1, self.p)) % self.p
        self.rows[piv] = v
        self.dim += 1
        return True


def transvection_perm(points, idx, a):
    perm = [0] * len(points)
    for i, x in enumerate(points):
        y = tuple((x[k] + Bform(x, a) * a[k]) % Q for k in range(4))
        perm[i] = idx[canon(y)]
    assert len(set(perm)) == len(points)
    return perm


def main():
    points, idx, lines = build()
    n = len(points)
    N = np.zeros((n, len(lines)), dtype=np.int64)
    for j, L in enumerate(lines):
        for p in L:
            N[p, j] = 1
    rN = rank_mod_p(N)
    print("rank mod %d of incidence matrix N     = %d" % (P, rN))
    rNt = rank_mod_p(N.T)
    print("rank mod %d of incidence matrix N^T   = %d" % (P, rNt))
    assert rN == rNt

    seeds = []
    for f in ("sol_1.txt", "sol_2.txt", "sol_3.txt", "sol_9.txt"):
        path = os.path.join(HERE, f)
        if os.path.exists(path):
            v = [int(t) for t in open(path).read().split()]
            assert len(v) == n
            assert all(sum(v[p] for p in L) == 4 for L in lines), f
            seeds.append(np.array([2 * t - 1 for t in v], dtype=np.int64))
    print("using %d verified seeds (z in {+1,-1}^400 with every line sum 0)" % len(seeds))

    perms = [transvection_perm(points, idx, a) for a in points]
    print("built", len(perms), "transvections")

    sp = Span(n)
    for s in seeds:
        sp.add(s)
    print("dim in ker so far:", sp.dim)

    # apply group elements (products of 1..4 transvections) to the seeds
    rs = np.random.RandomState(12345)
    gens = list(range(len(perms)))
    rounds = 0
    while sp.dim < TARGET and rounds < 40:
        rounds += 1
        for _ in range(1500):
            k = 1 + int(rs.randint(4))
            perm = np.arange(n)
            for _ in range(k):
                g = perms[gens[int(rs.randint(len(gens)))]]
                perm = perm[np.array(g)]      # compose permutations
            for s in seeds:
                w = np.zeros(n, dtype=np.int64)
                w[perm] = s
                sp.add(w)
            if sp.dim >= TARGET:
                break
        print("  after round %2d: dim ker (found) = %d" % (rounds, sp.dim), flush=True)

    out = {
        "prime": P,
        "rank_mod_p_incidence": int(rN),
        "ker_dim_proved": int(sp.dim),
        "rank_Q_lower_bound": int(rN),
        "rank_Q_upper_bound": int(n - sp.dim),
        "rank_A": int(n - sp.dim) if sp.dim >= TARGET else None,
        "corank": int(sp.dim) if sp.dim >= TARGET else None,
        "exact": bool(sp.dim >= TARGET and (n - sp.dim) == rN),
    }
    print(json.dumps(out, indent=2))
    with open(os.path.join(HERE, "rank_proof.json"), "w") as f:
        json.dump(out, f, indent=2)


if __name__ == "__main__":
    main()
