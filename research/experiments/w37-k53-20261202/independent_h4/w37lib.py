"""W(3,7) library for the H_4 / 3-ovoid experiment (independent_h4).

Points  = 1-spaces of PG(3,7)                       (400)
Lines   = totally isotropic 2-spaces w.r.t. the symplectic form  (400)
A       = point-line incidence matrix (400 x 400)

Group   = Sp(4,7) acting on the 400 points; kernel of Sp -> PSp is {+-I}
          and -I acts trivially on points.

Everything is exact integer arithmetic mod 7.
"""
import itertools
import numpy as np

Q = 7


# ---------------------------------------------------------------- geometry --
def form_matrix(q=Q):
    """M with B(u,v) = u^T M v  (mod q) for the form  u0 v2 - u2 v0 + u1 v3 - u3 v1."""
    M = np.zeros((4, 4), dtype=np.int64)
    M[0, 2], M[2, 0] = 1, -1
    M[1, 3], M[3, 1] = 1, -1
    return M % q


def build(q=Q):
    """Return (pts, idx, lines, A, B).  pts[i] is the canonical vector of point i."""
    M0 = form_matrix(q)
    B = lambda u, v: int(np.dot(np.dot(u, M0), v) % q)
    pts, idx = [], {}
    for v in itertools.product(range(q), repeat=4):
        if not any(v):
            continue
        f = next(i for i, c in enumerate(v) if c)
        inv = pow(v[f], -1, q)
        w = tuple((c * inv) % q for c in v)
        if w not in idx:
            idx[w] = len(pts)
            pts.append(np.array(w, dtype=np.int64))
    n = len(pts)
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
                    v = (a * pts[i] + b * pts[j]) % q
                    f = next(t for t, c in enumerate(v) if c)
                    inv = pow(int(v[f]), -1, q)
                    L.add(idx[tuple(int(c) * inv % q for c in v)])
            fs = frozenset(L)
            if fs not in seen:
                seen.add(fs)
                lines.append(tuple(sorted(fs)))
    A = np.zeros((len(lines), n), dtype=np.int64)
    for li, L in enumerate(lines):
        A[li, list(L)] = 1
    return pts, idx, lines, A, B


def canon(v, q=Q):
    v = np.asarray(v, dtype=np.int64) % q
    f = next((t for t, c in enumerate(v) if c), None)
    if f is None:
        return None
    inv = pow(int(v[f]), -1, q)
    return tuple(int(c) * inv % q for c in v)


# --------------------------------------------------------------- group ops --
def perm_of_matrix(M, pts, idx, q=Q):
    """Permutation of the 400 point indices induced by M in GL(4,q)."""
    perm = np.empty(len(pts), dtype=np.int64)
    for i, v in enumerate(pts):
        perm[i] = idx[canon(M @ v, q)]
    return perm


def is_symplectic(M, q=Q):
    M0 = form_matrix(q)
    return bool(np.all((M.T @ M0 @ M) % q == M0 % q))


def transvection(a, t=1, q=Q):
    """tau_a(x) = x + t B(x,a) a ; matrix I - t a a^T M0  (M0^T = -M0)."""
    M0 = form_matrix(q)
    a = np.asarray(a, dtype=np.int64) % q
    return (np.eye(4, dtype=np.int64) - t * np.outer(a, a) @ M0) % q


def matmul(*Ms, q=Q):
    out = np.eye(4, dtype=np.int64)
    for M in Ms:
        out = (out @ M) % q
    return out


def matpow(M, e, q=Q):
    out = np.eye(4, dtype=np.int64)
    B = M % q
    while e:
        if e & 1:
            out = (out @ B) % q
        B = (B @ B) % q
        e >>= 1
    return out


def order_of(M, q=Q, cap=1000):
    Id = np.eye(4, dtype=np.int64)
    X = M % q
    for k in range(1, cap + 1):
        if np.array_equal(X, Id):
            return k
        X = (X @ M) % q
    return None


