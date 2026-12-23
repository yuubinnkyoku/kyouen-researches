"""W(E8) rationality: random-sampling probe (no obstruction found; open) (K3013).

W(E8) has order 696,729,600 - far beyond the exhaustive method used for W(E7).
This script samples random elements g of W(E8) as words in the 8 simple
reflections (in the 8-dimensional reflection representation over Q), determines
their order from the action on the 240 roots, and for every m coprime to |g|
compares the characteristic polynomial of g with that of g^m (via the power
sums trace(g^k), k=1..8; Newton's identities determine the char poly).

If some g, m had different char polys, g^m could not be conjugate to g and
W(E8) would be non-rational.  In 100 random samples (seed 42) no such
obstruction occurs: all coprime powers of every sampled element have the same
characteristic polynomial.  This is evidence (not proof) for rationality;
W(E8) remains undetermined.

Writes output/e8_sampling_probe.json.
"""
import json
import os
import random
from fractions import Fraction as Fr
from itertools import combinations, product
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def main():
    R = set()
    for i, j in combinations(range(8), 2):
        for si in (1, -1):
            for sj in (1, -1):
                v = [0] * 8
                v[i] = si
                v[j] = sj
                R.add(tuple(v))
                R.add(tuple(-x for x in v))
    for signs in product((1, -1), repeat=8):
        if sum(1 for s in signs if s == -1) % 2 == 0:
            v = tuple(Fr(s, 2) for s in signs)
            R.add(v)
            R.add(tuple(-x for x in v))
    R = list(R)

    def dot(a, b):
        return sum(x * y for x, y in zip(a, b))

    S = [
        tuple([Fr(1, 2)] + [Fr(-1, 2)] * 6 + [Fr(1, 2)]),
        tuple([Fr(1), Fr(1)] + [Fr(0)] * 6),
        tuple([Fr(-1), Fr(1)] + [Fr(0)] * 6),
        tuple([Fr(0), Fr(-1), Fr(1)] + [Fr(0)] * 5),
        tuple([Fr(0)] * 2 + [Fr(-1), Fr(1)] + [Fr(0)] * 4),
        tuple([Fr(0)] * 3 + [Fr(-1), Fr(1)] + [Fr(0)] * 3),
        tuple([Fr(0)] * 4 + [Fr(-1), Fr(1)] + [Fr(0)] * 2),
        tuple([Fr(0)] * 5 + [Fr(-1), Fr(1)] + [Fr(0)]),
    ]

    def mrefl(r):
        rr = dot(r, r)
        return tuple(tuple((Fr(1) if i == j else Fr(0)) - 2 * r[i] * r[j] / rr
                           for j in range(8)) for i in range(8))

    GM = [mrefl(r) for r in S]

    def mm(A, B):
        return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(8))
                           for j in range(8)) for i in range(8))

    I = tuple(tuple(Fr(1) if i == j else Fr(0) for j in range(8))
              for i in range(8))
    ridx = {r: i for i, r in enumerate(R)}
    GP = []
    for M in GM:
        GP.append(tuple(ridx[tuple(sum(M[i][j] * r[j] for j in range(8))
                                   for i in range(8))] for r in R))

    def pcomp(p, q):
        return tuple(p[q[i]] for i in range(len(p)))

    PI = tuple(range(len(R)))

    def porder(p):
        vis = bytearray(len(p))
        o = 1
        for i in range(len(p)):
            if not vis[i]:
                j, l = i, 0
                while not vis[j]:
                    vis[j] = 1
                    j = p[j]
                    l += 1
                o = o * l // gcd(o, l)
        return o

    def matpow(A, k):
        res, base = I, A
        while k:
            if k & 1:
                res = mm(res, base)
            base = mm(base, base)
            k >>= 1
        return res

    def trace(A):
        return sum(A[i][i] for i in range(8))

    def power_sums(M):
        out = []
        P = M
        for _ in range(8):
            out.append(trace(P))
            P = mm(P, M)
        return out

    random.seed(42)
    lengths = [3, 4, 5, 6, 8, 10, 12, 15, 18]
    samples = []
    witness = None
    for trial in range(100):
        length = random.choice(lengths)
        idxs = [random.randrange(8) for _ in range(length)]
        M, P = I, PI
        for k in idxs:
            M = mm(M, GM[k])
            P = pcomp(P, GP[k])
        n = porder(P)
        ps = power_sums(M)
        ok = True
        for m in range(1, n):
            if gcd(m, n) != 1:
                continue
            PSm = power_sums(matpow(M, m))
            if PSm != ps:
                witness = {"trial": trial, "order": n, "m": m}
                ok = False
                break
        samples.append({"trial": trial, "length": length, "order": n,
                        "witness": not ok})
        if witness:
            break

    orders = sorted(set(s["order"] for s in samples))
    checks = {
        "n_samples_100": len(samples) == 100,
        "no_witness_found": witness is None,
    }
    out = {
        "group": "W(E8)",
        "order": 696729600,
        "n_samples": len(samples),
        "seed": 42,
        "witness": witness,
        "orders_seen": orders,
        "no_obstruction_found": witness is None,
        "samples": samples,
        "checks": checks,
        "note": "Sampling only: no char-poly obstruction among 100 random elements; "
                "W(E8) rationality remains undetermined.",
    }
    with open(os.path.join(OUT, "e8_sampling_probe.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("samples", len(samples), "orders", orders, "witness", witness)
    print("checks all true:", all(checks.values()))


if __name__ == "__main__":
    main()
