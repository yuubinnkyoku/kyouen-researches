"""Shared helpers for nondiagonal symplectic projective-order 5 / 7 search.

Scratch-only. Reads tracked geometry/symlib read-only.
"""
from __future__ import annotations

import itertools
import json
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
for p in (ROOT / "research/experiments/w37-3ovoid-plane-20261205",
          ROOT / "research/experiments/w37-other-sym-round14-20261226"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import symlib as SL  # noqa: E402

P = 7
J = SL.J.copy()


def mm(A, B):
    return (np.asarray(A, dtype=int) @ np.asarray(B, dtype=int)) % P


def mpow(A, k):
    A = np.asarray(A, dtype=int) % P
    R = np.eye(A.shape[0], dtype=int)
    while k:
        if k & 1:
            R = mm(R, A)
        A = mm(A, A)
        k >>= 1
    return R


def det_mod(A):
    A = np.array(A, dtype=int) % P
    n = A.shape[0]
    d = 1
    for i in range(n):
        piv = next((r for r in range(i, n) if A[r, i] % P), None)
        if piv is None:
            return 0
        if piv != i:
            A[[i, piv]] = A[[piv, i]]
            d = (-d) % P
        d = d * A[i, i] % P
        inv = pow(int(A[i, i]), -1, P)
        for r in range(i + 1, n):
            f = A[r, i] * inv % P
            if f:
                A[r, i:] = (A[r, i:] - f * A[i, i:]) % P
    return d % P


def rref(A):
    """RREF over F7. Returns (R, pivot_cols)."""
    A = np.array(A, dtype=int) % P
    m, n = A.shape
    piv = []
    r = 0
    for c in range(n):
        if r >= m:
            break
        p = next((i for i in range(r, m) if A[i, c] % P), None)
        if p is None:
            continue
        if p != r:
            A[[r, p]] = A[[p, r]]
        inv = pow(int(A[r, c]), -1, P)
        A[r, c:] = (A[r, c:] * inv) % P
        for i in range(m):
            if i != r and A[i, c] % P:
                f = A[i, c] % P
                A[i, c:] = (A[i, c:] - f * A[r, c:]) % P
        piv.append(c)
        r += 1
    return A, piv


def nullspace(A):
    """Basis (as columns) of right nullspace of A over F7."""
    A = np.array(A, dtype=int) % P
    m, n = A.shape
    R, piv = rref(A)
    free = [c for c in range(n) if c not in piv]
    cols = []
    for c in free:
        v = np.zeros(n, dtype=int)
        v[c] = 1
        for i, pc in enumerate(piv):
            v[pc] = (-R[i, c]) % P
        cols.append(v)
    return np.column_stack(cols) if cols else np.zeros((n, 0), dtype=int)


def solve_linear(A, b):
    """One solution of A x = b over F7, or None."""
    A = np.array(A, dtype=int) % P
    b = np.array(b, dtype=int) % P
    m, n = A.shape
    Aug = np.concatenate([A, b.reshape(-1, 1)], axis=1)
    R, piv = rref(Aug)
    if piv and piv[-1] == n:
        return None
    if n in piv:
        return None
    x = np.zeros(n, dtype=int)
    for i, pc in enumerate(piv):
        x[pc] = R[i, n]
    return x


def minv(A):
    n = A.shape[0]
    Aug = np.concatenate([np.array(A, dtype=int) % P, np.eye(n, dtype=int)], axis=1)
    R, piv = rref(Aug)
    if piv != list(range(n)):
        raise ValueError("singular matrix")
    return R[:, n:] % P


def alt_from_x(x):
    """6-vector (a01,a02,a03,a12,a13,a23) -> alternating 4x4 matrix."""
    a01, a02, a03, a12, a13, a23 = [int(v) % P for v in x]
    A = np.zeros((4, 4), dtype=int)
    A[0, 1], A[1, 0] = a01, (-a01) % P
    A[0, 2], A[2, 0] = a02, (-a02) % P
    A[0, 3], A[3, 0] = a03, (-a03) % P
    A[1, 2], A[2, 1] = a12, (-a12) % P
    A[1, 3], A[3, 1] = a13, (-a13) % P
    A[2, 3], A[3, 2] = a23, (-a23) % P
    return A


def invariant_alternating(C, mu=1):
    """Find a nondegenerate alternating J' with C^T J' C = mu J'."""
    C = np.array(C, dtype=int) % P
    mu = int(mu) % P
    rows = []
    for i in range(4):
        for j in range(4):
            row = []
            for k in range(6):
                E = alt_from_x([1 if t == k else 0 for t in range(6)])
                row.append(((C.T @ E @ C - mu * E) % P)[i, j])
            rows.append(row)
    N = nullspace(np.array(rows, dtype=int))
    assert N.shape[1] >= 1, "no invariant alternating form"
    # try basis vectors, then small deterministic combinations
    cands = [N[:, i] for i in range(N.shape[1])]
    for a, b in itertools.product(range(P), repeat=2):
        if a == 0 and b == 0:
            continue
        if N.shape[1] >= 2:
            cands.append((a * N[:, 0] + b * N[:, 1]) % P)
    for x in cands:
        Jp = alt_from_x(x)
        if det_mod(Jp):
            return Jp
    raise ValueError("invariant forms all degenerate")


def symplectic_basis(Jp):
    """B with columns b0,b1,b2,b3 and B^T Jp B = J (standard pairs (0,2),(1,3))."""
    Jp = np.array(Jp, dtype=int) % P
    # b0 = first standard unit with nonzero pairing
    b0 = None
    for i in range(4):
        e = np.zeros(4, dtype=int)
        e[i] = 1
        if np.any((Jp.T @ e) % P) or np.any((e @ Jp) % P):
            b0 = e
            break
    assert b0 is not None
    # b2 with Jp(b0,b2)=1: brute over standard units / combos
    b2 = None
    for i in range(4):
        e = np.zeros(4, dtype=int)
        e[i] = 1
        val = int(b0 @ Jp @ e) % P
        if val:
            b2 = (e * pow(val, -1, P)) % P
            break
    assert b2 is not None
    # W2 = orthogonal complement of b0,b2: rows b0^T Jp, b2^T Jp
    rows = np.vstack([(b0 @ Jp) % P, (b2 @ Jp) % P])
    N = nullspace(rows)
    assert N.shape[1] == 2, N.shape
    b1 = N[:, 0] % P
    # find b3 in W2 with Jp(b1,b3)=1
    b3 = None
    for a, c in itertools.product(range(P), repeat=2):
        if a == 0 and c == 0:
            continue
        cand = (a * N[:, 0] + c * N[:, 1]) % P
        if int(b1 @ Jp @ cand) % P == 1:
            b3 = cand
            break
    assert b3 is not None
    B = np.column_stack([b0, b1, b2, b3])
    assert np.array_equal((B.T @ Jp @ B) % P, J), "symplectic basis failed"
    return B


def conjugate_to_Sp(C, mu=1):
    """Return g in Sp(J) (or GSp(J) with multiplier mu) conjugate to C via its invariant form."""
    C = np.array(C, dtype=int) % P
    Jp = invariant_alternating(C, mu=mu)
    B = symplectic_basis(Jp)
    g = mm(mm(minv(B), C), B)
    assert np.array_equal((g.T @ J @ g) % P, (int(mu) * J) % P)
    return g, Jp, B


def order_projective(M):
    """Least k>0 with M^k a scalar matrix mod 7 (robust version; SL's nz[0] test
    misclassifies I+N 0/1 matrices as scalar, so do not use it here)."""
    M = np.array(M, dtype=int) % P
    R = np.eye(4, dtype=int)
    for k in range(1, 400):
        R = mm(R, M)
        c = int(R[0, 0])
        if c and np.array_equal(R, (c * np.eye(4, dtype=int)) % P):
            return k, c
    raise ValueError("projective order > 399")


def order_linear(M):
    return SL.matrix_order_linear(M)


def perm_and_orbits(geo, M):
    perm, pmap = SL.apply_matrix(geo, M)
    orbits = SL.orbit_partition(perm)
    return perm, pmap, orbits


def partition_id(orbits):
    """Stable hash of full line-orbit partition (orbits canonical sorted by min)."""
    import hashlib
    s = ";".join(",".join(map(str, o)) for o in orbits)
    return hashlib.sha256(s.encode()).hexdigest()[:16]


def orbit_sizes(orbits):
    return dict(sorted(Counter(len(o) for o in orbits).items()))


def write_json(path, obj):
    Path(path).write_text(json.dumps(obj, indent=1, sort_keys=False) + "\n")
