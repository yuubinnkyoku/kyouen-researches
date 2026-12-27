#!/usr/bin/env python3
"""Exact ranks over Q(zeta_7) for the size-4 character matrices.

The worker's modular rank checks only prove rank >= 4 in the D-direction
cases.  Here arithmetic is in Z[zeta_7] (coefficient vectors in the basis
1,zeta,...,zeta^5, with zeta^6=-(1+...+zeta^5)) and elimination is
division-free, so ranks are unconditional over Q(zeta_7).
"""
from __future__ import annotations
import itertools
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
P = 7

def zadd(a, b):
    return tuple(x + y for x, y in zip(a, b))

def zsub(a, b):
    return tuple(x - y for x, y in zip(a, b))

def zmul(a, b):
    # Embed in Z[x]/(x^7-1); then reduce x^6 = -(1+x+...+x^5).
    r = [0] * 7
    for i in range(6):
        ai = a[i]
        if ai:
            for j in range(6):
                bj = b[j]
                if bj:
                    r[(i + j) % 7] += ai * bj
    c6 = r[6]
    return tuple(r[i] - c6 for i in range(6))

ZERO = (0, 0, 0, 0, 0, 0)
ONE = (1, 0, 0, 0, 0, 0)

def zpow_zeta(k):
    k %= 7
    if k < 6:
        return tuple(1 if i == k else 0 for i in range(6))
    return (-1,) * 6

assert zmul(zpow_zeta(5), zpow_zeta(1)) == zpow_zeta(6)
assert zmul(zpow_zeta(6), zpow_zeta(1)) == ONE
assert zmul(zpow_zeta(6), zpow_zeta(6)) == zpow_zeta(5)
assert all(zmul(zpow_zeta(k), zpow_zeta(7 - k)) == ONE for k in range(1, 7))

# Field F49 = F7[w]/(w^2-3), fresh minimal implementation for exponents.
def fmul(x, y):
    a, b = x
    c, d = y
    return ((a * c + 3 * b * d) % P, (a * d + b * c) % P)

def fpow(x, e):
    r = (1, 0)
    for _ in range(e):
        r = fmul(r, x)
    return r

def tr(x):
    return (2 * x[0]) % P

FN = [(a, b) for a in range(P) for b in range(P) if (a, b) != (0, 0)]
mu8 = sorted({fpow(x, 6) for x in FN})

def matrix(c, S):
    cols = [[ONE for _ in mu8]]
    for s in sorted(S):
        col = []
        for u in mu8:
            exponent = tr(fmul(c, fmul((s, 0), u)))
            col.append(zpow_zeta(exponent))
        cols.append(col)
    return [[cols[j][i] for j in range(len(cols))] for i in range(len(mu8))]

def rank_cyclotomic(M):
    """Division-free Gaussian elimination over Q(zeta_7)."""
    A = [row[:] for row in M]
    nrows, ncols = len(A), len(A[0])
    rank = 0
    for col in range(ncols):
        piv = None
        for r in range(rank, nrows):
            if A[r][col] != ZERO:
                piv = r
                break
        if piv is None:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        p = A[rank][col]
        for r in range(rank + 1, nrows):
            f = A[r][col]
            if f != ZERO:
                # row_r <- p*row_r - f*row_p ; valid invertible row op over K
                A[r] = [zsub(zmul(p, x), zmul(f, y)) for x, y in zip(A[r], A[rank])]
                assert A[r][col] == ZERO
        rank += 1
        if rank == nrows:
            break
    return rank

# Scaling c by lambda in F7* just relabels S -> lambda*S among 4-subsets,
# so one nonzero representative per projective direction suffices.
D = [1, 2, 5, 6]
I = [0, 3, 4, "inf"]
results = {"D": {}, "I": {}}
for m in D:
    c = (1, m)
    ranks = {}
    for S in itertools.combinations(range(1, P), 4):
        ranks[str(S)] = rank_cyclotomic(matrix(c, S))
    results["D"][str(m)] = ranks
for m in I:
    c = (0, 1) if m == "inf" else (1, m)
    ranks = {}
    for S in itertools.combinations(range(1, P), 4):
        ranks[str(S)] = rank_cyclotomic(matrix(c, S))
    results["I"][str(m)] = {k: v for k, v in ranks.items() if k == "(1, 2, 3, 4)"}

Dvals = sorted(set(v for ranks in results["D"].values() for v in ranks.values()))
Ivals_reps = sorted(set(v for ranks in results["I"].values() for v in ranks.values()))
assert Dvals == [4], Dvals
# Optional full I reps just to sanity check; record all if cheap.
results["I_all"] = {}
for m in I:
    c = (0, 1) if m == "inf" else (1, m)
    ranks = {}
    for S in itertools.combinations(range(1, P), 4):
        ranks[str(S)] = rank_cyclotomic(matrix(c, S))
    results["I_all"][str(m)] = ranks
Ivals = sorted(set(v for ranks in results["I_all"].values() for v in ranks.values()))
assert Ivals == [5], Ivals

out = {
    "field": "K=Q(zeta_7), basis 1,zeta,...,zeta^5; zeta^6=-(1+...+zeta^5)",
    "method": "exact integer arithmetic, division-free elimination over K",
    "D_representatives": D,
    "D_exact_rank_values": Dvals,
    "D_all_15_subsets_each_rep": results["D"],
    "I_exact_rank_values": Ivals,
    "I_all_15_subsets_each_rep": results["I_all"],
}
(HERE / "cyclotomic_rank_results.json").write_text(json.dumps(out, indent=1, sort_keys=True))
print("D exact ranks over Q(zeta7):", Dvals, "(4 reps x 15 subsets)")
print("I exact ranks over Q(zeta7):", Ivals, "(4 reps x 15 subsets)")
for m in D:
    print(" D m=", m, "table ranks", sorted(set(results["D"][str(m)].values())))
for m in I:
    key = str(m)
    print(" I m=", m, "table ranks", sorted(set(results["I_all"][key].values())))
