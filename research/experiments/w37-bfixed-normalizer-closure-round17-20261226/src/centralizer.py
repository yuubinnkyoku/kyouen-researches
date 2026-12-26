#!/usr/bin/env python3
"""Find symplectic centralizer / normalizer of the pseudo-involution B.

Solves M B = s B M (s=+1 commuting, s=-1 anti-commuting) over F7, then samples
random matrices in the solution space and keeps the symplectic ones
(M^T J M = J).  Pure Python, fast (centralizer algebra is 8-dimensional).
"""
from __future__ import annotations
import itertools
import json
import random
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
OUT = HERE / "out"
P = 7
B = [0, 0, 6, 0, 0, 0, 0, 6, 1, 0, 0, 0, 0, 1, 0, 0]
J = [[0, 0, 1, 0], [0, 0, 0, 1], [6, 0, 0, 0], [0, 6, 0, 0]]


def mm(A, Bm):
    return [[sum(A[i][k] * Bm[k][j] for k in range(4)) % P for j in range(4)] for i in range(4)]


def flat(A):
    return [A[i][j] for i in range(4) for j in range(4)]


def mat(v):
    return [[v[4 * i + j] for j in range(4)] for i in range(4)]


def nullspace(rows, n):
    """Basis of nullspace over F_p (rows are lists length n)."""
    A = [r[:] for r in rows]
    pivcols = []
    r = 0
    for c in range(n):
        piv = next((i for i in range(r, len(A)) if A[i][c] % P), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][c] % P, P - 2, P)
        A[r] = [(x * inv) % P for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] % P:
                f = A[i][c] % P
                A[i] = [(x - f * y) % P for x, y in zip(A[i], A[r])]
        pivcols.append(c)
        r += 1
    free = [c for c in range(n) if c not in pivcols]
    basis = []
    for fc in free:
        vec = [0] * n
        vec[fc] = 1
        for i, pc in enumerate(pivcols):
            vec[pc] = (-A[i][fc]) % P
        basis.append(vec)
    return basis


def commuting_space(sign):
    rows = []
    Bm = mat(B)
    for i in range(4):
        for j in range(4):
            # (M B - sign B M)[i,j]
            row = [0] * 16
            for k in range(4):
                row[4 * i + k] = (row[4 * i + k] + Bm[k][j]) % P
                row[4 * k + j] = (row[4 * k + j] - sign * Bm[i][k]) % P
            rows.append([x % P for x in row])
    return nullspace(rows, 16)


def is_sp(M):
    Bm = [[M[i][j] for j in range(4)] for i in range(4)]
    # M^T J M
    JM = mm(J, Bm)
    MT = [[M[j][i] for j in range(4)] for i in range(4)]
    return mm(MT, JM) == J


def rand_combo(basis, rng):
    v = [0] * 16
    for b in basis:
        c = rng.randrange(P)
        if c:
            v = [(x + c * y) % P for x, y in zip(v, b)]
    return v


def main():
    rng = random.Random(20261226)
    t0 = time.time()
    comm = commuting_space(+1)
    anti = commuting_space(-1)
    print("commuting nullity", len(comm), "anti nullity", len(anti), "t=%.2f" % (time.time() - t0))
    found = {}
    for sign, basis in ((+1, comm), (-1, anti)):
        if not basis:
            continue
        tries = 0
        got = []
        while len(got) < 4 and tries < 200000:
            tries += 1
            v = rand_combo(basis, rng)
            M = mat(v)
            if is_sp(M):
                got.append(v)
                found[tuple(v)] = sign
        print("sign", sign, "tries", tries, "sp elements", len(got))
        for v in got:
            print("  sign", sign, flat(mat(v)))
    (OUT / "centralizer_generators.json").write_text(json.dumps(
        dict(sign_plus_found=[[sign, v] for v, sign in found.items()],
             comm_basis=comm, anti_basis=anti), indent=1) + "\n")
    print("elapsed", time.time() - t0)


if __name__ == "__main__":
    main()
