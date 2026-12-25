"""Dense Macaulay matrices and exact incremental echelon membership over F_p."""
from __future__ import annotations

import itertools
import time

import numpy as np


def monomials_upto(r, d):
    """All exponent tuples (sorted) of total degree <= d in r variables, grouped by degree."""
    by_deg = [[()]]
    for k in range(1, d + 1):
        # multisets of size k from range(r)
        by_deg.append(list(itertools.combinations_with_replacement(range(r), k)))
    return by_deg


def quad_terms_as_pairs(setup):
    """Return per-generator list of (sorted-exponent-tuple, coefficient mod p)."""
    p = setup["p"]
    const, lin, quad = __import__("common").quad_coeffs(setup)
    n, r = lin.shape
    pairs = [(a, b) for a in range(r) for b in range(a, r)]
    terms = []
    for i in range(n):
        ti = [((), int(const[i]))]
        for b in range(r):
            c = int(lin[i, b])
            if c:
                ti.append(((b,), c))
        for j, (a, b) in enumerate(pairs):
            c = int(quad[i, j])
            if c:
                ti.append(((a, b), c))
        terms.append(ti)
    return terms


def macaulay_matrix_dense(setup, d, terms=None, verbose=False):
    """Dense matrix A (ambient monomials deg<=d) x (generator multiples deg<=d-2).

    q_i has degree 2.  Columns are indexed by (i, multiplier monomial mu) with
    deg(mu) <= d-2.  Returns (A, monoms_index, columns_meta).
    """
    p = setup["p"]
    r = setup["K"].shape[1]
    if terms is None:
        terms = quad_terms_as_pairs(setup)
    by_deg = monomials_upto(r, d)
    flat = []
    for k in range(d + 1):
        flat.extend((k, m) for m in by_deg[k])
    index = {m: j for j, (_, m) in enumerate(flat)}
    if verbose:
        print(f"ambient monomials deg<={d}: {len(flat)}")
    # multipliers grouped by degree <= d-2
    mults = []
    for k in range(0, d - 1):
        mults.extend(by_deg[k])
    n = setup["K"].shape[0]
    ncols = n * len(mults)
    A = np.zeros((len(flat), ncols), dtype=np.int16)
    col = 0
    meta = []
    for i in range(n):
        ti = terms[i]
        for mu in mults:
            for exp, c in ti:
                if exp:
                    e = tuple(sorted(mu + exp))
                else:
                    e = mu
                A[index[e], col] = (int(A[index[e], col]) + c) % p
            meta.append((i, mu))
            col += 1
    return A, index, meta


def echelon_add_basis(basis, basis_pivots, vec, p):
    """Reduce vec by basis in place; if nonzero, normalize and append. Returns (reduced, added)."""
    v = np.array(vec, dtype=np.int16) % p
    for row, pc in zip(basis, basis_pivots):
        coeff = int(v[pc])
        if coeff:
            v = (v - coeff * row) % p
    nz = np.nonzero(v)[0]
    if nz.size == 0:
        return v, False
    pc = int(nz[0])
    inv = pow(int(v[pc]), -1, p)
    if inv != 1:
        v = (v * inv) % p
    basis.append(v)
    basis_pivots.append(pc)
    return v, True


def incremental_echelon(vectors, p, target=None, verbose=False, tqdm_every=0):
    """Build a row-echelon basis of `vectors` (rows, int array), optionally test target."""
    t0 = time.time()
    basis = []
    pivs = []
    for j, vec in enumerate(vectors):
        _, added = echelon_add_basis(basis, pivs, vec, p)
        if verbose and tqdm_every and (j + 1) % tqdm_every == 0:
            print(f"  processed {j+1}/{len(vectors)} rows, rank {len(basis)}, {time.time()-t0:.2f}s", flush=True)
    rank = len(basis)
    target_in_span = None
    if target is not None:
        v = np.array(target, dtype=np.int16) % p
        for row, pc in zip(basis, pivs):
            coeff = int(v[pc])
            if coeff:
                v = (v - coeff * row) % p
        target_in_span = bool(np.all(v == 0))
    return {"rank": rank, "target_in_span": target_in_span, "elapsed_s": round(time.time() - t0, 3)}


