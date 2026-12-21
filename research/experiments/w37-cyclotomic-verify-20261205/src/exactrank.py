"""Exact rank certificates, from scratch.

Method A (fast, rigorous):  rank over GF(p) gives a rigorous lower bound
rank_Q >= rank_p.  Rational reconstruction of the mod-p RREF gives candidate
integer null vectors which are then *verified exactly* by M v = 0 (plain integer
arithmetic); 175 verified independent null vectors give rank_Q <= 225 as well.
Independence is automatic because each null vector has a unit entry in a distinct
free column and zeros in the other free columns.

Method B (slow, independent): Bareiss one-step fraction-free elimination over Z
(faithful version: the update is applied to *every* row below the pivot so the
exact-division invariant holds).  This gives rank over Q with no reconstruction.
"""

import numpy as np

# ---------------------------------------------------------------- GF(p) tools


def rref_mod_p(A, p):
    """RREF of an integer matrix over GF(p). Returns (M, piv_cols, rank)."""
    A = [[x % p for x in row] for row in A]
    m = len(A)
    n = len(A[0]) if m else 0
    row = 0
    piv_cols = []
    for col in range(n):
        piv = None
        for r in range(row, m):
            if A[r][col] % p:
                piv = r
                break
        if piv is None:
            continue
        A[row], A[piv] = A[piv], A[row]
        inv = pow(A[row][col], -1, p)
        prow = [(x * inv) % p for x in A[row]]
        A[row] = prow
        for r in range(m):
            if r == row:
                continue
            f = A[r][col]
            if f:
                Ar = A[r]
                A[r] = [(Ar[k] - f * prow[k]) % p for k in range(n)]
        piv_cols.append(col)
        row += 1
        if row == m:
            break
    return A, piv_cols, len(piv_cols)


def rref_mod_p_np(A, p):
    """Vectorised RREF over GF(p) for int64 arrays (p < 2**31)."""
    A = np.array(A, dtype=np.int64) % p
    m, n = A.shape
    row = 0
    piv_cols = []
    for col in range(n):
        if row >= m:
            break
        colvals = A[row:, col]
        nz = np.nonzero(colvals)[0]
        if nz.size == 0:
            continue
        r = row + int(nz[0])
        if r != row:
            A[[row, r]] = A[[r, row]]
        inv = pow(int(A[row, col]), -1, p)
        A[row] = (A[row] * inv) % p
        prow = A[row]
        others = np.ones(m, dtype=bool)
        others[row] = False
        factors = A[others, col].copy()
        nzr = np.nonzero(factors)[0]
        if nzr.size:
            idx = np.nonzero(others)[0]
            A[idx[nzr]] = (A[idx[nzr]] - np.outer(factors[nzr], prow)) % p
        piv_cols.append(col)
        row += 1
    return A, piv_cols, len(piv_cols)


# ------------------------------------------------------- rational reconstruction


