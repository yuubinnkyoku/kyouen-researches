"""Exact rational simplex for the level-cover LP.

Level-cover LP:
  primal:  minimise  sum_A lam_A f(A)
           s.t.      sum_{A ni t} lam_A >= 1   (each level t),   lam_A >= 0
  dual:    maximise  sum_t y_t
           s.t.      sum_{t in A} y_t <= f(A)  (each A),        y_t >= 0

We solve the dual exactly (integers on the RHS, Fraction arithmetic, Bland's rule)
and read the primal solution from the shadow prices of the rows.  Everything is then
checked in exact rational arithmetic, so the reported value is a proof, not a float.
"""
from fractions import Fraction as F


def _simplex_max(c, A, b, max_iter=20000):
    """max c.x s.t. A x <= b, x >= 0, b >= 0.  Exact, Bland's rule.
    Returns (value, x_full, obj_row, tableau, basis)."""
    m, n = len(A), len(c)
    T = [[F(A[i][j]) for j in range(n)]
         + [F(1 if k == i else 0) for k in range(m)]
         + [F(b[i])] for i in range(m)]
    basis = [n + i for i in range(m)]
    obj = [F(-c[j]) for j in range(n)] + [F(0)] * m + [F(0)]
    it = 0
    while True:
        it += 1
        cand = [j for j in range(n + m) if obj[j] < 0]
        if not cand:
            break
        piv = cand[0]
        row, best = None, None
        for i in range(m):
            if T[i][piv] > 0:
                r = T[i][-1] / T[i][piv]
                if best is None or r < best:
                    best, row = r, i
        if row is None:
            return None, None, obj, T, basis       # unbounded
        pv = T[row][piv]
        T[row] = [x / pv for x in T[row]]
        for k in range(m):
            if k != row and T[k][piv] != 0:
                f = T[k][piv]
                T[k] = [a - f * bb for a, bb in zip(T[k], T[row])]
        f = obj[piv]
        if f != 0:
            obj = [a - f * bb for a, bb in zip(obj, T[row])]
        basis[row] = piv
        if it > max_iter:
            raise RuntimeError("simplex did not converge")
    x = [F(0)] * (n + m)
    for i in range(m):
        x[basis[i]] = T[i][-1]
    val = sum(c[j] * x[j] for j in range(n))
    return val, x, obj, T, basis


def level_cover_lp(fvals, levels):
    """fvals: dict level-tuple -> f(A).  Returns (value, lam, y) with lam exactly
    verified optimal for the level-cover LP, or None if the LP is unbounded."""
    keys = sorted(fvals.keys(), key=lambda S: (len(S), S))
    n = len(levels)
    A = [[F(1 if t in S else 0) for t in levels] for S in keys]
    b = [F(fvals[S]) for S in keys]
    c = [F(1)] * n
    val, x, obj, T, basis = _simplex_max(c, A, b)
    if val is None:
        return None
    y = x[:n]
    lam = {S: obj[n + i] for i, S in enumerate(keys)}   # shadow prices
    # --- exact verification of the primal certificate -------------------
    if any(v < 0 for v in lam.values()):
        lam = {S: -v for S, v in lam.items()}            # sign convention guard
    assert all(v >= 0 for v in lam.values()), "lam has negative entries"
    for t in levels:
        s = sum(lam[S] for S in keys if t in S)
        assert s >= 1, f"cover constraint violated at level {t}: {s}"
    tot = sum(lam[S] * fvals[S] for S in keys)
    assert tot == val, f"primal value {tot} != dual value {val}"
    # --- exact verification of the dual certificate ---------------------
    assert all(v >= 0 for v in y), "dual y has negative entries"
    for S in keys:
        assert sum(y[t - 1] for t in S) <= fvals[S], f"dual infeasible at {S}"
    assert sum(y) == val
    return val, lam, y
