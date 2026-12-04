"""Extra independent cross-checks of the geometry and of the formulation.

Nothing here is used by the DFS solver.  The point is to validate the *input*
of the experiment by two routes that do not share code with the search:

  1. Rank of the 400x400 point-line incidence matrix over several primes.
     (An independent implementation of the same geometry should produce the
     same rank; the solver says nothing about this.)
  2. A witness for the (7,2) instance produced by a completely different
     algorithm (HiGHS branch and bound through scipy.optimize.milp), then
     re-validated with geom_from_scratch.validate_ovoid.  This shows that the
     spread-resolution CSP of the (7,2) control really is satisfiable, so a DFS
     timeout there is a solver limitation, not a modelling error.
  3. If the (7,2) witness is found, greedily extend it to four pairwise disjoint
     2-ovoids and check that they cover all 400 points (the "four 2-ovoids
     partition the point set" fact).

The MILP is an auxiliary tool.  Every object it produces is verified exactly by
the from-scratch geometry code; no MILP output is trusted on its own.
"""

import json
import sys
import time

import numpy as np

import geom_from_scratch as G


def incidence_matrix(points, lines, npoints=None):
    n = npoints or len(points)
    A = np.zeros((len(lines), n), dtype=np.int64)
    for li, line in enumerate(lines):
        for p in line:
            A[li, p] = 1
    return A


def rank_mod_p(A, p, verbose=False):
    """Exact rank of A over F_p by Gaussian elimination (numpy, mod p)."""
    M = (A % p).astype(np.int64).copy()
    rows, cols = M.shape
    rank = 0
    for c in range(cols):
        if rank >= rows:
            break
        pivot = None
        col = M[rank:, c]
        nz = np.nonzero(col % p)[0]
        if nz.size == 0:
            continue
        pivot = rank + int(nz[0])
        if pivot != rank:
            M[[rank, pivot]] = M[[pivot, rank]]
        inv = pow(int(M[rank, c]), -1, p)
        M[rank] = (M[rank] * inv) % p
        factors = M[:, c] % p
        factors[rank] = 0
        nzr = np.nonzero(factors)[0]
        if nzr.size:
            M[nzr] = (M[nzr] - np.outer(factors[nzr], M[rank])) % p
        rank += 1
    return rank


def milp_ovoid(A, m, extra_zero=(), time_limit=120.0):
    from scipy.optimize import milp, LinearConstraint, Bounds
    from scipy.sparse import csr_matrix
    Aeq = csr_matrix(A)
    lb = np.full(A.shape[0], m, dtype=float)
    ub = np.full(A.shape[0], m, dtype=float)
    lo = np.zeros(A.shape[1])
    hi = np.ones(A.shape[1])
    for p in extra_zero:
        hi[p] = 0.0
    res = milp(c=np.zeros(A.shape[1]),
               constraints=LinearConstraint(Aeq, lb, ub),
               integrality=np.ones(A.shape[1]),
               bounds=Bounds(lo, hi),
               options={"time_limit": time_limit, "disp": False})
    return res


def main():
    out = {}
    for q in (3, 5, 7):
        pts, lines = G.build_isotropic_lines(q)
        inc = G.incidence(len(pts), lines)
        spread, log = G.build_spread(len(pts), lines, inc, q)
        A = incidence_matrix(pts, lines)
        entry = {
            "q": q,
            "npoints": len(pts),
            "nlines": len(lines),
            "expected": (q + 1) * (q * q + 1),
            "row_sums": sorted(set(A.sum(axis=1).tolist())),
            "col_sums": sorted(set(A.sum(axis=0).tolist())),
            "spread_size": len(spread),
            "spread_strategy": log[-1]["method"],
            "ranks": {},
        }
        for p in (2, 3, 7, 10007):
            t0 = time.time()
            r = rank_mod_p(A, p)
            entry["ranks"]["F_%d" % p] = {"rank": int(r),
                                          "nullity": int(len(pts) - r),
                                          "seconds": round(time.time() - t0, 2)}
        out["q%d" % q] = entry
        print(json.dumps(entry["ranks"]), flush=True)

    # ---- auxiliary MILP witness for the (7,2) control, and a 4-partition
    q = 7
    pts, lines = G.build_isotropic_lines(q)
    A = incidence_matrix(pts, lines)
    parts = []
    forbidden = set()
    t0 = time.time()
    for k in range(4):
        res = milp_ovoid(A, 2, extra_zero=forbidden, time_limit=180.0)
        status = int(res.status)
        secs = round(time.time() - t0, 2)
        if status != 0:
            out["milp"] = {"attempted_parts": k, "status": status,
                           "message": str(res.message), "seconds": secs}
            print("MILP part %d failed: status %d %s" % (k, status, res.message),
                  flush=True)
            break
        sel = [int(i) for i in np.nonzero(res.x > 0.5)[0]]
        val = G.validate_ovoid(sel, lines, 2, q)
        parts.append({"size": len(sel), "valid": val["is_m_ovoid"],
                      "hist": val["line_count_histogram"]})
        forbidden |= set(sel)
        print("MILP part %d: size %d valid %s (%.1fs cumulative)"
              % (k, len(sel), val["is_m_ovoid"], secs), flush=True)
    out["milp"] = {"parts": parts, "seconds": round(time.time() - t0, 2)}
    if len(parts) == 4:
        out["milp"]["partition_covers_all_points"] = (len(forbidden) == 400)
        out["milp"]["partition_pairwise_disjoint"] = (
            sum(p["size"] for p in parts) == len(forbidden))

    # ---- auxiliary MILP attempt at (7,3) with a bounded budget
    t0 = time.time()
    res = milp_ovoid(A, 3, time_limit=180.0)
    out["milp_m3"] = {"status": int(res.status), "message": str(res.message),
                      "seconds": round(time.time() - t0, 2)}
    if int(res.status) == 0:
        sel = [int(i) for i in np.nonzero(res.x > 0.5)[0]]
        val = G.validate_ovoid(sel, lines, 3, q)
        out["milp_m3"]["size"] = len(sel)
        out["milp_m3"]["valid_3ovoid"] = val["is_m_ovoid"]
        out["milp_m3"]["witness"] = sel
        print("MILP m=3: FOUND valid=%s size=%d" % (val["is_m_ovoid"], len(sel)),
              flush=True)
    else:
        print("MILP m=3: status %d (%s) after %.1fs"
              % (int(res.status), res.message, out["milp_m3"]["seconds"]),
              flush=True)

    with open("runs/extra_checks.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print("written runs/extra_checks.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