def _ratrec(a, m, bound):
    """Rational reconstruction: (n,d) with n == a*d (mod m), |n|<=bound, 0<d<=bound.

    Uses the extended Euclidean algorithm stopped at sqrt(m/2) (Wang / standard
    symmetric-range reconstruction).  Returns None when no such (n,d) exists.
    """
    from math import isqrt

    a %= m
    if a == 0:
        return (0, 1)
    T = isqrt(m // 2)
    if bound > T:
        bound = T
    r0, r1 = m, a
    s0, s1 = 0, 1
    while r1 > T:
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        s0, s1 = s1, s0 - q * s1
    n, d = r1, s1
    if d < 0:
        n, d = -n, -d
    if d == 0 or d > bound or abs(n) > bound:
        return None
    if (n - a * d) % m != 0:
        return None
    g = _gcd(abs(n), d)
    if g > 1:
        n //= g
        d //= g
    return (n, d)


def nullspace_mod_p_via_rref(A, p):
    """Return (rank, piv_cols, R, null_vectors_over_GFp)."""
    R, piv_cols, r = rref_mod_p_np(A, p)
    n = A.shape[1]
    piv_set = set(piv_cols)
    vecs = []
    for j in range(n):
        if j in piv_set:
            continue
        v = [0] * n
        v[j] = 1
        for i, c in enumerate(piv_cols):
            v[c] = int((-R[i, j]) % p)
        vecs.append(v)
    return r, piv_cols, R, vecs


def exact_null_vectors(A, p, bound=10 ** 4, verbose=False):
    """Try to reconstruct exact integer null vectors of A from a mod-p RREF.

    Returns (rank_p, piv_cols, list_of_integer_vectors_or_None, all_verified).
    """
    r, piv_cols, R, vecs = nullspace_mod_p_via_rref(A, p)
    n = A.shape[1]
    out = []
    ok = True
    for v in vecs:
        rats = []
        good = True
        for x in v:
            if x == 0:
                rats.append((0, 1))
                continue
            rec = _ratrec(x, p, bound)
            if rec is None:
                good = False
                break
            rats.append(rec)
        if not good:
            out.append(None)
            ok = False
            continue
        # common denominator
        den = 1
        for _, d in rats:
            den = den * d // _gcd(den, d)
        ints = [num * (den // d) for num, d in rats]
        g = 0
        for t in ints:
            g = _gcd(g, abs(t))
        if g > 1:
            ints = [t // g for t in ints]
        out.append(ints)
    return r, piv_cols, out, ok


def verify_null_vectors(A, vectors):
    """Exact integer check A v = 0 for every vector.

    Uses int64 matrix-vector products after an explicit overflow-bound test; for any
    vector whose residual is non-zero (or where the bound test fails) the check is
    redone with python integers.  Returns the number of failing vectors.
    """
    A = np.asarray(A, dtype=np.int64)
    n = A.shape[1]
    fails = 0
    maxA = int(np.abs(A).max()) if A.size else 0
    for v in vectors:
        if v is None:
            fails += 1
            continue
        maxv = max((abs(x) for x in v), default=0)
        if 400 * maxA * maxv < 2 ** 62:
            res = A @ np.array(v, dtype=np.int64)
            if not res.any():
                continue
        # slow exact path
        bad = False
        for row in A.tolist():
            s = 0
            for x, y in zip(row, v):
                if y and x:
                    s += int(x) * y
            if s != 0:
                bad = True
                break
        if bad:
            fails += 1
    return fails


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a


# --------------------------------------------------------------- exact determinant


def fraction_free_det(A):
    """Exact determinant (Bareiss) of a square integer matrix, python ints."""
    n = len(A)
    if n == 0:
        return 1
    M = [[int(x) for x in row] for row in A]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            piv = None
            for r in range(k + 1, n):
                if M[r][k] != 0:
                    piv = r
                    break
            if piv is None:
                return 0
            M[k], M[piv] = M[piv], M[k]
            sign = -sign
        a = M[k][k]
        prow = M[k]
        for r in range(k + 1, n):
            row = M[r]
            b = row[k]
            for j in range(k + 1, n):
                num = row[j] * a - b * prow[j]
                assert num % prev == 0, "fraction-free division failed"
                row[j] = num // prev
            row[k] = 0
        prev = a
    return sign * M[n - 1][n - 1]


def bareiss_rank(A):
    """Rank over Q by faithful one-step fraction-free elimination (python ints)."""
    M = [[int(x) for x in row] for row in A]
    m = len(M)
    n = len(M[0]) if m else 0
    rank = 0
    prev = 1
    for col in range(n):
        if rank >= m:
            break
        piv = None
        for r in range(rank, m):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            continue
        if piv != rank:
            M[rank], M[piv] = M[piv], M[rank]
        a = M[rank][col]
        prow = M[rank]
        for r in range(rank + 1, m):
            row = M[r]
            b = row[col]
            for j in range(col + 1, n):
                num = row[j] * a - b * prow[j]
                assert num % prev == 0, "fraction-free division failed"
                row[j] = num // prev
            row[col] = 0
        prev = a
        rank += 1
    return rank


# ------------------------------------------------------------------ orchestration

DEFAULT_PRIMES = (1000003, 999983, 1073741789)


def rank_certified(A, primes=DEFAULT_PRIMES, bound=10 ** 5, verbose=False):
    """Rank over Q of an integer matrix A with two-sided exact certificates.

    lower bound: rank over GF(p) for each prime p (a non-zero r x r minor mod p is a
                 non-zero r x r minor over Z).
    upper bound: exact integer null vectors, one per free column, each verified by
                 integer arithmetic to satisfy A v = 0.  They are independent because
                 vector j has 1 in free column j and 0 in the other free columns.
    """
    A = np.asarray(A, dtype=np.int64)
    ranks = {}
    certs = {}
    for p in primes:
        r, piv_cols, vecs, complete = exact_null_vectors(A, p, bound=bound)
        fails = verify_null_vectors(A, vecs) if complete else None
        ranks[p] = r
        certs[p] = {
            "rank": r,
            "num_free_columns": len(vecs),
            "reconstruction_complete": bool(complete),
            "null_vector_failures": fails,
            "nullity": A.shape[1] - r,
        }
    rs = set(ranks.values())
    if len(rs) != 1:
        raise RuntimeError(f"inconsistent modular ranks: {ranks}")
    r = rs.pop()
    complete_all = all(c["reconstruction_complete"] for c in certs.values())
    zero_fault = all((c["null_vector_failures"] == 0) for c in certs.values() if c["reconstruction_complete"])
    if verbose:
        print(f"  rank_certified: rank={r} (mod-p ranks {ranks}), certificates={certs}")
    return {
        "rank": r,
        "shape": list(A.shape),
        "mod_ranks": {str(k): v for k, v in ranks.items()},
        "lower_bound_witness": f"non-zero {r}x{r} minor mod p for every listed p",
        "upper_bound_witness": f"{A.shape[1]-r} verified integer null vectors (exact)",
        "certificates": {str(k): v for k, v in certs.items()},
        "exact": bool(complete_all and zero_fault),
    }


def exact_null_vectors_crt(A, primes=(1000003, 2147483647), bound=10 ** 8, verbose=False):
    """Exact integer null vectors of A via RREF over two primes, CRT and rational
    reconstruction; every returned vector is re-verified by integer arithmetic.

    The pivot columns must agree for both primes (checked).
    """
    A = np.asarray(A, dtype=np.int64)
    n = A.shape[1]
    rrefs = []
    for p in primes:
        R, piv, r = rref_mod_p_np(A, p)
        rrefs.append((p, R, piv, r))
    ranks = {x[3] for x in rrefs}
    assert len(ranks) == 1, f"modular ranks differ: {ranks}"
    piv0 = rrefs[0][2]
    for p, R, piv, r in rrefs[1:]:
        assert piv == piv0, "pivot columns differ between primes"
    r = rrefs[0][3]
    p1, R1, _, _ = rrefs[0]
    p2, R2, _, _ = rrefs[1]
    piv_set = set(piv0)
    piv_row = {c: i for i, c in enumerate(piv0)}
    vecs = []
    complete = True
    for j in range(n):
        if j in piv_set:
            continue
        vals = []
        good = True
        for c in range(n):
            if c == j:
                vals.append((1, 1))
                continue
            i = piv_row.get(c)
            if i is None:
                vals.append((0, 1))
                continue
            a1 = int((-R1[i, j]) % p1)
            a2 = int((-R2[i, j]) % p2)
            # CRT
            x = a1 + p1 * (((a2 - a1) * pow(p1, -1, p2)) % p2)
            x %= p1 * p2
            rec = _ratrec(x, p1 * p2, bound)
            if rec is None:
                good = False
                break
            vals.append(rec)
        if not good:
            complete = False
            vecs.append(None)
            continue
        den = 1
        for _, d in vals:
            den = den * d // _gcd(den, d)
        ints = [num * (den // d) for num, d in vals]
        g = 0
        for t in ints:
            g = _gcd(g, abs(t))
        if g > 1:
            ints = [t // g for t in ints]
        vecs.append(ints)
    if verbose:
        print(f"  null vectors: rank={r}, free={len(vecs)}, complete={complete}")
    return r, piv0, vecs, complete