# ------------------------------------------------------------- orbit tools --
def orbits(perm):
    n = len(perm)
    seen = np.full(n, -1, dtype=np.int64)
    out = []
    for i in range(n):
        if seen[i] >= 0:
            continue
        orb, j = [], i
        while seen[j] < 0:
            seen[j] = len(out)
            orb.append(j)
            j = int(perm[j])
        out.append(tuple(orb))
    return out


def orbit_incidence(A, orb):
    """M[L, c] = |L cap orb_c| (integer)."""
    M = np.zeros((A.shape[0], len(orb)), dtype=np.int64)
    for c, o in enumerate(orb):
        M[:, c] = A[:, list(o)].sum(1)
    return M


def is_nd_ovoid(A, S, m=3):
    """True iff the 0/1 vector supported on S meets every line in exactly m points."""
    x = np.zeros(A.shape[1], dtype=np.int64)
    x[list(S)] = 1
    return bool(np.all(A @ x == m))


def blocking_check(A, x, m=3):
    r = A @ np.asarray(x, dtype=np.int64)
    return int(np.abs(r - m).max()), int(r.min()), int(r.max())


# --------------------------------------------------- exact orbit 0/1 solver --
def orbit01_feasible(A, orb, m=3, return_witness=True, timelimit=60.0):
    """Exact test: is there z in {0,1}^r with  sum_c z_c |L cap orb_c| = m for all L ?

    Uses HiGHS (scipy.optimize.milp) on the 0/1 system, plus the global
    cardinality equation  sum_c |orb_c| z_c = m * (#lines) / (q+1) = 150 .
    Returns (feasible, z or None, info dict).
    """
    from scipy.optimize import milp, LinearConstraint, Bounds
    Aorb = orbit_incidence(A, orb)
    r = Aorb.shape[1]
    sizes = np.array([len(o) for o in orb], dtype=float)
    rows = [Aorb.astype(float), sizes.reshape(1, -1)]
    lo = [np.full(A.shape[0], m, dtype=float), np.array([m * A.shape[0] // 8], dtype=float)]
    hi = [np.full(A.shape[0], m, dtype=float), np.array([m * A.shape[0] // 8], dtype=float)]
    cons = LinearConstraint(np.vstack(rows), np.concatenate(lo), np.concatenate(hi))
    res = milp(c=np.zeros(r),
               constraints=cons,
               integrality=np.ones(r),
               bounds=Bounds(np.zeros(r), np.ones(r)),
               options={"time_limit": timelimit, "presolve": True})
    info = {"r": r, "status": int(res.status), "message": str(res.message),
            "mip_gap": getattr(res, "mip_gap", None),
            "mip_dual_bound": getattr(res, "mip_dual_bound", None)}
    if res.x is not None and res.status == 0:
        z = np.round(res.x).astype(int)
        # hard verification, independent of the solver
        if np.all(Aorb @ z == m) and abs(int(sizes @ z) - m * A.shape[0] // 8) == 0:
            return True, z, info
        info["witness_rejected"] = True
        return False, None, info
    return False, None, info


def union_of_orbits(orb, z):
    S = []
    for c, o in enumerate(orb):
        if z[c]:
            S.extend(o)
    return S


# ------------------------------------------------------------------- spread --
def find_spread(lines, n, q=Q):
    """Greedy exact cover of the point set by lines (a spread has q^2+1 = 50 lines)."""
    used = np.zeros(n, dtype=bool)
    cover = []
    for i, L in enumerate(lines):
        if not used[list(L)].any():
            cover.append(i)
            used[list(L)] = True
        if used.all():
            break
    return cover if used.all() else None


# ---------------------------------------------------------- sanity: moments --
def h_residuals(A, x):
    """||A x^{circ j} - 3||_inf for j=1..4."""
    x = np.asarray(x, dtype=float)
    return [float(np.abs(A @ (x ** j) - 3.0).max()) for j in (1, 2, 3, 4)]


def sos_line_sum(A, x):
    """sum over lines L, points p in L of x_p^2 (x_p-1)^2 ; exact per-line nonneg."""
    x = np.asarray(x, dtype=float)
    w = x ** 2 * (x - 1.0) ** 2
    return float(A @ w).sum(), w
