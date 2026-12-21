"""LP / GF(2) probe for: does N x = 3*1 have a 0/1 solution for W(3,7)?

Stage A  exact ranks (rank mod p is a certified lower bound for rank over Q)
Stage B  GF(2) affine solution space of N x = 1 (mod 2)  [necessary condition]
Stage C  LP relaxation  min 0  s.t. N x = 3*1, 0 <= x <= 1
Stage D  cutting-plane probe (mod-k Chvatal-Gomory style cuts)
Stage E  MIP (HiGHS branch & bound) attempt at a complete decision
"""
import json
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, linprog, milp

from board import build

T0 = time.time()
LOG = {}


def log(**kw):
    LOG.update(kw)
    print(json.dumps(kw), flush=True)


def rank_mod(M, p):
    """Exact rank of M over GF(p)."""
    A = np.array(M % p, dtype=np.int64)
    if p == 2:
        A = A & 1
    n, m = A.shape
    r = 0
    for c in range(m):
        if r >= n:
            break
        col = A[r:, c]
        nz = np.flatnonzero(col)
        if nz.size == 0:
            continue
        piv = r + int(nz[0])
        if piv != r:
            A[[r, piv]] = A[[piv, r]]
        inv = pow(int(A[r, c]), -1, p)
        A[r] = (A[r] * inv) % p
        colv = A[:, c].copy()
        colv[r] = 0
        idx = np.flatnonzero(colv)
        if idx.size:
            A[idx] = (A[idx] - np.outer(colv[idx], A[r])) % p
        r += 1
    return r


def gf2_solve_basis(N):
    """Row-reduce [N | 1] over GF(2); return (rank_N, rank_aug, particular, basis).

    particular: one solution of N x = 1 mod 2 (or None); basis: list of
    integer bitmasks spanning the nullspace of N over GF(2).
    Yields the affine solution set {particular XOR span(basis)}.
    """
    n, m = N.shape
    rows = []
    for i in range(n):
        w = 0
        for j in range(m):
            if N[i, j] & 1:
                w |= 1 << j
        rows.append([w, (1 << m)])          # rhs bit at position m
    pivots = {}
    r = 0
    for col in range(m + 1):
        bit = 1 << col
        pr = None
        for i in range(r, n):
            if rows[i][0] & bit:
                pr = i
                break
        if pr is None:
            continue
        if pr != r:
            rows[r], rows[pr] = rows[pr], rows[r]
        for i in range(n):
            if i != r and (rows[i][0] & bit):
                rows[i][0] ^= rows[r][0]
                rows[i][1] ^= rows[r][1]
        r += 1
    rank_aug = r
    # inconsistency: an all-zero lhs row with rhs 1
    for i in range(n):
        if rows[i][0] == 0 and rows[i][1]:
            return None, rank_aug, None, None
    # drop the rhs column: recompute rank of N alone from the reduced rows
    free_cols = [c for c in range(m) if not any((rows[i][0] >> c) & 1 and bin(rows[i][0]).count("1") for i in range(n))]
    # rank of N = number of pivot columns among 0..m-1
    piv_cols = []
    for i in range(r):
        w = rows[i][0]
        if w:
            pc = (w & -w).bit_length() - 1
            if pc < m:
                piv_cols.append(pc)
    rank_N = len(piv_cols)
    # particular solution: free vars = 0, pivot var = rhs
    x = 0
    for i in range(r):
        w = rows[i][0]
        if not w:
            continue
        pc = (w & -w).bit_length() - 1
        if pc >= m:
            continue
        if (rows[i][1] >> m) & 1:
            x |= 1 << pc
    # nullspace basis: for each free column f, set x_f = 1 and solve
    free = [c for c in range(m) if c not in set(piv_cols)]
    basis = []
    for f in free:
        v = 1 << f
        for i in range(r):
            w = rows[i][0]
            if not w:
                continue
            pc = (w & -w).bit_length() - 1
            if pc >= m:
                continue
            if (w >> f) & 1:
                v |= 1 << pc
        basis.append(v)
    return rank_N, rank_aug, x, basis


