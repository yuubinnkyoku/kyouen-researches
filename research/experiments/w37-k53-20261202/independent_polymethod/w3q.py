"""W(3,q) model: points = PG(3,q), lines = totally isotropic lines of a symplectic form.

Used by poly12.py (polynomial-method experiment).  Pure numpy, no external deps.
"""
import itertools
import numpy as np


def build(q):
    """Return (pts, lines, A) with pts a list of canonical vectors in F_q^4,
    lines a list of tuples of point indices, A the point-line incidence matrix."""
    B = lambda u, v: (u[0] * v[2] - u[2] * v[0] + u[1] * v[3] - u[3] * v[1]) % q
    pts, idx = [], {}
    for v in itertools.product(range(q), repeat=4):
        if not any(v):
            continue
        f = next(i for i, c in enumerate(v) if c)
        inv = pow(v[f], -1, q)
        w = tuple((c * inv) % q for c in v)
        if w not in idx:
            idx[w] = len(pts)
            pts.append(w)
    n = len(pts)
    # lines: span of two orthogonal (isotropic w.r.t. B) vectors
    lines, seen = [], set()
    for i in range(n):
        for j in range(i + 1, n):
            if B(pts[i], pts[j]) != 0:
                continue
            L = set()
            for a in range(q):
                for b in range(q):
                    if a == 0 and b == 0:
                        continue
                    v = tuple((a * pts[i][k] + b * pts[j][k]) % q for k in range(4))
                    f = next(t for t, c in enumerate(v) if c)
                    inv = pow(v[f], -1, q)
                    L.add(idx[tuple((c * inv) % q for c in v)])
            fs = frozenset(L)
            if fs not in seen:
                seen.add(fs)
                lines.append(tuple(sorted(fs)))
    A = np.zeros((len(lines), n), dtype=np.int64)
    for li, L in enumerate(lines):
        A[li, list(L)] = 1
    return pts, lines, A, B


def form_matrix(q):
    """Matrix of the symplectic form; B(u,v) = u^T M v mod q."""
    M = np.zeros((4, 4), dtype=np.int64)
    M[0, 2], M[2, 0] = 1, -1
    M[1, 3], M[3, 1] = 1, -1
    return M % q


def find_movoid(A, q, m, rng, max_flips=400000, verbose=False):
    """Randomised local search for an m-ovoid (every line meets it in exactly m points)."""
    nL, n = A.shape
    K = m * (q * q + 1)
    S = np.zeros(n, dtype=bool)
    S[rng.choice(n, K, replace=False)] = True
    k = A[:, S].sum(1)
    F = int(np.abs(k - m).sum())
    best = F
    for step in range(max_flips):
        if F == 0:
            break
        out = np.flatnonzero(S)
        inn = np.flatnonzero(~S)
        p = out[rng.integers(len(out))]
        r = inn[rng.integers(len(inn))]
        d = A[:, r] - A[:, p]
        F2 = int(np.abs(k + d - m).sum())
        if F2 <= F:
            S[p], S[r] = False, True
            k = k + d
            F = F2
            best = min(best, F)
    if verbose:
        print(f"  [movoid m={m}] F={F} found={F == 0}")
    return S, F


def indicator(A, q, m, rng, tries=40, max_flips=60000):
    for _ in range(tries):
        S, F = find_movoid(A, q, m, rng, max_flips=max_flips)
        if F == 0:
            return S
    return None
