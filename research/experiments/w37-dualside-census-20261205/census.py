"""点側・直線側の m-ovoid 国勢調査と、spread 分割による自明構成。

点側: A x = m·1  (各直線が m 点)          -- 通常の m-ovoid
直線側: A^T y = m·1 (各点が m 直線)        -- W(3,q) の m-cover = Q(4,q) の m-ovoid（双対）
"""
import json
import sys
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

import geom


def find_spread(P, line_sets, avail):
    """avail の直線だけを使って点集合を分割する（exact cover）。無ければ None。"""
    line_sets = [frozenset(s) for s in line_sets]

    def rec(rem_pts, cand):
        if not rem_pts:
            return []
        best_p, best_c = None, None
        for p in rem_pts:
            c = [l for l in cand if p in line_sets[l]]
            if not c:
                return None
            if best_c is None or len(c) < len(best_c):
                best_p, best_c = p, c
        for l in best_c:
            nr = rem_pts - line_sets[l]
            keep = frozenset(x for x in cand if line_sets[x] <= nr)
            r = rec(nr, keep)
            if r is not None:
                return [l] + r
        return None

    return rec(frozenset(range(P)), frozenset(avail))


def peel(P, line_sets, L):
    """互いに素な spread を可能な限り剥がす。"""
    avail = frozenset(range(L))
    out = []
    while True:
        s = find_spread(P, line_sets, avail)
        if s is None:
            break
        out.append(sorted(s))
        avail = avail - frozenset(s)
    return out


def solve(M, m, time_limit=60.0, seed_objective=False):
    """M z = m·1, z ∈ {0,1}^n を HiGHS で解く。"""
    M = np.asarray(M, dtype=float)
    n = M.shape[1]
    c = np.random.RandomState(0).rand(n) if seed_objective else np.zeros(n)
    t = time.time()
    res = milp(
        c,
        constraints=LinearConstraint(M, m, m),
        integrality=np.ones(n),
        bounds=Bounds(0, 1),
        options={"time_limit": time_limit, "mip_rel_gap": 0.0, "presolve": True},
    )
    dt = time.time() - t
    status = {0: "optimal", 1: "limit", 2: "infeasible", 3: "unbounded", 4: "error"}.get(
        res.status, str(res.status)
    )
    z = None
    ok = False
    if res.x is not None:
        z = np.round(res.x).astype(int)
        ok = bool(np.all(M @ z == m)) and bool(np.all((z == 0) | (z == 1)))
    return {
        "status": status,
        "success": bool(res.success),
        "seconds": round(dt, 2),
        "nodes": int(getattr(res, "mip_node_count", -1) or -1),
        "weight": int(z.sum()) if z is not None else None,
        "verified": ok,
        "z": z.tolist() if (z is not None and ok) else None,
    }


def main(q, tlim=60.0):
    pts, lines, A = geom.incidence(q)
    P, L = len(pts), len(lines)
    At = [list(col) for col in zip(*A)]  # 直線側の係数行列（点 × 直線）
    line_sets = [[p for p in range(P) if A[i][p]] for i in range(L)]

    out = {"q": q, "points": P, "lines": L, "time_limit": tlim}

    t = time.time()
    spreads = peel(P, line_sets, L)
    out["disjoint_spreads"] = {
        "count": len(spreads),
        "full_resolution": len(spreads) * (q + 1) == L,
        "seconds": round(time.time() - t, 2),
    }
    # 自明構成: spread を m 個合わせると m-cover
    triv = {}
    for m in range(1, min(len(spreads), q + 1) + 1):
        y = np.zeros(L, dtype=int)
        for s in spreads[:m]:
            y[s] = 1
        ok = bool(np.all(np.asarray(At) @ y == m)) and int(y.sum()) == m * (q * q + 1)
        triv[str(m)] = {"weight": int(y.sum()), "verified_cover": ok}
    out["trivial_m_covers"] = triv

    out["point_side"] = {}
    out["line_side"] = {}
    for m in range(1, q + 1):
        out["point_side"][str(m)] = solve(A, m, tlim)
        out["line_side"][str(m)] = solve(At, m, tlim)
        sys.stderr.write(
            f"q={q} m={m}: point {out['point_side'][str(m)]['status']}"
            f" ({out['point_side'][str(m)]['seconds']}s) / line"
            f" {out['line_side'][str(m)]['status']}"
            f" ({out['line_side'][str(m)]['seconds']}s)\n"
        )
    return out


if __name__ == "__main__":
    q = int(sys.argv[1])
    tlim = float(sys.argv[2]) if len(sys.argv) > 2 else 60.0
    res = main(q, tlim)
    print(json.dumps(res, indent=1))