def main():
    pts, lines, N, A, checks = build()
    log(stage="board", checks_ok=checks, t=round(time.time() - T0, 2))

    # ---------------- Stage A: ranks ----------------
    ranks = {}
    for p in (1000003, 998244353, 2147483647):
        ranks[str(p)] = rank_mod(N, p)
    ranks_mod2 = rank_mod(N, 2)
    ranks["2"] = ranks_mod2
    # rank over Q: rank_mod(p) <= rank_Q for every p; all primes agreeing gives the value.
    rank_Q_certified_lb = max(ranks[str(p)] for p in (1000003, 998244353, 2147483647))
    log(stage="ranks", ranks=ranks, rank_Q_lower_bound=rank_Q_certified_lb,
        kernel_dim_upper=400 - rank_Q_certified_lb, t=round(time.time() - T0, 2))

    # ---------------- Stage B: GF(2) ----------------
    rank2, rank_aug2, x0, basis = gf2_solve_basis(N)
    if rank2 is None:
        gf2_consistent = False
        aff_dim = None
        log(stage="gf2", consistent=False)
    else:
        gf2_consistent = True
        aff_dim = 400 - rank2
        # sanity: verify particular solution and basis vectors
        def matvec_mod2(v, N=N):
            out = np.zeros(400, dtype=np.int64)
            idx = [j for j in range(400) if (v >> j) & 1]
            for j in idx:
                out += N[:, j]
            return out % 2
        ok_x0 = bool((matvec_mod2(x0) == 1).all())
        ok_basis = bool(all((matvec_mod2(b) == 0).all() for b in basis))
        log(stage="gf2", consistent=True, gf2_rank=rank2, gf2_rank_aug=rank_aug2,
            affine_dim=aff_dim, particular_ok=ok_x0, basis_ok=ok_basis,
            n_basis=len(basis), weight_x0=bin(x0).count("1"),
            t=round(time.time() - T0, 2))
        LOG["gf2_rank"] = rank2
        LOG["gf2_affine_dimension"] = aff_dim

    # ---------------- Stage C: LP ----------------
    n = m = 400
    c0 = np.zeros(n)
    res = linprog(c0, A_eq=N.astype(float), b_eq=np.full(400, 3.0),
                  bounds=[(0.0, 1.0)] * n, method="highs")
    lp_status = res.status
    lp_msg = res.message
    lp_x = res.x if res.status == 0 else None
    uni = np.full(n, 3.0 / 8.0)
    log(stage="lp", status=int(res.status), message=lp_msg[:120],
        uniform_point_residual=float(np.abs(N @ uni - 3.0).max()),
        t=round(time.time() - T0, 2))

    lp_vertices = []
    rng = np.random.default_rng(20261201)
    for trial in range(3):
        c = rng.standard_normal(n)
        r = linprog(c, A_eq=N.astype(float), b_eq=np.full(400, 3.0),
                    bounds=[(0.0, 1.0)] * n, method="highs")
        if r.status == 0:
            frac = int(np.sum((r.x > 1e-9) & (r.x < 1 - 1e-9)))
            lp_vertices.append({"trial": trial, "objective": float(r.fun),
                                "n_fractional": frac,
                                "values_hist": {str(v): int(np.sum(np.abs(r.x - v) < 1e-9))
                                                for v in (0.0, 0.375, 0.5, 1.0)}})
            log(stage="lp_vertex", **lp_vertices[-1], t=round(time.time() - T0, 2))

    # moment functional: min sum_L (sum_{p in L} x_p - 3)^2 over the polytope.
    # Every feasible LP point has all line sums exactly 3 => the min is 0.
    mom = float(np.sum((N @ uni - 3.0) ** 2))

    # ---------------- Stage D: cutting planes ----------------
    # mod-k Chvatal-Gomory cuts from a line subset T with multipliers mu = 1_T:
    #   sum_p a_p x_p = 3|T|,  a_p = #{lines of T through p}  (integers)
    # For x in {0,1}, with k >= 2:  sum_p (a_p mod k) x_p == 3|T| (mod k)  and
    #   sum_p (a_p mod k) x_p <= S_k - ((S_k - 3|T|) mod k),  S_k = sum_p (a_p mod k).
    # Search T = single lines, stars of lines through a point, and pairs of lines.
    def cg_cut_violation(T, k):
        a = N[:, T].sum(axis=1).astype(np.int64)
        am = a % k
        S = int(am.sum())
        b = 3 * len(T)
        ub = S - ((S - b) % k)
        lhs_uniform = float(am @ uni)
        return {"T": len(T), "k": k, "S": S, "b": b, "ub": ub,
                "lhs_at_uniform": round(lhs_uniform, 6),
                "violated_at_uniform": bool(lhs_uniform > ub + 1e-9)}

    line_arrays = [np.array(sorted(L), dtype=np.int64) for L in lines]
    cand_T = []
    for li in range(400):
        cand_T.append(np.array([li]))
    # stars: all 8 lines through a point
    for p in range(0, 400, 97):
        star = [li for li in range(400) if N[p, li]]
        cand_T.append(np.array(star))
    for li in range(0, 400, 61):
        for lj in range(li + 1, 400, 137):
            cand_T.append(np.array([li, lj]))
    cg = []
    for T in cand_T:
        for k in (2, 3):
            r = cg_cut_violation(T, k)
            r["violated"] = r["violated_at_uniform"]
            if r["violated"]:
                cg.append(r)
    log(stage="cuts", n_candidates=len(cand_T), n_violated_at_uniform=len(cg),
        note="no mod-k cut of this family separates x=(3/8)1 because "
             "lhs=3S/8 <= S-k < ub for S>0", t=round(time.time() - T0, 2))

    # ---------------- Stage E: MIP ----------------
    mip_time = 120.0
    mip = None
    try:
        t_mip = time.time()
        r = milp(c=np.zeros(n), constraints=LinearConstraint(N.astype(float), 3.0, 3.0),
                 integrality=np.ones(n), bounds=Bounds(0.0, 1.0),
                 options={"time_limit": mip_time, "mip_rel_gap": 0.0, "disp": False})
        mip = {"status": int(r.status), "message": str(r.message)[:200],
               "fun": (None if r.fun is None else float(r.fun)),
               "elapsed": round(time.time() - t_mip, 2)}
        log(stage="mip", **mip, t=round(time.time() - T0, 2))
    except Exception as e:  # pragma: no cover
        mip = {"error": repr(e)[:300]}
        log(stage="mip", **mip)

    LOG.update({
        "board": "W(3,7): 400 points (1-dim subspaces of F_7^4, B(x,y)=x0y1-x1y0+x2y3-x3y2), "
                 "400 lines (totally isotropic 2-subspaces), 8 points/line, 8 lines/point, "
                 "collinearity graph SRG(400,56,6,8), N N^T = 8I + A",
        "checks": checks,
        "ranks": ranks,
        "rank_Q_lower_bound": rank_Q_certified_lb,
        "kernel_dim_upper": 400 - rank_Q_certified_lb,
        "gf2_consistent": gf2_consistent,
        "lp_status": int(res.status),
        "lp_solution_n_fractional": (None if lp_x is None else int(np.sum((lp_x > 1e-9) & (lp_x < 1 - 1e-9)))),
        "lp_uniform_is_interior": True,
        "lp_vertices": lp_vertices,
        "moment_min": mom,
        "cg_cuts_tested": len(cand_T),
        "cg_cuts_violated": len(cg),
        "mip": mip,
        "seconds": round(time.time() - T0, 2),
    })
    with open("probe_log.json", "w", encoding="utf-8") as f:
        json.dump(LOG, f, indent=2, default=str)
    log(stage="done", t=round(time.time() - T0, 2))


if __name__ == "__main__":
    main()
