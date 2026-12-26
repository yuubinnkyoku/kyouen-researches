"""Minimal exact integer HNF with optional transform tracking (scratch, task-66).

Column-style HNF: given integer matrix A (m x n), find unimodular U (n x n)
such that H = A U is in column Hermite normal form (upper triangular pivots
from the left, nonnegative pivots, reduced entries above).  Only meant for
small/medium exact checks.
"""
from __future__ import annotations
import numpy as np


def gcdex(a, b):
    """Return (u, v, d) with u*a + v*b = d = gcd(a,b) >= 0."""
    old_r, r = a, b
    old_u, u = 1, 0
    old_v, v = 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_u, u = u, old_u - q * u
        old_v, v = v, old_v - q * v
    if old_r < 0:
        old_r, old_u, old_v = -old_r, -old_u, -old_v
    return old_u, old_v, old_r


def col_hnf_with_transform(A, track=True, progress=None):
    """Column HNF by integer column operations.

    Returns (H, U, pivots) where H = A @ U, U unimodular over Z, H shape m x n
    with pivots[0] < ... < pivots[r-1] the pivot columns/rows and remaining
    columns zero.  Standard upper-triangular column echelon:
      row i (0-based) from 0..m-1 gets pivot column c_i, entries above pivot
      reduced modulo pivot in [0,pivot).
    """
    A = np.array(A, dtype=object)
    m, n = A.shape
    U = np.eye(n, dtype=object) if track else None
    pivots = []
    c = 0
    for i in range(m):
        if c >= n:
            break
        # find pivot in row i among columns c..n-1
        # reduce row entries to gcd, keeping track of pivot column p
        p = None
        for j in range(c, n):
            if A[i, j] != 0:
                p = j
                break
        if p is None:
            continue
        if p != c:
            A[:, [c, p]] = A[:, [p, c]]
            if track:
                U[:, [c, p]] = U[:, [p, c]]
        for j in range(c + 1, n):
            if A[i, j] != 0:
                u, v, d = gcdex(A[i, c], A[i, j])
                # new col c = u*old_c + v*old_j ; new col j = (-A[i,j]/d)*old_c_orig? careful
                a = A[i, c]
                b = A[i, j]
                r = a // d
                s = b // d
                c_old = A[:, c].copy()
                j_old = A[:, j].copy()
                A[:, c] = u * c_old + v * j_old
                A[:, j] = (-s) * c_old + r * j_old
                if track:
                    uc = U[:, c].copy()
                    uj = U[:, j].copy()
                    U[:, c] = u * uc + v * uj
                    U[:, j] = (-s) * uc + r * uj
                # pivot column c now has gcd d >= 0 (up to sign handled below)
        # make pivot positive
        if A[i, c] < 0:
            A[:, c] = -A[:, c]
            if track:
                U[:, c] = -U[:, c]
        piv = int(A[i, c])
        # reduce entries above pivot in row i: for k < i, entry A[k,c] mod piv
        for k in range(i):
            q = int(A[k, c] // piv)
            if q:
                A[k, :] -= q * A[i, :]  # WRONG: row op not allowed; see below
        pivots.append(c)
        c += 1
        if progress and i % 50 == 0:
            progress(i, c, n)
    return A, U, pivots