def batch_echelon_membership(vectors, target, p, verbose=True, progress_every=0, want_dual=False):
    """Row-echelonize dense `vectors` (m x dim, int) with column-wise batch updates.

    Returns rank, target_in_span, elapsed.  Uses int16 storage; safe for p<=7.
    If want_dual and target is outside the row space, also return a dual vector
    y (length dim) with vectors @ y = 0 mod p and target @ y != 0 mod p.
    """
    t0 = time.time()
    m, dim = vectors.shape
    C = np.array(vectors, dtype=np.int16) % p
    r = 0
    pivs = []
    for c in range(dim):
        if r >= m:
            break
        nz = np.nonzero(C[r:, c])[0]
        if nz.size == 0:
            continue
        i = r + int(nz[0])
        if i != r:
            tmp = C[r].copy()
            C[r] = C[i]
            C[i] = tmp
        inv = pow(int(C[r, c]), -1, p)
        if inv != 1:
            C[r, c:] = (C[r, c:] * inv) % p
        rr = r + 1 + np.nonzero(C[r + 1:, c])[0]
        if rr.size:
            coeff = C[rr, c].astype(np.int16)
            C[rr, c:] = (C[rr, c:] - coeff[:, None] * C[r, c:][None, :]) % p
        pivs.append(c)
        r += 1
        if verbose and progress_every and r % progress_every == 0:
            print(f"  pivots {r}, col {c}/{dim}, {time.time()-t0:.2f}s", flush=True)
    v = np.array(target, dtype=np.int16) % p
    for i, pc in enumerate(pivs):
        coeff = int(v[pc])
        if coeff:
            v[pc:] = (v[pc:] - coeff * C[i, pc:]) % p
    out = {"rank": r, "target_in_span": bool(np.all(v == 0)), "elapsed_s": round(time.time() - t0, 3),
           "nrows": int(m), "dim": int(dim)}
    if want_dual and not out["target_in_span"]:
        pivset = set(pivs)
        free = [c for c in range(dim) if c not in pivset]
        y = None
        C64 = C[:r].astype(np.int64)
        for f in free:
            yy = np.zeros(dim, dtype=np.int64)
            yy[f] = 1
            # back-substitute from the last pivot row upwards; row i has pivot
            # at pivs[i] with coefficient 1 and zeros in all earlier columns.
            for i in range(r - 1, -1, -1):
                pc = pivs[i]
                if pc + 1 < dim:
                    yy[pc] = (-int(C64[i, pc + 1:] @ yy[pc + 1:])) % p
            if int(yy @ target) % p != 0:
                # scale so yy . target == 1
                inv = pow(int(yy @ target) % p, -1, p)
                yy = (yy * inv) % p
                y = yy
                break
        out["dual"] = None if y is None else [int(t) for t in y]
        out["dual_free_col"] = None if y is None else int(f)
        out["dual_dim"] = len(free)
        if y is not None:
            # direct exact verification against original input vectors and target
            resid = (vectors.astype(np.int64) @ y) % p
            out["dual_verified"] = bool(np.all(resid == 0) and int(y @ target) % p == 1)
            if verbose:
                print(f"  dual vector found/verified: {out['dual_verified']}, free dim {len(free)}", flush=True)
    return out


def membership_rows(vectors, target, p, verbose=True, progress_every=0):
    """Echelonize rows of `vectors` (generator coefficient vectors) and test target."""
    t0 = time.time()
    basis = []
    pivs = []
    m = len(vectors)
    for j in range(m):
        vec = vectors[j]
        v = np.array(vec, dtype=np.int16) % p
        for row, pc in zip(basis, pivs):
            coeff = int(v[pc])
            if coeff:
                v = (v - coeff * row) % p
        nz = np.nonzero(v)[0]
        if nz.size:
            pc = int(nz[0])
            inv = pow(int(v[pc]), -1, p)
            if inv != 1:
                v = (v * inv) % p
            basis.append(v)
            pivs.append(pc)
        if verbose and progress_every and (j + 1) % progress_every == 0:
            print(f"  rows {j+1}/{m}, rank {len(basis)}, {time.time()-t0:.2f}s", flush=True)
    rank = len(basis)
    v = np.array(target, dtype=np.int16) % p
    for row, pc in zip(basis, pivs):
        coeff = int(v[pc])
        if coeff:
            v = (v - coeff * row) % p
    target_in_span = bool(np.all(v == 0))
    return {"rank": rank, "target_in_span": target_in_span, "elapsed_s": round(time.time() - t0, 3),
            "nrows": int(m), "dim": int(len(target))}
